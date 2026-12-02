# GMACH Dragon 100: engine knowledge base

Engine-level reference for the GMACH Dragon 100 micro jet engine: design targets, architecture, component status, start and control scheme, instrumentation, decisions and open items. Component design records with iteration history are in [`../turbine/`](../turbine/).

| File | Contents |
|---|---|
| [`README.md`](README.md) | This page: targets, architecture, component status, decisions, open items |
| [`shaft-assembly.md`](shaft-assembly.md) | Fits, tolerances, GD&T and drawing-review findings for the compressor/turbine shaft |
| [`instrumentation-and-control.md`](instrumentation-and-control.md) | Start sequence, ECU, sensors and measurement plan |
| [`cfturbo-workflow.md`](cfturbo-workflow.md) | CFturbo workflow notes and pitfalls from the turbine design work |
| [`manufacturing.md`](manufacturing.md) | In-house machining setup and NC-program conventions |
| [`gm100-technical-animation.md`](gm100-technical-animation.md) | Technical animation of the assembly: sequence, render materials, pipeline |

## Design targets

| Parameter | Value |
|---|---|
| Thrust | 100 N |
| Air mass flow | 0.25 kg/s |
| Rotor speed | 120 000 rpm |
| Compressor pressure ratio | 3.2 : 1 |
| Goal | Self-sustaining operation |

Self-sustaining operation comes first. Mach number and efficiency are secondary and do not block design decisions. Decisions favour practicality and cost over theoretical optimum, for example relaxed tolerance grades where function allows.

## Architecture

Single-spool micro gas turbine:

1. Centrifugal compressor with vaned diffuser and outer annulus
2. Annular combustor with liner
3. Single-stage axial turbine: 17-vane nozzle guide vane (stator) and unshrouded rotor
4. Exhaust nozzle

The rotating group (shaft, compressor wheel, turbine wheel) runs on two bearings. The CAD assembly is `Main_Assm212.step` (Onshape export, AP214, 27 parts / 60 instances).

## Turbine design point (CFturbo)

| Quantity | Value |
|---|---|
| Inlet total pressure / temperature | 3.15 bar / 700 °C |
| Pressure ratio total-to-static | 2.6 |
| Annulus hub / shroud Ø | 62.5 / 79.2 mm (mean Ø 70.85 mm) |
| Stator exit cu₁ (mean) / α₂ / Mach | 505.9 m/s / 19.6° / 0.941 |
| Stator critical area | 621.9 mm² |
| Rotor u (mean) / tip speed | 445.2 m/s / 497.6 m/s |
| Rotor outlet w₂ / relative Mach / ρ₂ | 516.2 m/s / 0.906 / 0.50 kg/m³ |
| Rotor outlet swirl cu₂ / α₂ | 4.6 m/s / 89° |
| Euler power | 56.3 kW (η_tt 80 % entered as input) |
| Degree of reaction | 0.392 |

The stator and rotor interface is synchronised: stator exit cu = rotor inlet cu = 505.9 m/s.

## Component status

### Compressor

Centrifugal, pressure ratio 3.2 at 0.25 kg/s and 120 000 rpm, with vaned diffuser. The turbine wheel was redesigned to bring its mass closer to the compressor wheel's.

### Combustor

Annular. Sized with the reference-velocity method, with the hole schedule split over primary, secondary and tertiary (dilution) zones. Butane is used for light-off and the liquid-fuel pump starts after preheat (see [instrumentation and control](instrumentation-and-control.md)).

### Turbine stator (NGV)

**Machined; geometry fixed.** 17 vanes, blade height 8.35 mm, axial extent 15 mm (z −15 to 0 mm), LE 1.5 mm, TE 0.5 mm, wrap 19.1°, stacked radially. Exit blade angle αBTE 18.2 / 20 / 22.4° hub / mid / shroud, free-vortex exit swirl (cu 581 m/s hub, 438 m/s shroud).

### Turbine rotor

Current version: **2.6**, 23 blades, 8.27 mm axial length, wrap 10°, throat 980 mm², radial stacking. Material is specified as 316 stainless. Records:

- [`../turbine/rotor-axial-reduction-2026-11/`](../turbine/rotor-axial-reduction-2026-11/): axial length 14.45 → 8.27 mm with 24 blades (Nov 2026)
- [`../turbine/rotor-23-blade-throat-and-stacking-2026-12/`](../turbine/rotor-23-blade-throat-and-stacking-2026-12/): 23-blade rotor, throat correction through wrap, radial stacking (Dec 2026)
- [`../turbine/tip-clearance-2026-12/`](../turbine/tip-clearance-2026-12/): tip clearance, disc and blade strength, 316 against IN718

Rotor blade count cannot be increased because of manufacturing constraints. Tip clearance is 0.396 mm; the plan is to set it by machining the shroud bore.

### Exhaust nozzle

Sized within a hard 50 mm axial length limit.

### Shaft assembly

Fits, tolerances and GD&T are set; see [`shaft-assembly.md`](shaft-assembly.md). A drawing review found ten issues, which are open.

## Analysis approach

- **No CFD on the engine.** Rotating-frame (MRF) setup cost is not justified for the current goal. Chord and passage effects are judged from throat area, Zweifel loading and FEA.
- **FEA on the turbine rotor**, run on the local server, including a hot tip-clearance check.
- **CFturbo mean-line results do not see chord.** Power, efficiency and velocity triangles are unchanged by axial length or blade count because η_tt is an input. Throat area against ṁ / (ρ₂ w₂) is the key passage check.

## Decision log

| Date | Decision | Basis |
|---|---|---|
| — | Wheel seats H8/k7 (relaxed from H7/k6) | Manufacturability; see shaft assembly |
| — | Rotor blade count not increased | Manufacturing constraint |
| — | Turbine material 316 stainless | Specified; under review (see open items) |
| — | No engine CFD; FEA on the turbine rotor | MRF setup cost against the self-sustaining goal |
| Nov 2026 | Rotor axial length 14.45 → 8.27 mm | Turbine wheel much heavier than compressor wheel; target close to 7 mm |
| Dec 2026 | Rotor wrap 10° in conformal mapping, coupled mean lines | Throat 980 mm² against 970 mm² required; 2.4 (12.6° wrap) choked |
| Dec 2026 | Rotor φLE equal at all spans (radial stacking) | A 6.6° lean adds about 1.5 N·m centrifugal bending at the root |

## Open items

1. **Turbine rotor material.** The tip-clearance study shows 316 is not viable at 120 000 rpm (blade root 354 MPa against 156 MPa yield at 590 °C; disc burst at about 0.89 × design speed). IN718 gives a 1.30 burst margin. Choose between a nickel-alloy wheel and a lower design speed.
2. **Re-run the strength and clearance study** with the 2.6 rotor (23 blades, 2.6 section).
3. **Hub loading** of the 23-blade rotor (hub Zweifel ≈ 1.30).
4. **CFturbo Euler / enthalpy power discrepancy** of about a factor of 2: rotor Tt drops 700 → 602.7 °C (≈ 98 K, about 98 kJ/kg) against 223 kJ/kg Euler work. Likely an internal Tt₂ calculation in CFturbo rather than the setup; resolve or document.
5. **Ten shaft-drawing issues** from the review.
6. **Stator–rotor axial gap** of 0.74 mm against bearing float and thermal growth.
7. **Integration and validation** of the full engine toward self-sustaining operation.

## Related documents outside this repository

- Engine specification sheet: 5-page PDF with GMACH branding, generated with Python / ReportLab
- CFturbo project `turbine2.3` (stator and rotor), CFturbo 2025 R1.2
- Onshape assembly `Main_Assm212`
