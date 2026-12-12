---
name: frontend-development
description: Build and fix web frontends with React, Next.js, Vue, Svelte or plain HTML/CSS/TypeScript, covering component structure, state and data fetching, forms, styling (CSS, Tailwind), accessibility, performance (Core Web Vitals), testing and debugging in the browser. Use when someone is building UI components or pages, has a frontend bug, slow page or layout problem, or asks for frontend developer help.
---

# Frontend Development

## 1. Read the project first

Framework and version (`package.json`), router (Next.js App vs. Pages Router), styling approach (CSS modules, Tailwind, styled-components), component library, state/data libraries, lint/format/test scripts. Match existing patterns; don't add a new library for something the project already does.

## 2. Components

- Small, single-purpose components; props typed (TypeScript); lift state only as high as needed.
- Derive values instead of syncing state (`const total = items.reduce(...)`, not a `useEffect` that sets `total`).
- React: effects are for synchronizing with external systems (subscriptions, timers, non-React widgets), not for data transformations; include all dependencies; clean up subscriptions. Keys must be stable IDs, not array indexes, for lists that reorder.
- Next.js App Router: Server Components by default; add `"use client"` only where you need state, effects or browser APIs; fetch data on the server where possible. In Next.js 15+, `params`, `searchParams`, `cookies()` and `headers()` are async (await them) and `fetch` is not cached by default; refresh data with `revalidatePath`/`revalidateTag` or the `"use cache"` directive, depending on the project's version.

## 3. Data, loading and errors

Every async UI has loading, empty, error and success states. Use the project's data library (TanStack Query, SWR, framework loaders) for caching and refetching instead of hand-rolled `useEffect` fetches. Handle race conditions (stale responses) and show useful error messages with a retry.

## 4. Forms

Native elements (`<form>`, `<label for>` (`htmlFor` in JSX), `<button type="submit">`), validation on submit and on blur with messages next to fields, disabled/pending state during submit, server-side validation always (client validation is UX, not security). Libraries: React Hook Form + Zod, or the framework's form actions.

## 5. Styling and layout

- Flexbox for one dimension, Grid for two; avoid fixed heights for text containers; `min-width: 0` fixes many flex overflow bugs.
- Mobile-first responsive styles; test at 320 px wide and very wide screens.
- Use the design tokens/theme (spacing, colours, type scale) rather than one-off values.

## 6. Accessibility (non-negotiable basics)

Semantic HTML (buttons for actions, links for navigation, headings in order), every input labelled, images with meaningful `alt` (empty for decorative), visible focus styles, full keyboard operation, colour contrast ≥ 4.5:1 for normal text and ≥ 3:1 for large text (24px, or ~18.66px bold) and UI components/focus indicators (WCAG 1.4.3 / 1.4.11), dialogs that trap and restore focus (native `<dialog>` opened with `showModal()`, or a tested library). Check with axe DevTools or Lighthouse and by tabbing through the page.

## 7. Performance

Measure first (Lighthouse, the Performance panel, field data from CrUX/analytics). Core Web Vitals: LCP (optimize the hero image: correct size, modern format, `fetchpriority="high"`, no lazy-loading above the fold), INP (break up long tasks, avoid heavy work in event handlers, memoize expensive renders only when profiling shows it), CLS (set width/height on images and embeds, reserve space for late content). Split code by route, lazy-load heavy components, and check bundle size before adding dependencies.

## 8. Debugging

Reproduce, then use DevTools: Console errors first, Elements for computed styles and layout, Network for failed/slow requests and response shapes, React/Vue DevTools for props and state. Hydration mismatch: look for server/client differences (dates, `window`, random values, invalid HTML nesting like `<div>` in `<p>`, browser extensions altering the DOM).

## 9. Tests

Testing Library for components (query by role/label, as users do), Playwright or Cypress for critical flows end to end, and visual checks in the browser before calling UI work done.

## Output

Code that fits the project's conventions, a short note on states handled (loading/empty/error), accessibility checks done, and how you verified it in the browser.
