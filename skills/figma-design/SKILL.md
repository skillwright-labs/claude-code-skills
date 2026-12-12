---
name: figma-design
description: Help people design efficiently in Figma, covering file and page organization, frames vs. groups vs. sections, Auto Layout (direction, spacing, padding, hug/fill/fixed, wrap, min/max sizes), constraints and responsive resizing, components, variants and component properties, instances and overrides, variables and modes (colour, spacing, light/dark themes), styles, grids and layout guides, prototyping (interactions, smart animate, overlays, variables in prototypes), Dev Mode handoff, naming conventions, design system libraries, accessibility checks, and common mistakes. Use when someone is building UI in Figma, structuring a design system, fixing Auto Layout behaviour, setting up variables or themes, or preparing designs for developers.
---

# Figma Design

## 1. Context

What they're designing (app screens, website, design system, slides), team size and plan (variable modes depend on plan: Free/Starter allows 1 mode per collection, so no light/dark switching; Professional allows several; Organization/Enterprise more; Dev Mode needs a paid plan with a Dev or Full seat, Code Connect an Organization or Enterprise plan; check Figma's current pricing page), whether a library already exists, the target platform (iOS, Android, web breakpoints), and the specific problem (a component won't resize, variants are unmanageable, handoff is messy). Features evolve quickly: if a menu name differs, describe the concept and suggest checking Figma's help centre.

## 2. File organization

Pages for stages or areas (Cover, Explorations, Ready for dev, Components, Archive), **sections** to group frames and mark status, consistent frame names ("Checkout / Payment / Error"), and a cover thumbnail. Use **frames** (not groups) for anything that needs layout, clipping, fills or Auto Layout; groups only for loose bundles.

## 3. Auto Layout essentials

- Direction (horizontal, vertical, wrap), gap between items, padding, alignment.
- Resizing per layer: **Hug** (fit content), **Fill** (take remaining space in the parent's Auto Layout), **Fixed**.
- Min/max width for responsive components (e.g. buttons that grow to a max).
- Absolute position for badges or close buttons inside Auto Layout frames.
- Nesting: build from the inside out (icon + label → button → button group → toolbar).
Common fixes: a child won't stretch (set Fill on the child and ensure the parent isn't Hug in that direction), text doesn't wrap (set text to Fill width / fixed width with auto height), unexpected spacing (check "space between" vs. fixed gap, and hidden layers).

## 4. Components and variants

Create main components on a Components page; use **variants** for states and sizes (Type=Primary/Secondary, Size=S/M/L, State=Default/Hover/Disabled) and **component properties** (boolean to show/hide icons, instance swap for icons, text properties for labels) to avoid variant explosion. Name properties consistently, use slash naming for organization, document usage in the component description, and publish to a team library. In instances, override text and swaps rather than detaching; detaching breaks updates.

## 5. Variables and styles

Variables for raw values (colour primitives, spacing, radius, numbers, strings, booleans); semantic aliases referencing primitives (`color/bg/surface` → `gray/50`); **modes** for light/dark themes, brands or densities; scoping variables to relevant properties. Styles remain useful for typography, effects and gradients. Keep a token naming scheme aligned with code (helps developers map to CSS variables or design tokens).

## 6. Responsive design

Constraints for non-Auto-Layout frames (left/right, scale), layout grids (columns, gutters, margins) per breakpoint, and Auto Layout with Fill for fluid layouts; test by resizing frames. Design key breakpoints (e.g. 375, 768, 1280+) instead of every width.

## 7. Prototyping

Connections between frames with triggers (on click, while hovering, after delay), smart animate for matching layer names, overlays for modals and menus, scroll behaviour (fixed headers), interactive components (variant changes on hover/click inside a component), and variables/conditionals for richer prototypes. Keep a clear flow starting point.

## 8. Accessibility

Contrast (WCAG 4.5:1 for normal text, 3:1 for large text and UI components) using contrast plugins or built-in checks, touch targets (~44×44 pt iOS, 48×48 dp Android; WCAG 2.2 SC 2.5.8 sets a 24×24 CSS px minimum), visible focus states as variants, not relying on colour alone, readable type sizes, and annotations for screen reader labels and heading order.

## 9. Developer handoff

Mark frames "ready for dev", use Dev Mode for specs, measurements, variables and code snippets; name layers meaningfully; link components to code via Code Connect where set up; annotate behaviour (loading, empty, error states), responsive rules and interactions; export assets with correct formats (SVG for icons, @2x/@3x PNG or WebP for bitmaps).

## 10. Common mistakes

Groups instead of frames, detached instances everywhere, hard-coded colours instead of variables, inconsistent spacing values, missing states (hover, disabled, error, empty), and giant files (split libraries; archive old explorations).

## Output

Step-by-step Figma instructions for the specific task (with exact Auto Layout and resizing settings), a component and variant structure, a variable/token naming scheme, a page/file organization plan, accessibility checks, and a handoff checklist.
