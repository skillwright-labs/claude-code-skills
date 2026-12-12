---
name: graphic-design
description: Create and critique graphic design work such as logos, brand identities, social media graphics, posters, flyers, thumbnails, infographics and presentation visuals. Covers layout and hierarchy, typography pairing, colour palettes and contrast, grids, whitespace, file formats and print specs, and builds designs as SVG, HTML/CSS, Python (Pillow) or step-by-step instructions for Canva, Figma, Illustrator or Affinity. Use when someone needs a design made or improved, a colour palette or font pairing, or print/export specs.
---

# Graphic Design

## 1. Brief

Purpose (inform, sell, announce), audience, where it will be seen (phone feed, billboard, A4 print), the one message, required elements (logo, date, URL, QR code), brand colours/fonts, size, and examples they like. The one message decides everything else.

## 2. Hierarchy and layout

- Viewers should get the main point in 1–3 seconds: one dominant element (headline or image), then a secondary line, then details.
- Create hierarchy with size, weight, colour and position. Don't make everything bold.
- Use a grid and consistent margins; align edges (left-aligned text is easiest to read); group related items (proximity) and repeat styles (consistency).
- Whitespace is a feature: crowded designs read as cheap and confusing.
- Limit to ~2 typefaces and ~3 colours (+ neutrals).

## 3. Typography

- Pair a distinctive display face with a readable text face, or use one family in different weights. Safe free choices: Inter, Source Sans 3, IBM Plex, Roboto, Lora, Merriweather, Playfair Display (Google Fonts, open licences).
- Body text: comfortable size (≥ 16 px on screen, ~9–12 pt in print), line height ~1.4–1.6, line length ~45–75 characters.
- Avoid: stretched/distorted type, all-caps paragraphs, too many styles, text over busy images without an overlay.
- Check font licences for commercial and logo use.

## 4. Colour

- Build palettes from one brand colour: a dominant neutral, a primary, an accent used sparingly (roughly 60/30/10).
- Contrast: text ≥ 4.5:1 against its background (3:1 for large text, i.e. ≥ 24 px regular or ≥ 18.66 px bold, and for icons and essential graphics); don't rely on colour alone (consider colour-blind viewers).
- Screen uses RGB/hex; professional print uses CMYK (or Pantone/spot colours). Bright RGB colours can look duller in print, so proof first.

## 5. Formats and specs

| Use | Spec |
|---|---|
| Logo master | SVG/vector (AI, EPS, PDF) + PNG with transparency; versions: full colour, one-colour, reversed, icon |
| Social posts | Check current platform sizes (e.g. 1080×1350 or 1080×1440 portrait, 1080×1080 square, 1080×1920 stories) |
| Print | 300 ppi, CMYK, bleed 3 mm (EU) or 0.125 in (US) per the printer's spec, keep text inside a safe margin, export PDF/X if the printer asks |
| Web graphics | SVG for icons/logos, WebP/PNG/JPEG for images, optimized file sizes |

## 6. Logos

Simple enough to recognise at 16 px (favicon) and in one colour; avoid trends that date quickly, thin hairlines and gradients-only versions. Deliver a small brand sheet: logo variants, clear-space rule, colours (hex/RGB/CMYK), fonts. Avoid copying existing trademarks; suggest a trademark search before the user invests in a name or mark.

## 7. Building it

- **SVG** for logos, icons and simple graphics (editable, scalable).
- **HTML/CSS** for social graphics or posters, then screenshot/export at the exact size.
- **Pillow (Python)** for batch graphics (e.g. 50 quote cards from a CSV).
- HTML and Pillow produce RGB only. For print, export an RGB PDF at 300 ppi and ask the printer to convert, or use Scribus or Affinity for CMYK and PDF/X.
- **Canva/Figma/Illustrator/Affinity**: give step-by-step instructions with exact sizes, fonts, hex codes and positions.
AI image generators can help with illustrations; check the tool's licence terms for commercial use and don't imitate a living artist's distinctive style or real brands.

## Critique format

What works → the biggest problem (usually hierarchy or clutter) → 3–5 specific fixes with values ("increase headline to 72 px", "change accent to #E4572E for contrast") → optional revised version.
