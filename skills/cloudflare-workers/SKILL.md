---
name: cloudflare-workers
description: Build and deploy applications on Cloudflare's developer platform, covering Workers (fetch handlers, the runtime and its limits, Node.js compatibility flags), Wrangler CLI and the wrangler config file, bindings and storage choices (KV for read-heavy config, D1 SQLite databases, R2 object storage without egress fees, Durable Objects for coordination, WebSockets and per-entity state, Queues, Hyperdrive for existing Postgres/MySQL, Vectorize, Workers AI), environment variables and secrets, routing and custom domains, static assets and full-stack frameworks (Hono, Astro, Next.js via OpenNext, React Router), cron triggers, caching and the Cache API, local development and testing with Vitest, observability (logs, tail), pricing and limits, and migrating from Pages. Use when someone is building on Cloudflare Workers, choosing between KV, D1, R2 and Durable Objects, debugging a Worker, or deploying a site or API to Cloudflare.
---

# Cloudflare Workers

## 1. Context

What they're building (API, full-stack site, edge middleware, scheduled job, realtime app), data needs, existing database, framework preference, expected traffic, and plan (free or paid). Limits and pricing change: check the Cloudflare docs for current numbers.

## 2. Workers basics

Workers run JavaScript/TypeScript (and Wasm and Python) on V8 isolates at Cloudflare's edge: fast cold starts, standard Web APIs (`fetch`, `Request`, `Response`, `crypto`, streams). Not a full Node.js environment: enable `nodejs_compat` compatibility flag for many Node APIs; native Node addons don't work. CPU time per request and memory (128 MB per isolate) are limited; long work goes to Queues, Workflows or Durable Objects.

```ts
// src/index.ts
export interface Env {
  DB: D1Database;
  BUCKET: R2Bucket;
  API_KEY: string;
}

export default {
  async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(request.url);
    if (url.pathname === "/api/posts") {
      const { results } = await env.DB.prepare("SELECT id, title FROM posts ORDER BY id DESC LIMIT 20").all();
      return Response.json(results);
    }
    return new Response("Not found", { status: 404 });
  },
};
```

## 3. Wrangler and config

`npm create cloudflare@latest` scaffolds a project; `npx wrangler dev` runs locally (with local simulations of bindings); `npx wrangler deploy` deploys. Config in `wrangler.jsonc` (or `wrangler.toml`):
```jsonc
{
  "name": "my-api",
  "main": "src/index.ts",
  "compatibility_date": "2026-01-01",
  "compatibility_flags": ["nodejs_compat"],
  "d1_databases": [{ "binding": "DB", "database_name": "blog", "database_id": "<id>" }],
  "r2_buckets": [{ "binding": "BUCKET", "bucket_name": "uploads" }]
}
```
Secrets: `npx wrangler secret put API_KEY` (never commit them); local secrets in `.dev.vars`. Generate types for bindings with `npx wrangler types`.

## 4. Choosing storage

| Need | Use |
|---|---|
| Read-heavy config, flags, cached data (eventually consistent, ~60 s propagation) | **KV** |
| Relational data, SQL, small-to-medium apps | **D1** (SQLite; migrations via `wrangler d1 migrations`) |
| Files, images, backups, large objects (S3-compatible, no egress fees) | **R2** |
| Strong consistency, per-entity state, coordination, WebSockets, rate limiters | **Durable Objects** (with SQLite storage) |
| Background processing, batching, retries | **Queues** |
| Existing Postgres/MySQL elsewhere | **Hyperdrive** (connection pooling and caching) |
| Vector search / AI inference | **Vectorize**, **Workers AI** |

Don't use KV for data that must be immediately consistent (counters, inventory); use D1 or Durable Objects.

## 5. Frameworks and assets

**Hono** is a popular lightweight router for Workers. Full-stack: Astro, React Router v7, SvelteKit, Nuxt, and Next.js via the OpenNext adapter run on Workers with **static assets** support; Cloudflare recommends Workers (with assets) over Pages for new projects. Check each framework's Cloudflare adapter docs.

## 6. Scheduling and background work

Cron triggers (`"triggers": { "crons": ["0 3 * * *"] }` with a `scheduled` handler); `ctx.waitUntil()` for work that can finish after the response (logging, cache writes) within limits; Queues for durable async work; Workflows for multi-step durable execution.

## 7. Caching

Cache API (`caches.default`) for custom caching of responses in the local data center; set `Cache-Control` headers; Cloudflare's CDN cache rules for static content; KV as a global cache for computed data.

## 8. Durable Objects quick example

Use one object per chat room, document or user to serialize access:
```ts
import { DurableObject } from "cloudflare:workers";

export class Counter extends DurableObject {
  async increment(): Promise<number> {
    let n = (await this.ctx.storage.get<number>("n")) ?? 0;
    n++;
    await this.ctx.storage.put("n", n);
    return n;
  }
}
// in fetch: const stub = env.COUNTER.get(env.COUNTER.idFromName("global")); await stub.increment();
```
(Requires a `durable_objects` binding and a migration entry (`new_sqlite_classes`) in config.) WebSocket hibernation lets idle connections avoid billing.

## 9. Testing and observability

Vitest with `@cloudflare/vitest-pool-workers` runs tests inside the Workers runtime with bindings; `wrangler tail` streams live logs; enable Workers Logs/observability in config; use `console.log` with structured objects; source maps for stack traces.

## 10. Limits and pricing

Free plan: limited daily requests and CPU time per request; paid plans raise limits and bill by requests and CPU time (not wall-clock waiting on fetches). D1, KV, R2 and Durable Objects have their own free tiers and usage pricing. Check current limits (request body size, subrequests per request, script size) when designing.

## 11. Common errors

- `Error 1101 Worker threw exception`: unhandled exception; check `wrangler tail`.
- `Error 1102 exceeded resource limits`: CPU or memory limit; optimize, move work to Queues.
- `X is not defined` / module not found: missing `nodejs_compat` flag or unsupported Node API.
- Binding undefined: name mismatch between config and code, or not configured for that environment (bindings aren't inherited by named environments under `"env"`; redeclare them).
- D1 `no such table`: migrations not applied remotely (`--remote`).
- Stale KV reads: eventual consistency; use D1/Durable Objects for consistent data.

## Output

Architecture with the right storage per need, project setup with config and bindings, Worker code for their routes, framework recommendation, background/scheduled job setup, caching plan, tests, deployment steps, and fixes for their errors.
