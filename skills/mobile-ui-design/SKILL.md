---
name: mobile-ui-design
description: Design mobile app screens and flows for iOS and Android, covering navigation patterns, layout and spacing, touch targets, typography, platform conventions (Apple Human Interface Guidelines, Material Design 3), forms, empty/loading/error states, onboarding, dark mode, accessibility, and handoff to SwiftUI, Jetpack Compose, Flutter or React Native. Use when someone is designing or reviewing a mobile app UI, wireframing screens, or turning a design into mobile code.
---

# Mobile UI Design

## 1. Start with the job, not the screens

Who is the user, the 1–3 core tasks they open the app for, and how often. Sketch the **flow** for each core task (fewest steps, fewest decisions), then design the screens the flow needs. Platform(s): iOS, Android, or both (cross-platform with per-platform conventions).

## 2. Navigation

- **Tab bar / bottom navigation** for 3–5 top-level destinations used often.
- **Stack (push) navigation** for drill-down; a clear back path (Android also has system back, including predictive back gestures, so never trap the user).
- **Modals/sheets** for short, self-contained tasks (compose, filter, confirm), with an obvious close/cancel.
- Avoid hiding primary destinations in a hamburger menu.

## 3. Layout and touch

- Touch targets: at least **44×44 pt** (Apple HIG) / **48×48 dp** (Material), with spacing between them.
- Thumb zone: primary actions within easy reach at the bottom on large phones.
- Spacing on a 4/8-point grid; generous margins (≈16 pt/dp side margins is common).
- Draw edge-to-edge and pad content with system insets (iOS: safe areas for the notch, Dynamic Island and home indicator; Android: WindowInsets, edge-to-edge enforced from Android 15 / API 35; React Native: react-native-safe-area-context). Support different screen sizes, landscape where it makes sense, and tablets/foldables if targeted.
- One primary action per screen, visually dominant.

## 4. Typography, color and dark mode

- Use the platform type scale (iOS text styles with Dynamic Type; Material type scale) and support user font scaling without truncating key content.
- Text contrast ≥ 4.5:1 (3:1 for large text and UI components); don't convey meaning by color alone.
- Design light and dark themes from semantic color tokens (background, surface, primary, onPrimary, error), not hard-coded hex values.

## 5. States every screen needs

Loading (skeletons for content, spinners only for short waits), empty (explain and offer the next action), error (what happened + how to fix + retry), offline, partial data, and success feedback. Long lists: pull-to-refresh and pagination/infinite scroll as appropriate.

## 6. Forms and input

Correct keyboard types (email, number, phone), autofill and password-manager support, inline validation after the field loses focus, clear labels (not placeholder-only), and the primary button visible above the keyboard. Ask for permissions (camera, location, notifications) in context, after explaining why.

## 7. Accessibility

Screen reader labels (VoiceOver/TalkBack) for icons and images, logical focus order, Dynamic Type/font scaling, reduced-motion support, and sufficient contrast. Test with the screen reader on.

## 8. Platform conventions

- **iOS**: navigation bar with large titles, SF Symbols, swipe-back gesture, sheets, system controls. On iOS 26+, use the system bars and controls so they adopt Liquid Glass; don't put custom opaque backgrounds under them.
- **Android**: Material 3 components (top app bar, FAB where appropriate, navigation bar), system back behavior, Material icons, dynamic color where it fits.
Shared brand, platform-native patterns: don't force iOS patterns onto Android or vice versa.

## Output

For design requests: the flow, a screen list, then per screen a structured wireframe description (regions top to bottom, components, states) or a Mermaid flow diagram. For code: implement in the user's framework (SwiftUI, Jetpack Compose, Flutter, React Native) using its standard components and theming. For reviews: issues ranked by impact with specific fixes.
