---
name: i18n-localization
description: Internationalize and localize software (web, mobile, backend), covering i18n architecture (externalized strings, message keys, ICU MessageFormat), libraries (i18next/react-i18next, FormatJS/react-intl, next-intl, vue-i18n, Angular i18n, gettext, Rails I18n, Django, Android resources, iOS String Catalogs, Flutter intl), plurals and gender with CLDR rules, interpolation and avoiding string concatenation, formatting dates, numbers, currencies and units with Intl APIs, time zones, right-to-left layouts and CSS logical properties, text expansion and fonts, locale detection and URL strategies for SEO (hreflang), translation workflows and translation management systems, machine translation with human review, pseudo-localization testing, and Unicode pitfalls (sorting, case, normalization, emoji). Use when someone is adding multiple languages to an app, fixing broken plurals or date formats, supporting Arabic or Hebrew, setting up a translation workflow, or preparing a product for new markets.
---

# Internationalization (i18n) and Localization (l10n)

## 1. Context

Platform and framework, target languages/regions (including RTL ones?), content types (UI strings, emails, marketing pages, user-generated content, legal), current state (hard-coded strings?), team (translators, budget), and release cadence.

**i18n** = making software ready for any locale (engineering). **l10n** = adapting it for a specific locale (translation, formats, culture).

## 2. Externalize strings

Move all user-visible text into resource files keyed by IDs; never build sentences by concatenation (word order differs across languages); give translators context (descriptions, screenshots, max length); use full sentences with placeholders.

Bad: `"You have " + n + " new " + (n === 1 ? "message" : "messages")`
Good (ICU MessageFormat):
```
{count, plural,
  =0 {You have no new messages}
  one {You have # new message}
  other {You have # new messages}}
```

## 3. Plurals, gender and select

Languages have different plural categories (CLDR: zero, one, two, few, many, other): English has 2 forms, Russian and Polish have more, Arabic has 6, Japanese/Chinese have 1. Use ICU plural/select or library equivalents (i18next uses `_one`, `_other`, etc. suffixes backed by `Intl.PluralRules`). Use `select` for gendered phrasing where needed.

## 4. Library picks

- **React**: react-i18next or react-intl (FormatJS); **Next.js**: next-intl (App Router support) or i18next.
- **Vue**: vue-i18n. **Angular**: built-in i18n or Transloco. **Svelte**: Paraglide JS, svelte-i18n.
- **Python/Django**: gettext (`gettext`, `ngettext`, `pgettext` for context), Babel for formatting. **Rails**: I18n with YAML. **Java**: ResourceBundle/ICU4J.
- **iOS**: String Catalogs (`.xcstrings`, Xcode 15+) with `String(localized:)`. **Android**: `strings.xml` with `plurals`. **Flutter**: `intl` with ARB files (`flutter gen-l10n`).

## 5. Formatting with Intl

Never hand-format dates, numbers or currency:
```js
new Intl.DateTimeFormat("de-DE", { dateStyle: "long" }).format(date);          // 5. März 2026
new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR" }).format(1234.5); // 1 234,50 €
new Intl.RelativeTimeFormat("es", { numeric: "auto" }).format(-1, "day");       // ayer
new Intl.ListFormat("en", { type: "conjunction" }).format(["a", "b", "c"]);     // a, b, and c
```
Output may contain non-breaking spaces (e.g. U+202F and U+00A0 in French numbers), so don't compare formatted strings to hand-typed literals in tests. Store timestamps in UTC, display in the user's time zone (IANA zone names), and use Temporal/date libraries for calendar math. Currency is data, not locale: store amount + currency code. Addresses, names (given/family order) and phone numbers vary: use flexible fields and libraries (libphonenumber).

## 6. Right-to-left (Arabic, Hebrew, Persian, Urdu)

Set `dir="rtl"` and `lang` on the `<html>` element; use **CSS logical properties** (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`) instead of left/right; mirror directional icons (arrows, back buttons) but not logos, media controls or numbers; handle bidirectional text with `dir="auto"` or `<bdi>` for user-generated content; test with real RTL content.

## 7. Layout and fonts

Allow text expansion (German and Finnish can be 30%+ longer than English; short strings expand more); avoid fixed-width buttons and text in images; support scripts with appropriate fonts and line heights (Thai, Devanagari, CJK); line breaking differs (CJK, Thai lack spaces).

## 8. Locale detection and routing

Detect from user preference > account setting > `Accept-Language` > geo-IP (as a hint only; never force); let users switch easily and remember the choice. For websites: locale in URL path (`/fr/...`) or subdomain/ccTLD, `hreflang` tags (including `x-default`), translated metadata and slugs where useful, and don't auto-redirect crawlers.

## 9. Translation workflow

- Extract keys automatically (i18next-parser, FormatJS CLI, `xgettext`), avoid unused/missing keys (linting, CI checks).
- Translation management systems (Crowdin, Lokalise, Phrase, Transifex, Weblate for open source) sync with Git, provide context screenshots, glossaries and translation memory.
- Machine translation or LLMs for drafts, with **human review** for anything user-facing or legal; keep a glossary and style guide per language (formality, e.g. tu/vous, du/Sie).
- Fallback chain (e.g. `pt-BR` → `pt` → `en`) and visible handling of missing keys in development.

## 10. Testing

**Pseudo-localization** (e.g. `[Ŧĥĩš ĩš ţęšţ ~~~]`) reveals hard-coded strings, truncation and encoding bugs before translation; test RTL; automated checks for placeholders mismatched in translations; screenshot tests per locale; native speaker review in context.

## 11. Unicode pitfalls

Use UTF-8 everywhere (database `utf8mb4` in MySQL); sort and compare with locale-aware collation (`Intl.Collator`, ICU); case conversion is locale-sensitive (Turkish dotted/dotless i); normalize (NFC) before comparing; string length in code units ≠ user-perceived characters (emoji, combining marks): use grapheme segmentation (`Intl.Segmenter`) for truncation and counters.

## Output

An i18n architecture for their stack, library setup with examples, message format conventions (plurals, placeholders, context), formatting utilities, RTL plan, locale routing and SEO setup, translation workflow and tooling, a testing plan with pseudo-localization, and a migration plan for hard-coded strings.
