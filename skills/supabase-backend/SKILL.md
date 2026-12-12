---
name: supabase-backend
description: Build app backends on Supabase safely, covering the Postgres database and schema design, Row Level Security policies (the critical part), Supabase Auth (email, OAuth, magic links) and auth.uid(), client libraries and the anon vs. service role keys, Storage buckets and policies, Realtime, Edge Functions, database functions and triggers, migrations with the Supabase CLI and local development, generated TypeScript types, performance and indexes, and common security mistakes. Use when someone is building on Supabase, writing RLS policies, debugging "permission denied" or empty results, or moving from prototype to production.
---

# Supabase Backend

## 1. Context

Framework (Next.js, SvelteKit, React Native, Flutter), client vs. server usage, auth methods, whether RLS is already enabled, local development setup (Supabase CLI), and the exact error. Supabase is Postgres: most answers are Postgres answers plus Supabase's auth context.

## 2. Keys and the security model

- The **anon/publishable key** is public and used in browsers/apps; all data protection comes from **Row Level Security**. Any table exposed through the API without RLS enabled can be read and written by anyone with the anon key.
- The **service role/secret key** bypasses RLS: server-side only (Edge Functions, backend jobs), never in client code, mobile apps or public repos. Rotate immediately if leaked.
- Supabase's newer publishable/secret API keys replace the legacy anon/service_role JWT keys in new projects: follow the project's dashboard.

## 3. RLS policies

```sql
create table public.notes (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  title text not null,
  body text,
  created_at timestamptz not null default now()
);

alter table public.notes enable row level security;

create policy "Users read own notes" on public.notes
  for select to authenticated using ((select auth.uid()) = user_id);

create policy "Users insert own notes" on public.notes
  for insert to authenticated with check ((select auth.uid()) = user_id);

create policy "Users update own notes" on public.notes
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

create policy "Users delete own notes" on public.notes
  for delete to authenticated using ((select auth.uid()) = user_id);

create index on public.notes (user_id);
```
- `using` filters rows that can be seen/changed; `with check` validates new/updated rows.
- Wrapping `auth.uid()` in `(select ...)` lets Postgres evaluate it once per query (a documented performance tip); index columns used in policies.
- Team/multi-tenant access: add an `org_id` column and a membership table, with policies using `exists (select 1 from memberships m where m.org_id = notes.org_id and m.user_id = (select auth.uid()))`, or security-definer helper functions in a private schema (needed when policies on `memberships` query `memberships`, which would recurse).
- **Empty results instead of errors** usually means RLS filtered everything: check the policy, the role (`anon` vs. `authenticated`), and that the user is actually signed in on that request.
- Test policies with multiple users; the Security Advisor/linter flags tables without RLS.

## 4. Auth

Supabase Auth issues JWTs; `auth.users` is managed by Supabase (store profile data in `public.profiles` keyed by the user id, created by a trigger or on sign-up). Server-side frameworks: use the SSR helpers (`@supabase/ssr`) with cookies, and verify the user on the server with `supabase.auth.getClaims()` (verifies the JWT locally with asymmetric keys) or `getUser()` (calls the Auth server); never trust `getSession()` on the server. Configure redirect URLs, email templates, rate limits and a custom SMTP provider for production email.

## 5. Storage, Realtime, Edge Functions

Storage buckets private by default with policies on `storage.objects` (e.g. path prefix equals the user id); signed URLs for temporary access. Realtime respects RLS for Postgres Changes (add the table to the `supabase_realtime` publication first); use Broadcast/Presence for ephemeral events. Edge Functions (Deno) for webhooks, third-party API calls with secrets, and server-side logic; set secrets with `supabase secrets set`.

## 6. Workflow

Supabase CLI: `supabase init`, `supabase start` (local stack), `supabase migration new add_notes`, `supabase db reset` locally, `supabase link --project-ref <ref>` then `supabase db push` to deploy migrations; generate types with `supabase gen types typescript --local > types/database.ts` (or `--project-id <ref>`). Keep schema changes in migrations (not only dashboard edits) and review them in pull requests. Backups and point-in-time recovery depend on the plan.

## 7. Common mistakes

RLS disabled on a public table; service key in front-end code; policies that use `user_metadata` (user-editable) for authorization; missing indexes on policy columns; `security definer` functions in exposed schemas without `set search_path = ''`; trusting client-provided user ids instead of `auth.uid()`.

## Output

SQL migrations with tables, RLS policies for every operation, indexes, client code for the framework using the right key, type generation and CLI commands, and a security checklist confirming RLS coverage.
