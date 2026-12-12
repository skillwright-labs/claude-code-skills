---
name: web-scraping
description: Build reliable, respectful web scrapers and data extraction pipelines, covering whether to scrape at all (official APIs, data downloads, terms of service, robots.txt, copyright and personal data laws), choosing tools (requests/httpx with BeautifulSoup or lxml, Scrapy for crawls, Playwright for JavaScript-heavy pages), finding data in network requests (JSON endpoints) instead of parsing HTML, selectors (CSS, XPath), pagination, rate limiting and retries with backoff, caching, handling sessions and cookies for pages the user is authorized to access, parsing and cleaning data, storing results, scheduling, monitoring for breakage, and debugging (empty results, 403/429 errors, dynamic content). Use when someone wants to extract data from websites, build a crawler, fix a scraper that broke, or decide between scraping and an API.
---

# Web Scraping

## 1. Context and ground rules

The site(s), what data and how much, how often, the purpose (personal research, business, academic), whether login is required, and the language/stack.

Before building, check:
- **Is there an API or data export?** Use it (more stable, usually allowed).
- **Terms of service** and **robots.txt** (respect disallowed paths and crawl-delay; robots.txt isn't law everywhere, but ignoring it is bad practice and can support claims against you).
- **Legal**: scraping public data is treated differently by jurisdiction; avoid bypassing logins, paywalls or technical blocks you aren't authorized to bypass; respect copyright (facts vs. creative content); personal data falls under privacy laws (GDPR, CCPA): collect only what's needed, have a lawful basis, and secure it. For commercial or large-scale projects, get legal advice.
- Don't help evade CAPTCHAs, bot protections or access controls, or scrape behind accounts the user isn't authorized to use.

## 2. Pick the approach

1. **Look at network traffic first** (browser DevTools → Network → Fetch/XHR): many sites load data from JSON endpoints; requesting those (politely, within terms) is cleaner than parsing HTML.
2. **Static HTML**: `httpx`/`requests` + `BeautifulSoup` or `lxml`/`selectolax`.
3. **Many pages / a crawl**: Scrapy (built-in throttling, retries, pipelines).
4. **JavaScript-rendered content** or interactions: Playwright (headless browser); slower and heavier: use only when needed.

## 3. Example: polite static scraper (Python)

```python
import time, random
from urllib.parse import urljoin
import httpx
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "research-bot/1.0 (contact: you@example.com)"}  # identify yourself honestly

def get(client, url, tries=4):
    for attempt in range(tries):
        r = client.get(url, timeout=20)
        if r.status_code == 200:
            return r.text
        if r.status_code in (429, 503):
            ra = r.headers.get("Retry-After", "")
            wait = int(ra) if ra.isdigit() else 2 ** attempt * 5   # Retry-After may be an HTTP date
            time.sleep(wait)
            continue
        r.raise_for_status()
        raise RuntimeError(f"Unexpected {r.status_code} for {url}")
    raise RuntimeError(f"Gave up on {url}")

rows = []
with httpx.Client(headers=HEADERS, follow_redirects=True) as client:
    page = 1
    while True:
        html = get(client, f"https://example.com/catalog?page={page}")
        soup = BeautifulSoup(html, "html.parser")
        items = soup.select("div.product")
        if not items:
            break
        for it in items:
            rows.append({
                "name": it.select_one("h2").get_text(strip=True),
                "price": it.select_one(".price").get_text(strip=True),
                "url": urljoin("https://example.com/", it.select_one("a")["href"]),
            })
        page += 1
        time.sleep(1 + random.random())   # rate limit: about 1 request/second or slower
```

## 4. Playwright for dynamic pages

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com/listings")
    page.wait_for_selector(".listing")
    data = page.locator(".listing").all_inner_texts()
    browser.close()
```
Prefer waiting for specific selectors over fixed sleeps; capture the underlying JSON responses with `page.on("response", ...)` when possible.

## 5. Selectors that survive

Prefer stable attributes (`data-*`, ids, semantic structure) over long brittle chains or generated class names; anchor on nearby labels; validate every record (required fields present, types parse) and log when extraction yields nothing.

## 6. Politeness and scale

Rate-limit (often 1 request/second or slower for small sites; follow crawl-delay), run during off-peak hours, cache responses (don't re-download unchanged pages; use ETag/Last-Modified), limit concurrency per domain, stop on repeated errors, and identify your bot with a contact. Heavy load can harm sites and get you blocked or in legal trouble.

## 7. Cleaning and storage

Normalize whitespace, parse prices/dates into typed values (with currency and timezone), deduplicate by stable keys, keep the source URL and scrape timestamp, and store as CSV/Parquet for analysis or a database for incremental updates.

## 8. Scheduling and monitoring

Cron, GitHub Actions schedules or a task queue; alert when record counts drop sharply or validation fails (sites change layouts without notice); keep raw HTML samples to debug breakages.

## 9. Debugging

- Empty results: content is rendered by JavaScript (check page source vs. DOM), wrong selector, or a consent/region page was served (inspect the HTML you actually received).
- 403: blocked user agent or bot protection; respect it rather than evading; consider asking the site for access or an API.
- 429: too fast: slow down, honor Retry-After.
- Encoding issues: use `response.encoding` or decode bytes explicitly.
- Logged-in pages: only with the user's own authorized account and within terms; reuse a session/cookies rather than logging in repeatedly; never store passwords in code.

## Output

A recommendation (API vs. scraping, with the compliance checks), a working scraper with rate limiting, retries and validation, selectors explained, data cleaning and storage steps, scheduling and monitoring setup, and fixes for failures.
