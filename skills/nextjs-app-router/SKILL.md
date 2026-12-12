---
name: nextjs-app-router
description: Build and debug Next.js apps with the App Router, covering Server vs. Client Components, layouts and nested routes, data fetching and caching, revalidation, Server Actions and forms, route handlers, dynamic routes and params, loading and error boundaries, metadata and SEO, images and fonts, middleware, authentication patterns, environment variables, common hydration and "use client" errors, and deploying to Vercel or self-hosting. Use when someone is writing Next.js code, migrating from the Pages Router, or fixing caching, hydration or server/client boundary errors.
---

# Next.js App Router

## 1. Context

Next.js version (`package.json`; caching defaults and APIs changed across 13, 14, 15 and 16), App Router vs. Pages Router, TypeScript, styling, data source/ORM, auth library, and deployment target. Check the installed version's docs for behaviour that changed (e.g. `params` and `searchParams` are Promises from Next.js 15; fetch requests are not cached by default from 15).

## 2. Server vs. Client Components

Components in `app/` are **Server Components by default**: they can be async, read databases and secrets directly, and ship no JS. Add `'use client'` at the top of a file only where you need state, effects, event handlers or browser APIs, and push it down to small leaf components. Client Components can't import server-only code; pass Server Components to them as `children`. Mark server-only modules with `import 'server-only'` to prevent leaks of secrets into client bundles.

## 3. Routing

`app/page.tsx`, `layout.tsx` (persists across navigation), `loading.tsx` (Suspense fallback), `error.tsx` (must be a Client Component), `not-found.tsx`, dynamic segments `app/posts/[slug]/page.tsx`, route groups `(marketing)`, and route handlers in `route.ts` (`export async function GET(request)`).

```tsx
// app/posts/[slug]/page.tsx (Next.js 15+: params is a Promise)
import { notFound } from 'next/navigation';

export default async function PostPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const post = await getPost(slug);          // your data function (server-only)
  if (!post) notFound();
  return <article><h1>{post.title}</h1><div>{post.body}</div></article>;
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const post = await getPost(slug);
  return { title: post?.title ?? 'Post not found' };
}
```

## 4. Data and caching

Fetch on the server, close to where data is used (requests in the same render are deduplicated with React `cache`). Decide per route whether it's static, revalidated (`export const revalidate = 60`, or `fetch(url, { next: { revalidate: 60 } })`), or dynamic (reading cookies/headers, or `cache: 'no-store'`). After mutations, call `revalidatePath('/posts')` or `revalidateTag('posts')` (Next.js 16: `revalidateTag('posts', 'max')`, and `updateTag('posts')` in Server Actions for read-your-writes). When something is "stuck" showing old data, check which cache layer applies for the installed version (data cache, full route cache, router cache) before adding `no-store` everywhere.

## 5. Server Actions and forms

```tsx
// app/posts/new/actions.ts
'use server';
import { z } from 'zod';
import { revalidatePath } from 'next/cache';
import { redirect } from 'next/navigation';

const Post = z.object({ title: z.string().min(1).max(200), body: z.string().min(1) });

export async function createPost(prevState: { error?: string } | undefined, formData: FormData) {
  const user = await requireUser();                       // authenticate inside every action
  const parsed = Post.safeParse(Object.fromEntries(formData));
  if (!parsed.success) return { error: 'Please fill in a title and body.' };
  await db.post.create({ data: { ...parsed.data, authorId: user.id } });
  revalidatePath('/posts');
  redirect('/posts');
}
```
Server Actions are public HTTP endpoints: validate input and check authentication/authorization inside each one. Use it from a Client Component with `const [state, formAction, pending] = useActionState(createPost, undefined);` and `<form action={formAction}>`, showing `state?.error`; `useFormStatus` for pending buttons. The `(prevState, formData)` signature is what `useActionState` calls.

## 6. Common errors

- "You're importing a component that needs useState…": add `'use client'` to that component (not the page).
- Hydration mismatch: dates/random values/`window` during render, invalid HTML nesting, browser extensions; render client-only values in `useEffect` or with `suppressHydrationWarning` for timestamps.
- "Dynamic server usage" during build: a route marked static reads cookies/headers; make it dynamic or move the read.
- Env vars: only `NEXT_PUBLIC_` variables reach the browser; others are server-only.

## 7. Auth, middleware, assets

Check auth in data access and actions (not only middleware); middleware for redirects and lightweight checks (Next.js 16 renames `middleware.ts` to `proxy.ts`, exporting `proxy`, on the Node runtime). `next/image` with sizes for responsive images, `next/font` for self-hosted fonts, Metadata API and `sitemap.ts`/`robots.ts` for SEO.

## 8. Deployment

Vercel (zero-config) or self-host with `output: 'standalone'` in Docker, behind a CDN; configure image optimization and caching headers when self-hosting; run `next build` locally to catch type and static-generation errors.

## Output

Files with their paths in the `app/` tree, a note on which are Server vs. Client Components and why, the caching/revalidation choice per route, validation and auth in actions, and version-specific notes.
