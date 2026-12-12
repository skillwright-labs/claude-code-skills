---
name: backend-api-development
description: Design and build backend services and REST or GraphQL APIs in any language, covering resource and endpoint design, status codes, validation, authentication and authorization, database schema and migrations, pagination, idempotency, background jobs, caching, rate limiting, error handling, logging, testing and deployment. Use when someone is building or reviewing an API or backend service, designing endpoints or a database schema, or fixing backend reliability or security issues.
---

# Backend & API Development

## 1. Design the contract first

- List resources and their relationships; nouns in URLs, HTTP methods for actions: `GET /orders`, `POST /orders`, `GET /orders/{id}`, `PATCH /orders/{id}`, `DELETE /orders/{id}`. Nested only one level (`/orders/{id}/items`).
- Write the contract (OpenAPI for REST, schema for GraphQL) before or alongside the code, and keep it in the repo.
- Consistent JSON: one naming style (camelCase or snake_case), ISO 8601 UTC timestamps, IDs as strings, money as integer minor units plus currency code.
- Version breaking changes (`/v2/` or a header); additive changes don't need a new version.

## 2. Status codes and errors

`200` OK, `201` Created (+ `Location`), `204` No Content, `400` invalid input, `401` not authenticated, `403` authenticated but not allowed, `404` not found, `409` conflict, `422` validation failed (if the team uses it), `429` rate limited, `500` server bug, `503` dependency down. Use one error format everywhere, e.g. RFC 9457 problem details: standard fields `type`, `title`, `status`, `detail`, `instance`, plus extension members such as `"errors": [...]` for field-level validation. Never leak stack traces or SQL in responses.

## 3. Input, auth and security

- Validate every input at the boundary (schema validation library); reject unknown fields where sensible; enforce size limits.
- AuthN: proven libraries/providers (OAuth 2.0/OIDC, session cookies with `HttpOnly; Secure; SameSite=Lax` (or `Strict`), ideally the `__Host-` prefix, plus CSRF protection; or short-lived JWTs with rotation). Never roll your own crypto or store plaintext passwords: argon2id with OWASP-recommended parameters, or bcrypt with cost ≥ 10 (bcrypt only uses the first 72 bytes); scrypt or PBKDF2 are acceptable.
- AuthZ on **every** request at the object level: check the caller may access *this* record (prevents BOLA/IDOR, API1:2023, the #1 risk in the OWASP API Security Top 10).
- Parameterized queries/ORM only; secrets from environment/secret manager; CORS allow-list, not `*` with credentials; rate limiting on auth and expensive endpoints.

## 4. Data

- Schema changes only through migrations, reviewed and reversible where possible. For zero-downtime changes, expand then contract (add column → dual-write old and new → backfill → switch reads → stop writing the old column → drop it).
- Indexes for the queries you actually run (check with `EXPLAIN`); avoid N+1 queries.
- Transactions around multi-step writes; enforce invariants with constraints (NOT NULL, UNIQUE, foreign keys), not just code.

## 5. Reliability patterns

- **Pagination** on every list endpoint (cursor-based for large or changing data; return `next_cursor`).
- **Idempotency keys** for POSTs that create payments/orders, so client retries don't duplicate.
- **Timeouts and retries with backoff** on outbound calls; circuit breakers for flaky dependencies.
- **Background jobs** (queue + worker) for slow work like emails, exports and webhooks; make jobs idempotent and retryable.
- **Caching** with explicit invalidation rules; `ETag`/`Cache-Control` for public GETs.
- Webhooks you receive: verify signatures, respond fast, process async, dedupe by event ID.

## 6. Observability

Structured logs (JSON) with request IDs, no secrets or personal data in logs; metrics for rate, errors, latency (p50/p95/p99); health (`/healthz`) and readiness endpoints; tracing across services if there are several.

## 7. Testing

Unit tests for business logic; integration tests against a real database (Testcontainers or a test DB) for repositories and endpoints; contract tests against the OpenAPI spec; tests for auth failures (401/403) and validation errors, not just happy paths.

## Output

For design: endpoint table (method, path, request, response, errors, auth) and schema. For code: follow the project's framework and layering, include migrations and tests, and list any new environment variables.
