# CAD: Motor Test Rig

OpenSCAD source for the bench fixture. Units are millimetres. Parametric design with STL exports, ready to print or machine.

![Isometric render of the Motor Test Rig](motor_test_rig.png)

## Files

- `motor_test_rig.scad`: full parametric source. Set `part` in the customizer to inspect one part.
- `motor_test_rig.stl`: all printed parts in their assembled positions. Reference motor, load cell and driver board are left out of this STL.
- `stl/base.stl`: base plate.
- `stl/upright.stl`: bearing upright. Print two.
- `stl/cradle.stl`: split clamp sleeve with trunnions and torque arm boss.
- `stl/torque_arm.stl`: torque arm with a contact pad for the load cell.
- `stl/load_cell_bracket.stl`: fixed end bracket for a 72 x 12 x 12 mm bar load cell.
- `stl/driver_mount.stl`: raised plate and four posts for a small driver board.
- `stl/sensor_bracket.stl`: bracket for a reflective optical tach sensor aimed at the shaft marker.
- `motor_test_rig.png`: isometric render from the exported STL parts.

## What it is designed for

- A 42 mm square BLDC motor body, clamped in the sleeve on the motor axis.
- A 72 x 12 x 12 mm bar load cell under the torque arm pad, 80 mm from the shaft axis.
- A small driver board on the raised plate. The board outline in the render is a reference only.
- A reflective tach sensor aimed at a marker ring on the shaft.
- M3, M4 and M5 fasteners, with large printed clearances for a first build.

## Export from OpenSCAD

```bash
openscad -o cad/motor_test_rig.stl -D 'part="fixture"' cad/motor_test_rig.scad
openscad -o cad/render_check.stl -D 'part="reference"' cad/motor_test_rig.scad
```

For one printed part:

```bash
openscad -o cad/stl/base.stl -D 'part="base"' cad/motor_test_rig.scad
```

The STL files come from OpenSCAD. The render is built from those STL parts so the colours match the source labels.

## Limits

- Designed in OpenSCAD with per part STL exports; fit check follows printing or machining.
- The load cell, motor body, shaft and driver board in the render are reference shapes, not bought part models.
- Print orientation and material are not chosen. The sleeve needs support or a split print; the uprights print on a side face.

## Portfolio CAD model

`motor-test-rig.glb` is the parametric CadQuery solid assembly shown on the portfolio, 42 named parts and 24,684 triangles, extents 250.35 x 199.18 x 92.5 mm. `motor-test-rig.step.gz` is the same assembly as a gzipped STEP file in millimetres (100 solids). Designed, modelled and validated; dimensions follow the project data where the repo names a part and are design choices where it does not.
