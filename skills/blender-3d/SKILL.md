---
name: blender-3d
description: Help with Blender for 3D modelling, texturing, rendering and animation, covering navigation and essential shortcuts, modelling workflows (box modelling, modifiers, topology, subdivision), UV unwrapping, materials with the Principled BSDF and node basics, lighting, Cycles vs. EEVEE render settings and noise, cameras and composition, rigging and animation basics, geometry nodes introduction, exporting to game engines and 3D printing, Python scripting for automation, and fixing common problems (flipped normals, shading artifacts, scale issues, slow renders). Use when someone is learning Blender, stuck on a modelling or rendering problem, or preparing models for games or printing.
---

# Blender 3D

## 1. Context

Blender version (ask which: 5.x is current and renamed or moved more UI; 4.x moved some menus and nodes vs. 3.x; EEVEE was rewritten as "EEVEE Next" in 4.2), goal (render, game asset, 3D print, animation), hardware (GPU for Cycles), and a description or screenshot of the problem. Give menu paths and shortcuts for the stated version; shortcuts assume the default keymap.

## 2. Essentials

Viewport: middle mouse orbit, Shift+MMB pan, scroll zoom, numpad for views (` key for the pie menu without a numpad). Modes: Tab (Object/Edit), 1/2/3 vertex/edge/face select in Edit Mode. G/R/S move/rotate/scale (+X/Y/Z to constrain, type numbers), E extrude, I inset, Ctrl+R loop cut, K knife, Ctrl+B bevel, M merge, F3 search for any operator. **Apply scale** (Ctrl+A → Scale) before modifiers, bevels, physics and export.

## 3. Modelling

Block out with primitives, then refine; keep topology mostly quads for subdivision and deformation; add support loops or bevel/crease edges to control Subdivision Surface sharpness. Useful modifiers: Mirror (with clipping), Subdivision Surface, Bevel, Solidify, Array, Boolean (clean up afterwards), Weighted Normal. 4.1 removed the mesh Auto Smooth setting: use Object → Shade Auto Smooth (adds a Smooth by Angle modifier) or Shade Smooth by Angle for hard-surface shading.

## 4. Common fixes

- **Dark patches/odd shading**: recalculate normals (Edit Mode → Mesh → Normals → Recalculate Outside, Shift+N); enable Face Orientation overlay (blue out, red in).
- **Duplicate vertices**: Mesh → Clean Up → Merge by Distance.
- **Modifiers look wrong**: unapplied scale or rotation.
- **Bevel uneven**: apply scale; check clamp overlap.
- **Object invisible in render**: render visibility (camera icon) in the Outliner, or it's outside the camera clip range.

## 5. UVs and materials

Mark seams on hidden edges, unwrap (U), check stretching with a checker texture, pack islands. Materials: Principled BSDF covers most real-world surfaces (base colour, roughness, metallic, normal map with a Normal Map node, colour space "Non-Color" for roughness/normal/metal maps). Image textures need correct colour spaces; procedural textures via noise/voronoi nodes; bake to images for game engines.

## 6. Lighting and rendering

Three-point lighting or an HDRI environment for realism; use real-world light strengths roughly; Filmic/AgX view transform (AgX is the default in 4.x) for natural highlights. **Cycles** (path tracing: realistic, slower) vs. **EEVEE** (real-time rasterization: fast, approximations). Cycles noise: enable denoising (OpenImageDenoise/OptiX), adaptive sampling, adjust samples, use GPU (Preferences → System → CUDA/OptiX/HIP/Metal), reduce light bounces and clamp fireflies sensibly. Composition: camera focal length, rule of thirds, depth of field.

## 7. Animation and rigging basics

Keyframes (I), Timeline/Dope Sheet/Graph Editor for timing and easing, armatures with automatic weights (Ctrl+P) for simple characters, Rigify for humanoids, shape keys for facial expressions. Render animations to image sequences (PNG/EXR) then encode, so crashes don't lose everything.

## 8. Export

- **Game engines** (glTF 2.0 for Godot/web, FBX for Unity/Unreal): apply transforms, check scale (metres), triangulate if needed, bake materials to textures, name objects clearly, check forward/up axes.
- **3D printing**: manifold (watertight) mesh, real-world units, minimum wall thickness for the printer/material, use the 3D-Print Toolbox (an extension from 4.2: Edit → Preferences → Get Extensions) to check, export STL or OBJ (built in; 3MF needs an extension).

## 9. Python and geometry nodes

Geometry Nodes for procedural modelling and scattering (start with Distribute Points on Faces → Instance on Points). Python (`bpy`) for automation: batch rename, export all objects, run scripts from the Scripting workspace or `blender -b file.blend --python script.py` for headless jobs.

## Output

Step-by-step instructions with menu paths and shortcuts for the stated Blender version, node setups described node-by-node, recommended settings with reasons, troubleshooting steps ordered from most to least likely cause, and `bpy` scripts when automation helps.
