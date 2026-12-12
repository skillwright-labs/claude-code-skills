---
name: web-accessibility
description: Make websites and web apps accessible and audit them against WCAG 2.2 AA, covering semantic HTML and landmarks, headings, alt text, colour contrast, keyboard navigation and focus management, forms with labels and errors, ARIA used correctly (and when not to use it), accessible modals, menus, tabs and custom components, motion and reduced-motion, screen reader testing, automated tools (axe, Lighthouse) and their limits, and accessibility statements and legal context to verify (ADA, Section 508, the European Accessibility Act). Use when someone wants an accessibility audit, needs to fix a11y issues, is building accessible components, or must meet WCAG.
---

# Web Accessibility

## 1. Approach

Target WCAG 2.2 Level AA unless told otherwise. Automated tools (axe DevTools, Lighthouse, WAVE) catch only part of the issues (roughly 30–40% of WCAG criteria; Deque reports ~57% of real-world issues by volume); always add manual keyboard and screen reader checks. Prefer native HTML elements over ARIA: "no ARIA is better than bad ARIA". Legal requirements vary by country and sector (US ADA/Section 508, EU European Accessibility Act applying from June 2025, UK Equality Act and public sector regulations): describe them generally and suggest legal advice for compliance questions.

## 2. Quick audit checklist

| Area | Check |
|---|---|
| Structure | One `<h1>` (best practice, not a WCAG requirement), logical heading levels, landmarks (`header`, `nav`, `main`, `footer`), `lang` on `<html>`, unique page `<title>` |
| Images | Meaningful `alt`; `alt=""` for decorative; text not baked into images; complex charts have text summaries |
| Contrast | Text ≥ 4.5:1 (large text ≥ 3:1), UI components and focus indicators ≥ 3:1 |
| Keyboard | Everything reachable and operable with Tab/Shift+Tab/Enter/Space/arrows; no keyboard traps; logical order; visible focus not hidden behind sticky headers (2.2) |
| Forms | Visible `<label>` for every input, instructions before fields, errors in text tied with `aria-describedby`, required fields indicated, `autocomplete` attributes for personal data |
| Links/buttons | `<a href>` for navigation, `<button>` for actions; descriptive text (not "click here"); target size at least 24×24 CSS px (2.2) |
| Media | Captions for video, transcripts for audio, no autoplay with sound, pause controls for moving content |
| Motion | Respect `prefers-reduced-motion`; nothing flashes more than 3 times per second |
| Zoom/reflow | Usable at 200% zoom and 320 px width without horizontal scrolling |
| Dynamic content | Status messages announced (`role="status"`/`aria-live="polite"`); focus moved sensibly after route changes |
| Dragging | Single-pointer alternative to any drag interaction (2.5.7) |
| Consistent help | Help mechanisms in the same place across pages (3.2.6) |
| Redundant entry | Don't make users re-enter information already given in the same process (3.3.7) |
| Authentication | No cognitive tests (puzzles) as the only option; allow paste and password managers (2.2) |

## 3. Components

- **Modal dialog**: native `<dialog>` with `showModal()` (the page outside becomes inert, focus moves inside and Escape closes; still verify focus returns to the trigger) or a well-tested library; label it (`aria-labelledby`), move focus inside on open, return focus to the trigger on close.
- **Disclosure/accordion**: `<button aria-expanded="false" aria-controls="panel-id">` toggling a region (or native `<details>/<summary>`).
- **Tabs**: `role="tablist"`, `role="tab"` with `aria-selected`, `role="tabpanel"`; arrow keys move between tabs (follow the ARIA Authoring Practices Guide pattern).
- **Menus**: most site navigation is a list of links, not `role="menu"` (reserve that for application menus with full keyboard support).
- **Custom controls**: if you must build one, give it a role, name, state and full keyboard behaviour; prefer native `<select>`, checkboxes and radios styled with CSS.
- **Icons-only buttons**: accessible name via visually hidden text or `aria-label`.

```html
<button type="button" class="icon-btn" aria-label="Close dialog">
  <svg aria-hidden="true" focusable="false">…</svg>
</button>
```

## 4. Testing routine

1. Automated scan (axe) on key pages and states; fix violations.
2. Keyboard-only pass through every interactive flow (sign-up, checkout, search, menus, modals).
3. Screen reader spot checks: NVDA or JAWS + Chrome/Firefox (Windows), VoiceOver + Safari (macOS/iOS), TalkBack (Android): headings list, landmarks, form labels, announcements.
4. Zoom to 200%/400% and narrow viewport; Windows high contrast / forced colours.
5. Include disabled users in usability testing where possible.
Add axe checks to CI (e.g. `@axe-core/playwright`) and lint rules (`eslint-plugin-jsx-a11y`) to prevent regressions.

## 5. Reporting

For each issue: WCAG success criterion (e.g. 1.4.3 Contrast (Minimum)), severity (blocker/serious/moderate/minor), location, who is affected, how to reproduce, and the fix with code. Accessibility statement: conformance level, known issues, contact for feedback, date.

## Output

A prioritized issue list mapped to WCAG criteria, corrected code for each fix, accessible component patterns, a testing checklist, and (if asked) an accessibility statement draft, without claiming legal compliance.
