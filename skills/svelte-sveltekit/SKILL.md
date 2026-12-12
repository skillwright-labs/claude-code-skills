---
name: svelte-sveltekit
description: Build and debug Svelte 5 and SvelteKit apps, covering runes ($state, $derived, $effect, $props, $bindable), migrating from Svelte 4 syntax, components, snippets and events, SvelteKit routing and layouts, load functions (universal vs. server), form actions with progressive enhancement, hooks and authentication, API routes (+server.js), environment variables, SSR, prerendering and adapters for deployment, and testing with Vitest and Playwright. Use when someone is writing Svelte or SvelteKit code, migrating to runes, or fixing reactivity, load or form action problems.
---

# Svelte and SvelteKit

## 1. Context

Svelte version (5 uses runes; 4 uses `let` reactivity, `$:` statements, `export let` props and `on:` events), SvelteKit version, TypeScript, adapter (auto, node, static, vercel, cloudflare), and data/auth setup. Use the version's syntax consistently; Svelte 5 supports old syntax in non-runes components during migration (`npx sv migrate svelte-5`).

## 2. Svelte 5 runes

```svelte
<script lang="ts">
  let { items, max = 10, onselect }: {
    items: { id: number; name: string }[];
    max?: number;
    onselect?: (id: number) => void;
  } = $props();

  let query = $state('');
  let filtered = $derived(
    items.filter((i) => i.name.toLowerCase().includes(query.toLowerCase())).slice(0, max)
  );
</script>

<input bind:value={query} placeholder="Search" aria-label="Search items" />
<ul>
  {#each filtered as item (item.id)}
    <li><button type="button" onclick={() => onselect?.(item.id)}>{item.name}</button></li>
  {/each}
</ul>
```
- `$state` for reactive values (objects and arrays are deeply reactive proxies), `$derived` for computed values (not `$effect` that sets state), `$effect` only for side effects (DOM, timers, subscriptions; return a cleanup function).
- Events are props (`onclick`, callback props instead of `createEventDispatcher`); slots become **snippets** (`{#snippet}` / `{@render children()}`).
- `$bindable()` for props the parent can `bind:`; share state across modules with `.svelte.js/.svelte.ts` files exporting `$state` objects.

## 3. SvelteKit routing and data

- `src/routes/blog/[slug]/+page.svelte` with `+page.server.ts` (server-only load: database, secrets) or `+page.ts` (universal load: runs on server and client, for public APIs).
- `+layout.svelte`/`+layout.server.ts` for shared UI and data, `+error.svelte`, `+server.ts` for API endpoints (`export async function GET({ params, url })`).
- In load: `error(404, 'Not found')` and `redirect(303, '/login')` from `@sveltejs/kit`; fetch with the provided `fetch`; return plain serializable data.

```ts
// src/routes/blog/[slug]/+page.server.ts
import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ params, locals }) => {
  const post = await locals.db.getPost(params.slug);
  if (!post) error(404, 'Post not found');
  return { post };
};
```
(SvelteKit 2: `error` and `redirect` throw by themselves; no `throw` needed. Don't call them inside `try` (the catch swallows them) or rethrow using `isHttpError`/`isRedirect`. Use `page` from `$app/state` (SvelteKit 2.12+) instead of `$app/stores`.)

## 4. Form actions

`+page.server.ts` exports `actions` (`default` or named); validate input, return `fail(400, { errors, values })` on validation errors; use `use:enhance` in the form for progressive enhancement (works without JS). Check authentication in each action.

## 5. Hooks, auth, env

`src/hooks.server.ts` `handle` to read sessions/cookies into `event.locals` and guard routes; `$env/static/private` and `$env/dynamic/private` for server secrets (importing them into client code fails the build), `$env/static/public` for `PUBLIC_` variables.

## 6. Rendering and deployment

Per-route options: `export const prerender = true` for static pages, `ssr = false` for client-only pages (sparingly), `csr = false` for no-JS pages. Choose an adapter for the host; `adapter-static` for fully static sites (with a fallback page for SPA mode).

## 7. Common problems

Reactivity not updating (destructuring a `$state` object into plain variables (a snapshot), mutating a parent-owned prop that isn't `$bindable`, mutating non-`$state` data, using `$effect` where `$derived` fits), hydration mismatches (browser-only APIs during SSR: guard with `browser` from `$app/environment` or `onMount`), load running twice (universal load runs on server then client: move to `+page.server.ts` if it shouldn't), and data not refreshing after mutations (`invalidate`/`invalidateAll`, or rely on form actions' automatic invalidation).

## 8. Testing

Vitest + `@testing-library/svelte` for components (Svelte 5 compatible versions), Playwright for end-to-end; `svelte-check` for types.

## Output

Components and routes using the project's Svelte version syntax, load/actions with validation and auth, notes on server vs. universal code, and test examples.
