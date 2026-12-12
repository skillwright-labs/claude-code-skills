---
name: cad-3d-modeling
description: Create parametric 3D models in code with OpenSCAD, CadQuery or build123d, and help with FreeCAD, Fusion and Onshape workflows. Designs printable parts with real tolerances, wall thicknesses and fits, exports STL/STEP/3MF, and checks 3D-printing and CNC manufacturability. Use when someone wants to design a part, enclosure, bracket, mount or replacement piece, write OpenSCAD or CadQuery code, or prepare a model for 3D printing.
---

# CAD & 3D Modeling

## 1. Gather requirements

- What the part does, what it attaches to, and the **critical dimensions** (with units, measured with calipers if possible). Ask for a photo or sketch with measurements.
- Manufacturing method: FDM printing, resin, CNC, laser-cut. Material (PLA, PETG, ABS/ASA, nylon, aluminum…) and the loads, temperatures or outdoor exposure it faces.
- Printer bed size or stock size.

## 2. Model parametrically

Put every important dimension in named variables at the top so the user can adjust and re-render.

```openscad
// Wall-mount bracket, all units mm
width = 40; depth = 30; height = 25; wall = 3;
hole_d = 4.5;            // M4 clearance; add printer hole compensation only if test prints come out tight
$fn = 64;

difference() {
    union() {
        cube([width, depth, wall]);                 // base plate
        cube([width, wall, height]);                // upright
    }
    for (x = [10, width - 10])
        translate([x, depth * 0.6, -1]) cylinder(d = hole_d, h = wall + 2);
}
```
Use OpenSCAD for simple CSG parts; CadQuery or build123d (Python) when fillets, chamfers, STEP export or complex sketches are needed:

```python
import cadquery as cq
from cadquery import exporters

part = (cq.Workplane("XY").box(40, 30, 3)
        .faces(">Z").workplane().pushPoints([(-10, 0), (10, 0)]).hole(4.5)
        .edges("|Z").fillet(2))
exporters.export(part, "part.step")   # or "part.stl"
```

## 3. Design for 3D printing (FDM rules of thumb)

- Walls: at least 2–3 perimeters (~1.2–2 mm with a 0.4 mm nozzle); thicker for load.
- Overhangs: keep under ~45° or add chamfers instead of downward-facing fillets; design to avoid supports where possible.
- Holes: printed holes come out undersized. Add ~0.2–0.4 mm to diameters, or print undersize and drill. Horizontal holes may need a teardrop shape.
- Fits (tune per printer): ~0.1–0.2 mm clearance per side for snug fits, ~0.3–0.5 mm for sliding/loose fits. Recommend a small test print for critical fits.
- Orientation affects strength: layers are weakest in tension between layers, so orient so loads run along the layers.
- Threads: heat-set inserts or captive nuts for repeated assembly, rather than printed threads in small sizes.
- Add fillets where stress concentrates; minimum feature size ≳ nozzle diameter × 2.

For CNC: inside corners need a radius at least the tool radius; avoid deep narrow pockets; specify tolerances only where they matter. For laser cutting: account for kerf.

## 4. Check and export

- Render and check the model is manifold (no holes/zero-thickness faces); in OpenSCAD use F6 render, then export STL or 3MF. Use STEP for exchange with other CAD tools and CNC shops.
- State the overall bounding box and confirm it fits the printer.
- Suggest slicer settings (layer height, infill %, perimeters, supports) suited to the function.

## Safety

Printed parts are not suitable for safety-critical loads (climbing, child seats, vehicle parts, pressure vessels, food contact without food-safe materials and processes). Say so when a request heads there.

## Output

Deliver the full parametric code, a list of the variables and what they control, the assumptions you made, and printing/manufacturing notes. If tools are available, run OpenSCAD or CadQuery to verify it renders and export the file.
