---
name: shopify-store
description: Set up, customize and grow a Shopify store, covering store setup and settings, themes and the theme editor, Liquid customization and theme app extensions, product listings and collections, shipping, taxes and payments settings, apps, SEO, conversion optimization, email marketing, analytics, and troubleshooting. Use when someone is building or improving a Shopify store, editing Liquid or a Shopify theme, writing product pages, or trying to increase store sales.
---

# Shopify Store

## 1. Context

Plan, theme (an Online Store 2.0 theme like Dawn/Horizon, or a paid theme), what's sold (physical, digital, services, subscriptions), markets and currencies, fulfilment (self, 3PL, dropshipping, print on demand), current traffic and conversion numbers, and installed apps. Work on a **duplicated theme** (Online Store → Themes → Duplicate) and preview before publishing.

## 2. Setup checklist

Store name and domain, legal pages (refund, privacy, terms, shipping; Shopify's templates are a starting point, not legal advice), payment providers, tax settings for the regions sold to (tax obligations depend on location and thresholds; confirm with an accountant), shipping zones and rates (flat, free-over-threshold, calculated), checkout settings, notification emails branded, staff accounts with least privilege and 2FA, test orders before launch with Shopify Payments test mode, or the Bogus Gateway (Shopify Payments must be deactivated first).

## 3. Products and collections

- **Product pages**: clear title, benefit-led description with scannable details (size, materials, care, compatibility), high-quality photos from several angles plus in-use shots, variants set up properly (not separate products for each size), accurate inventory and SKUs, shipping/returns info near the buy button, real reviews only.
- **Collections**: automated (rules by tag/type/price) for scale, manual for curated sets; clear navigation menus.
- Metafields and metaobjects for structured extra info (specs, size charts) displayed through the theme editor.

## 4. Theme customization

- Theme editor first (sections and blocks on every page in OS 2.0 themes).
- Code edits in Liquid: `layout/theme.liquid`, `sections/`, `blocks/` (theme blocks in Horizon-era themes), `snippets/`, `templates/*.json`, `assets/`, `config/settings_schema.json`, `locales/`. Example: show a metafield:
```liquid
{% if product.metafields.custom.care_instructions != blank %}
  <div class="care">{{ product.metafields.custom.care_instructions | metafield_tag }}</div>
{% endif %}
```
- Metaobject references (e.g. a size chart): `{{ product.metafields.custom.size_chart.value.title }}` and loop over list fields from `.value`.
- Use Shopify CLI (`shopify theme dev` for local preview, `shopify theme push --unpublished`) and git for version control. Keep customizations in new sections/snippets where possible so theme updates are easier.
- Apps should add storefront features through **theme app extensions/app blocks**, not by injecting code into theme files; when uninstalling apps, check for leftover code.

## 5. Conversion

Fast pages (compress images, limit apps and third-party scripts, check with PageSpeed Insights), clear value proposition above the fold, trust signals that are true (real reviews, clear returns, contact info), simple navigation and search, mobile-first layout, shipping costs shown early, accelerated checkouts (Shop Pay, Apple/Google Pay), abandoned checkout emails, and sensible upsells. Change one thing at a time and measure.

## 6. Marketing and SEO

Unique titles/meta descriptions per product and collection, descriptive image alt text, clean URLs (Shopify sets `/products/` and `/collections/` paths), blog content answering buyer questions, Google & YouTube and other sales channels, email marketing with consent (Shopify Email or another tool): welcome series, abandoned cart, post-purchase, win-back. Follow ad platform rules and consumer protection laws (no fake scarcity or fake reviews).

## 7. Analytics

Shopify Analytics for sessions, conversion rate, AOV, returning customer rate, top products; set up the Google & YouTube channel for GA4/ads tracking and respect consent settings (Customer Privacy API/cookie banner where required).

## 8. Troubleshooting

Broken layout after an edit: compare with the last working theme version (theme code editor has file history) or the duplicated backup. Liquid errors appear in the storefront; check object names and blank checks. checkout.liquid and Additional Scripts are retired: customize checkout with the checkout editor (branding), Checkout UI extensions (information/shipping/payment steps are Plus-only; Thank you and Order status pages work on all plans), Shopify Functions for discount, shipping and payment logic (replacing Shopify Scripts), and web pixels (Customer events) for tracking. Payment holds, payouts and account reviews go to Shopify Support.

## Output

Step-by-step admin instructions or Liquid/JSON code for the specific theme, product copy ready to paste, and a prioritized list of conversion improvements with how to measure each.
