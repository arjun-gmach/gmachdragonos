# GM-100 technical animation

Source model: `Main_Assm212.step` (Onshape export, AP214, 27 parts / 60 instances).

Interactive version (artifact): https://claude.ai/artifact/1azVv7Q5Zn6iT1i6EuSCVf
Video: 1920×1080, 30 fps, 40 s, rendered from the same scene.

## Sequence

1. 0–5 s: Assembly hero shot, GMACH logo on the casing
2. 5–13 s: Exploded view with part labels (CAD part names shown as codes)
3. 13–16 s: Half-section A–A sweep. Cut faces are hatched, and the rotating group (shaft, compressor, turbine) is shown in orange.
4. 16–29 s: Air start to 30 % N1, ignition at 20 s, acceleration to 120 000 rpm. Airflow particles run blue to orange through the flow path. Combustor flame and exhaust plume.
5. 29–40 s: Section closes, rear three-quarter view running, end card

## Render materials

These are appearance choices for the animation, not material specifications.

- Compressor: polished aluminium
- Intake shroud and diffuser: machined aluminium
- Casing: hard-anodised graphite
- Shaft: polished steel
- Liners, NGV, turbine and nozzle: steel/Inconel with procedural heat tint
- Fuel distribution: copper
- O-rings: black elastomer
- Screws: black oxide

## Notes

- The airflow, combustor flame and exhaust plume are illustrative. They are not driven by CFD or combustor data.
- The flow path follows the CAD passages: impeller hub/shroud, vaned diffuser, outer annulus, liner, NGV/turbine, nozzle.
- The on-screen figures are the project design targets: 100 N, 120 000 rpm, PR 3.2, 0.25 kg/s.
- Pipeline: OpenCASCADE (OCP) tessellation at 0.02 mm chordal / 0.3 rad. Each part instance is exported as one merged mesh, quantised with gltfpack and rendered in three.js.
