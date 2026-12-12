---
name: tailwind-css
description: Style interfaces with Tailwind CSS effectively, covering Tailwind v4 setup and CSS-first configuration (@import "tailwindcss", @theme, @source) vs. v3 config files, utility composition, responsive design with breakpoints and container queries, states and variants (hover, focus-visible, group, peer, aria, data), dark mode, design tokens for colours, spacing and fonts, reusable components without @apply overuse, class sorting and merging (prettier-plugin-tailwindcss, tailwind-merge), arbitrary values, typography and forms plugins, accessibility, and migrating from v3 to v4. Use when someone is styling with Tailwind, setting up or upgrading Tailwind, or fixing classes that don't apply.
---

# Tailwind CSS

## 1. Context

Tailwind version (v4 changed setup and configuration substantially), framework and bundler (Vite plugin `@tailwindcss/vite`, PostCSS plugin `@tailwindcss/postcss`, or the CLI), existing design tokens, component library (shadcn/ui, Headless UI, daisyUI), and dark mode approach.

## 2. Setup (v4)

```css
/* app.css */
@import "tailwindcss";

@theme {
  --color-brand-500: oklch(0.62 0.19 255);
  --color-brand-600: oklch(0.55 0.19 255);
  --font-display: "Inter", sans-serif;
  --breakpoint-3xl: 120rem;
}

/* class-based dark mode instead of the default prefers-color-scheme */
@custom-variant dark (&:where(.dark, .dark *));
```
Theme variables generate utilities (`bg-brand-500`, `font-display`, `3xl:`) and are available as CSS variables. Content is detected automatically; add `@source "../node_modules/some-ui-lib";` for files outside detection. v3 projects use `tailwind.config.js` (`content`, `theme.extend`) and `@tailwind base/components/utilities`; the upgrade tool (`npx @tailwindcss/upgrade`, Node 20+) migrates most projects. v4 needs Safari 16.4+, Chrome 111+, Firefox 128+ (stay on v3.4 for older browsers). In v4, plugins load with `@plugin "@tailwindcss/typography";`, `@config` loads a legacy JS config, `@utility` replaces `@layer utilities` for custom utilities, the important modifier `!` goes at the end, CSS-variable shorthand is `bg-(--x)`, and the default `ring` is 1px (`ring-3` matches the old `ring`).

## 3. Writing utilities well

```html
<button
  type="button"
  class="inline-flex items-center gap-2 rounded-lg bg-brand-600 px-4 py-2 text-sm font-medium text-white
         shadow-sm hover:bg-brand-500 focus-visible:outline-2 focus-visible:outline-offset-2
         focus-visible:outline-brand-600 disabled:cursor-not-allowed disabled:opacity-50
         dark:bg-brand-500 dark:hover:bg-brand-600"
>
  Save changes
</button>
```
- Mobile-first: unprefixed classes apply to all sizes, `sm:`/`md:`/`lg:` add from that width up. Container queries: `@container` on the parent and `@md:` on children (built into v4).
- Variants: `hover:`, `focus-visible:` (keyboard focus rings), `disabled:`, `group-hover:` with `group`, `peer-checked:` with `peer`, `aria-expanded:`, `data-[state=open]:`, `motion-reduce:`.
- Arbitrary values sparingly (`top-[117px]`, `grid-cols-[200px_1fr]`); prefer theme tokens for consistency.

## 4. Reuse without fighting the framework

Extract **components** (React/Vue/Svelte/Blade partials) rather than CSS classes; use `@apply` only for small, truly global cases (third-party markup you don't control). For variant-heavy components, use `cva`/`tailwind-variants` and `tailwind-merge` (`cn()` helper) so later classes override earlier ones correctly.

## 5. Classes that "don't work"

- Class names built dynamically (`` `bg-${color}-500` ``) aren't detected: map to full class strings (`{ red: 'bg-red-500', blue: 'bg-blue-500' }`).
- File not in detected sources (v4 `@source`, v3 `content` globs).
- Conflicting classes (`p-2 p-4`): the stylesheet order decides, not the class order; use tailwind-merge.
- Specificity from other CSS or component libraries; v4 uses cascade layers, so unlayered custom CSS wins over utilities.
- v3 → v4 renames (e.g. some shadow, blur and rounded scale names shifted; `outline-none` → `outline-hidden`); check the upgrade guide.

## 6. Accessibility and design quality

Visible focus states (`focus-visible:`), sufficient contrast for text on brand colours, `sr-only` for visually hidden labels, respect `motion-reduce:`, readable line lengths (`max-w-prose`), consistent spacing scale, and the typography plugin (`prose`) for long-form content.

## 7. Tooling

`prettier-plugin-tailwindcss` for consistent class order, the Tailwind CSS IntelliSense editor extension, and linting for unknown classes.

## Output

Markup with grouped, readable classes, theme tokens added in `@theme` (v4) or config (v3), component extraction suggestions, dark mode and responsive behaviour explained, and the cause of any class that didn't apply.
