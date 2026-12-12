---
name: ui-polish
description: Make an existing web or app interface look professional. Audits spacing, typography, color, hierarchy, alignment, states and accessibility, then fixes them with concrete CSS/Tailwind changes. Use when the user says their UI looks amateur, ugly, cluttered or "AI-generated", asks for better UI or web design, or wants a design review of a page or component.
---

# UI Polish

Most "ugly" interfaces fail on a few fundamentals, not on a lack of decoration. Fix those first, with small concrete changes, before adding anything new.

## 1. Look at it first

Get a screenshot or run the app if you can. Read the CSS/components. Note the platform (marketing site, dashboard, mobile app) and any existing design system or brand colors, and keep to them.

## 2. Audit in this order (highest impact first)

**Spacing**
- Use one spacing scale (4 or 8 px based: 4, 8, 12, 16, 24, 32, 48, 64). Replace one-off values.
- Related items closer together than unrelated ones (proximity shows grouping). Give sections generous space between them.
- Consistent padding inside cards, buttons and inputs.

**Typography**
- At most 2 font families; usually one is enough.
- A clear type scale (e.g. 12/14/16/20/24/32/40). Body text 16 px on web, line-height ~1.5, line length ~60–75 characters.
- Create hierarchy with size **and** weight **and** color (muted gray for secondary text), not size alone.

**Color**
- One primary/brand color for actions, neutrals for everything else, plus semantic colors (success, warning, error) used only for meaning.
- Use a neutral scale (gray-50 to gray-900) instead of pure black on pure white; very dark gray text reads softer.
- Contrast: at least 4.5:1 for normal text, 3:1 for large text and UI components (WCAG 2.2 AA, same thresholds as 2.1; large text = 24 px regular or ~18.7 px bold). Compute the ratio from relative luminance or use a contrast checker; don't eyeball it.

**Hierarchy**
- Each screen has one primary action, visually strongest. Secondary actions are outline or ghost buttons.
- Squint test: the most important thing should still stand out when blurred.
- Remove borders and boxes that add no meaning; use spacing or subtle background shifts instead.

**Alignment and layout**
- Align to a grid; avoid near-misses (elements 2–3 px off).
- Left-align body text. Center only short headings or single elements.
- Constrain content width on wide screens (e.g. max-width ~1100–1280 px for pages, ~680 px for reading).

**States and details**
- Hover, focus (visible focus ring, never `outline: none` without a replacement), active, disabled, loading, empty and error states.
- Consistent corner radius and shadow levels (2–3 shadow sizes, not ten).
- Icons from one set at consistent sizes.

**Responsive and accessible**
- Touch targets at least ~44×44 px on mobile.
- Test at 375 px, 768 px and desktop widths.
- Labels on every input (placeholders aren't labels); meaningful alt text; keyboard navigable.

## 3. Avoid the generic AI look

Purple-to-blue gradients on everything, glassmorphism cards, emoji as icons, every section centered, and identical three-card feature rows make a site look template-made. Prefer a restrained palette, real content, varied section layouts, and one distinctive choice (a typeface, an accent color, an illustration style) used consistently.

## 4. Deliver

1. The top 5 issues, each with *why it hurts* and the exact fix.
2. The code changes (CSS/Tailwind/component edits) as a diff.
3. If possible, a before/after screenshot. Otherwise tell the user what to look at.

Keep changes inside the existing stack. Don't introduce a new UI library unless asked.
