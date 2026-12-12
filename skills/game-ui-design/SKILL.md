---
name: game-ui-design
description: Design and build game user interfaces including HUDs, menus, inventories, dialogue boxes, settings screens, tutorials and onboarding, for PC, console and mobile, in Unity (UI Toolkit/uGUI), Unreal (UMG/Common UI), Godot (Control nodes) or web games. Covers readability during play, controller and keyboard navigation, scaling across resolutions and aspect ratios, game accessibility options, juice and feedback, and performance. Use when someone is designing or implementing a game's UI or UX, or fixing UI that is hard to read or navigate.
---

# Game UI Design

## 1. Know the context

Genre and pace (twitch shooter vs. turn-based), platforms and inputs (mouse/keyboard, gamepad, touch), target resolutions and aspect ratios (16:9, 16:10, ultrawide, Steam Deck 16:10, phones with notches), art style, and engine. The UI must never fight the gameplay for attention.

## 2. Types of UI

- **Diegetic** (exists in the world: a wrist display), **spatial** (in 3D space but not in-world: waypoints), **meta** (screen effects: red vignette for damage), **non-diegetic** (classic HUD overlay). Choose per element; mix deliberately.
- Put critical info (health, ammo, objective) where the eye already is, usually near the crosshair or the player character, not in far corners on large screens.

## 3. HUD readability

- Show only what the player needs *now*; fade or hide context-dependent elements (ammo when not in combat, minimap in cutscenes).
- High contrast against any background: outlines, drop shadows or subtle backplates behind text and icons.
- Prioritize with size, colour and motion. Reserve red/flashing for real danger.
- Numbers vs. bars: bars for quick reads, numbers for precision; combine where it matters.
- Test at the smallest target screen (handheld, phone) and from couch distance for TV.

## 4. Menus and navigation

- Every screen fully navigable by controller and keyboard with a visible focus state; define explicit navigation (up/down/left/right neighbours), wrap where sensible, and remember the last focused item when returning.
- Consistent confirm/back buttons per platform; show the correct button glyphs for the device in use and switch dynamically when the player changes input.
- Short paths to common actions (resume, settings, restart); confirm destructive actions (quit without saving, delete save).
- Mobile: thumb-reachable controls, tap targets ≥ ~44–48 pt/dp, safe areas for notches and home indicators, no hover-dependent info.

## 5. Scaling

Anchor elements to screen edges/corners with safe-zone margins (TV overscan and notches); use resolution-independent layouts (Unity Canvas Scaler "Scale With Screen Size", Unreal DPI scaling curve, Godot anchors/containers and stretch mode); offer a **UI scale** slider; test ultrawide so HUD elements don't drift to the far edges (option to constrain HUD to 16:9).

## 6. Accessibility options (high value, often cheap)

Subtitles with size/background options and speaker names; text size and UI scale; colourblind-friendly design (don't rely on colour alone; add shapes/icons) and optional filters; remappable controls; toggle alternatives to hold inputs; reduce camera shake/flashing; difficulty and assist options. The Game Accessibility Guidelines and Xbox Accessibility Guidelines are good checklists.

## 7. Feedback and juice

Immediate response to every input (hover/focus scale, sound, subtle animation, haptics on gamepad/phone); short transitions (~100–300 ms) that never block input; reward moments (level up, loot) can be bigger. Keep it consistent; too much juice becomes noise.

## 8. Implementation tips

- **Unity**: UI Toolkit for menus/editor-like UI; uGUI still common for in-world UI. Split static and frequently changing elements into separate canvases to avoid rebuilding everything each frame.
- **Unreal**: UMG widgets; Common UI plugin for cross-platform input routing and gamepad navigation; avoid heavy per-frame bindings (use events).
- **Godot**: Control nodes with Containers for layout, Themes for consistent styling, `focus_neighbor_*` properties for gamepad navigation.
- Focus and safe areas: Unity uGUI uses Selectable Navigation = Explicit and `EventSystem.SetSelectedGameObject`, with safe areas from `Screen.safeArea`; Unreal Common UI uses `GetDesiredFocusTarget`; Godot uses `grab_focus()` and `DisplayServer.get_display_safe_area()`.
- Localization: leave room for ~30–40% longer text, avoid text baked into images, support different fonts/scripts.

## Output

For design: a screen flow, wireframe description per screen (layout, elements, states, navigation map), and a style guide (fonts, colours, icon rules). For implementation: engine-specific code/setup steps. For reviews: issues ranked by player impact.
