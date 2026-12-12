---
name: seo-content
description: Plan and write search-optimized content and fix on-page and technical SEO, covering keyword and intent research without paid tools, content briefs, titles and meta descriptions, headings, internal links, structured data, Core Web Vitals, indexing problems in Google Search Console, and helpful-content quality. Use when someone wants to rank a page or blog in Google, write an SEO article or brief, audit a site's SEO, or fix pages that aren't indexed.
---

# SEO Content

## Principles

Write for the searcher first: Google's guidance rewards helpful, people-first content that shows real experience and expertise. No keyword stuffing, doorway pages, scraped or mass-generated thin pages, hidden text, or link schemes. These risk manual actions and ranking drops. Don't promise rankings or timelines.

## 1. Keyword and intent research (free methods)

- Seed terms from the customer's own words (support emails, reviews, forums, Reddit).
- Google autocomplete, "People also ask", related searches; Search Console's Performance report (Queries tab) for terms the site already appears for; Google Trends for seasonality; Keyword Planner (free with an Ads account; shows broad volume ranges unless the account runs ads) for rough volume. Without data access, ask for Search Console Performance/Pages exports and state your volume assumptions.
- Classify intent: informational, commercial investigation, transactional, navigational. **Match the format that already ranks** (guide, list, product page, tool, video). Look at the top results before writing.
- Prioritize terms where the site can be genuinely the best answer; long-tail, specific queries convert better and are easier to win.

## 2. Content brief

Target query + close variants, intent, the reader and their situation, angle that beats current results (first-hand experience, original data, better examples, clearer steps), outline (H2/H3s answering the sub-questions), facts to verify and sources, internal links to and from, CTA.

## 3. On-page

- **Title tag**: primary topic near the start, specific benefit, about 50–60 characters (Google truncates by pixel width, not character count); unique per page.
- **Meta description**: ~150–160 characters, a summary that earns the click (Google may rewrite it).
- One clear H1; descriptive H2/H3s; answer the main question early; short paragraphs, lists, tables where they help.
- Descriptive URL slugs; image `alt` text; compressed images with width/height.
- **Internal links** with descriptive anchor text from relevant existing pages; link out to authoritative sources.
- Author information and dates where trust matters; update content that goes stale.

## 4. Structured data

JSON-LD for eligible types (Article, Product with offers and reviews from real customers, LocalBusiness, BreadcrumbList, Event, Recipe, VideoObject); validate with the Rich Results Test. Markup must match visible content. HowTo rich results are no longer shown and FAQ rich results appear only for well-known government and health sites, so don't add either expecting a display.

## 5. Technical checks

- Search Console: Pages (indexing) report, URL Inspection for a specific page, sitemaps submitted, Core Web Vitals report, manual actions.
- Common indexing problems: `noindex` left on, blocked in robots.txt, canonical pointing elsewhere, duplicate/thin pages ("Crawled – currently not indexed"), soft 404s, orphan pages without internal links, JavaScript-rendered content not visible.
- HTTPS, mobile-friendly layout, one canonical version (www/non-www, trailing slash), 301 redirects for moved pages, sensible pagination, fast LCP and low CLS/INP.

## 6. Measure

Search Console clicks, impressions, CTR and position per page/query over 28-day and 3-month windows; improve pages ranking 5–20 first (better title/intro, fill gaps, internal links). Expect weeks to months for changes to show.

## Output

For writing: a brief, then the article with title tag, meta description, slug, headings and internal link suggestions. For audits: issues ranked by impact with the exact fix and how to verify it in Search Console.
