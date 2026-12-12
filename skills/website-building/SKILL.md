---
name: website-building
description: Plan, design and build complete small websites such as business sites, portfolios, personal sites, documentation and blogs, as clean semantic HTML/CSS or with a static site generator (Astro, Eleventy, Hugo) or Next.js. Covers site structure, responsive layout, typography, accessibility, SEO, contact forms, performance and free hosting (GitHub Pages, Netlify, Cloudflare Pages, Vercel). Use when someone wants a website built, redesigned or deployed, or asks for HTML/CSS for a whole site.
---

# Website Building

## 1. Choose the simplest stack that fits

| Need | Use |
|---|---|
| 1–5 pages, rarely changes | Plain HTML + CSS (one stylesheet), no build step |
| Blog or many content pages in Markdown | Astro, Eleventy or Hugo |
| App-like features, logins, dynamic data | Next.js / SvelteKit / the user's framework |
| Owner wants to edit without code | Recommend a builder (WordPress, Webflow, Squarespace, Framer) and provide copy + structure |

Ask: purpose, audience, pages, who will update it, domain, brand assets, examples they like.

## 2. Structure and content first

Sitemap (Home, About, Services/Work, Contact, plus whatever the goal needs), one clear goal per page, navigation with ≤ 7 items. Write real copy before styling; placeholder Lorem ipsum hides layout problems. Mark anything the owner must supply as `[TODO: …]`.

## 3. Build: semantic, responsive, accessible

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Page title | Site name</title>
  <meta name="description" content="One-sentence summary for search results.">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header>…<nav aria-label="Main">…</nav></header>
  <main id="main">…</main>
  <footer>…</footer>
</body>
</html>
```
- Landmarks (`header`, `nav`, `main`, `footer`), one `h1` per page, headings in order, `alt` text on meaningful images (`alt=""` on decorative ones), labels on form fields, visible focus styles, contrast ≥ 4.5:1 for body text and 3:1 for large text, UI components and focus indicators.
- CSS: mobile-first, flexbox/grid, `clamp()` for fluid type, CSS custom properties for colours and spacing, `max-width: 65ch`-ish for text. Avoid fixed heights and absolute positioning for layout.
- Images: correct sizes, `width`/`height` attributes to avoid layout shift, `loading="lazy"` below the fold, WebP/AVIF.
- Respect `prefers-reduced-motion`; keep animation subtle.

## 4. SEO and sharing

Unique `<title>` and meta description per page, descriptive URLs, Open Graph tags (`og:title`, `og:description`, `og:image`), a `sitemap.xml` and `robots.txt`, structured data (JSON-LD) for local businesses or articles, a canonical tag (`<link rel="canonical">`), a favicon link, and internal links between pages.

## 5. Forms without a backend

Use a form service (Formspree, Netlify Forms, Basin) or the host's forms; add spam protection (honeypot field or the service's captcha) and a privacy note. Never put API keys or secrets in front-end code.

## 6. Deploy (free tiers)

- **GitHub Pages**: static files from a repo branch or GitHub Actions.
- **Netlify / Cloudflare Pages / Vercel**: connect the repo (Vercel's free Hobby plan is non-commercial only, so use Netlify, Cloudflare Pages or GitHub Pages for a business site); build command + output folder (e.g. Astro: `npm run build` → `dist`).
- Custom domain: add the DNS records the host gives you (CNAME for `www`, A/ALIAS for the apex), then enable HTTPS and redirect one hostname to the other (www ↔ apex).

## 7. Before launch checklist

Test on a phone and desktop, keyboard-only navigation, all links work, forms deliver, favicon set, 404 page exists (on GitHub Pages it must be `404.html` at the root), Lighthouse scores reasonable (performance, accessibility, SEO), analytics if wanted (privacy-friendly options: Plausible, Cloudflare Web Analytics), and a cookie banner only if you set non-essential cookies.

## Output

Deliver full files (not fragments) with a file tree, then the exact deploy steps for the chosen host. Keep dependencies to a minimum so the owner can maintain it.
