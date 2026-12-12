---
name: landing-page-design
description: Plan, write and build high-converting landing pages, covering the offer and audience, page structure (hero, problem, solution, proof, offer, FAQ, CTA), headline and copy formulas, visual hierarchy, mobile layout, speed, accessibility, forms, analytics and A/B testing. Builds the page in HTML/Tailwind, React/Next.js or gives copy for Webflow, Framer or WordPress. Use when someone needs a landing page, sales page, waitlist page or product launch page, or wants a page to convert better.
---

# Landing Page Design

One page, one audience, **one goal** (sign up, buy, book a call). Everything on the page either moves the visitor toward that action or gets cut.

## Honesty rules

No fake testimonials, logos, user counts, ratings, scarcity or countdown timers. If the user has no proof yet, use honest substitutes: a clear demo, a guarantee, the founder's story, specific features, or "early access" framing. Mark places that need real proof as `[real testimonial]`.

## 1. Intake

Offer and price, who it's for (and who it's not for), the one action, the top 3 objections, where sign-ups or orders go (email provider embed, Formspree, Netlify Forms, or their own API), what they're switching from, real proof available (numbers, quotes with permission, logos), brand colors/fonts, and where it will be built.

## 2. Structure (adjust to the offer)

1. **Hero**: headline (the outcome the visitor wants), subheadline (how + for whom), primary CTA button, and a visual of the product or result. Visible without scrolling on desktop and mobile.
2. **Problem**: the pain in the visitor's own words.
3. **Solution / how it works**: 3 steps or 3 key benefits (benefits first, features as support).
4. **Proof**: testimonials, case results, logos, demo video, screenshots.
5. **Offer details**: what's included, pricing, guarantee/refund policy.
6. **Objections / FAQ**: answer the real top objections.
7. **Final CTA**: repeat the action with a short reason to act now (a true one).
Repeat the CTA after major sections on long pages.

## 3. Copy

- Headline formulas: "[Outcome] without [pain]", "[Do X] in [time] even if [objection]", "The [category] for [specific audience]".
- Specific beats clever: numbers, timeframes, concrete nouns.
- CTA buttons say what happens: "Start my free trial", "Get the template", not "Submit".
- Write at roughly a grade 6–8 reading level; short paragraphs; scannable subheads.

## 4. Design and build

- Strong visual hierarchy: one primary button style, generous spacing, max ~2 fonts, readable 16–18 px body text, contrast ≥ 4.5:1 for body text and 3:1 for large text and UI components.
- Mobile first: most traffic is often mobile; tap targets ≥ 44×44 CSS px (WCAG AA minimum is 24×24), no horizontal scroll, sticky CTA optional.
- Speed: compress images (WebP/AVIF), lazy-load below the fold, minimal scripts. Aim for good Core Web Vitals: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. Never lazy-load the hero image; give it `fetchpriority="high"`.
- Forms: as few fields as possible, labeled inputs, clear errors, a privacy note near the email field; honor consent laws. For EU visitors: cookie consent before any non-essential cookies (analytics such as GA4 included), a privacy-policy link, and no pre-ticked marketing opt-ins.
- SEO basics: title tag, meta description, one H1, alt text, Open Graph image.
- Analytics: track the conversion event (GA4, Plausible or the platform's analytics) and use UTM parameters for traffic sources.

## 5. Improve

Change one big thing at a time (headline, offer, hero visual, CTA) and A/B test only with enough traffic; otherwise make judgment-based improvements and compare week over week. Use session recordings or heatmaps if available to find where people drop off.

## Output

Deliver: the page outline with full copy per section, then the build (a single HTML file using the Tailwind Play CDN for prototypes only, with compiled CSS for production; or components in the user's stack), then a checklist of what the user must supply (real images, proof, links).
