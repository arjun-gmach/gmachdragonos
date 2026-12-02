# Turbine rotor: 23 blades, throat and stacking (Dec 2026)

GMACH Dragon 100 axial turbine rotor, CFturbo project `turbine2.3` (CFturbo 2025 R1.2). This record follows the [November axial-length reduction](../rotor-axial-reduction-2026-11/) and covers the 23-blade rotor at 8.27 mm axial length: versions 2.4 to 2.6, run on 1–2 December 2026.

Version 2.4 cut the axial length but left the rotor throat 13 % undersized, so the rotor would choke. Versions 2.4b and 2.5 corrected the throat through the wrap angle, and 2.6 removed the blade lean that 2.4b and 2.5 had introduced. **2.6 is the current rotor.**

## Summary

| | 2.3 baseline | 2.4 | **2.6 (final)** |
|---|---|---|---|
| Rotor axial extension Δz | 14.45 mm | 8.27 mm | **8.27 mm** |
| Blades | 24 | 23 | **23** |
| Mean-line design mode | Conformal mapping | Blade angle | **Conformal mapping** |
| Wrap hub / mid / shroud | 13.5° | 12.6 / 12.6 / 13.1° | **10.0 / 10.0 / 10.0°** |
| Throat per passage (Blade edges) | 41.18 mm² | 36.82 mm² | **42.60 mm²** |
| Throat total | 988 mm² | 847 mm² | **980 mm²** (requirement ≈ 970 mm²) |
| Relative Mach at throat (design flow) | ≈ 0.87 | ≈ 1.01 (choked) | **≈ 0.88** |
| Throat gap / largest ball in passage | 5.27 / 5.27 mm | 4.63 / 4.63 mm | **5.32 / 5.32 mm** |
| LE lean / rake | 0° | 0–4.3° / 2.4° | **0° / ≤ 0.1°** |
| LE / TE thickness | 0.8 / 0.8 mm | 0.6 / 0.6 mm | **0.6 / 0.6 mm** |
| Max thickness hub / shroud | 1.575 / 1.646 mm | 1.356 / 1.323 mm | **1.356 / 1.323 mm** |

The stator, annulus, design point and velocity triangles are the same in every version. CFturbo's mean-line output (56.3 kW, η_tt 80 % as an input) is identical in all of them, so the comparison rests on the passage geometry.

## Iteration log

All reports are in [`cfturbo-reports/`](cfturbo-reports/). The 2.3 and 2.4b PDFs are printed images with no text layer. Throat values are from the **Blade edges** step.

| # | Report | Change | Wrap h / m / s | Throat per passage / total | Result |
|---|---|---|---|---|---|
| 0 | `00_turbine2.3_baseline-14.45mm-24-blades.pdf` | Baseline: Δz 14.45 mm, 24 blades, LE/TE 0.8 mm | 13.5° | 41.18 / 988 mm² | Throat matched. Under-loaded (midspan Zweifel ≈ 0.68) and heavy. Shroud thicker than hub (1.646 against 1.575 mm). |
| 1 | `01_turbine2.4_23-blades_wrap12.6.html` | Δz 8.27 mm, 23 blades, LE/TE 0.6 mm, thinner profile, Blade-angle mode, stacked at TE (100 %) | 12.6 / 12.6 / 13.1° | 36.82 / 847 mm² | Throat 13 % short; the rotor chokes (relative Mach ≈ 1.01 at the throat). Wrap carried over from the 14.45 mm rotor. Hub β curve undershoots βB2 (28.8° at 83 % chord, then back to 33.2°). |
| 2 | `02_turbine2.4b_blade-angle-mode_wrap7.5-9.4.pdf` | β control points raised in Blade-angle mode | 7.5 / 8.4 / 9.4° | 46.48 / 1069 mm² | Throat 10 % over. Each span took a different wrap and the blade is stacked at the TE, so the LE leans 10.2–11° (LE rake 11.8°). |
| 3 | `03_turbine2.5_conformal-wrap10_leaned.txt` | Conformal mapping, wrap 10°, stacking at LE (0 %) | 10.1 / 10.0 / 10.1° | 42.82 / 985 mm² | Throat on target. φLE = [1.9, 1.2, 0.4]° left over from 2.4b, so the whole blade leans 6.6° (rake 7.4° at LE and TE). |
| 4 | `04_turbine2.6_FINAL_conformal-wrap10_radial.txt` | φLE set to [0, 0, 0]° | 10.0 / 10.0 / 10.0° | **42.60 / 980 mm²** | **Final.** φTE = [10, 10, 10]°, lean 0°, rake ≤ 0.1°. Gap 5.32 mm. |

## Final CFturbo settings (rotor, `Impeller_1`, version 2.6)

| Dialog | Setting | Value |
|---|---|---|
| Main dimensions | Hub / shroud Ø, tip clearance | 62.5 / 79.2 mm, 0.396 mm |
| Meridional contour | Δz/Δr, Δz | 0.99, 8.267 mm |
| Meridional contour | LE / TE position | 2 % / 98 % (z = 0.165 / 8.101 mm) |
| Blade properties | Number of blades | 23 |
| Blade properties | βB1 hub / mid / shroud | 132.2 / 108.8 / 79.4° (automatic) |
| Blade properties | βB2 hub / mid / shroud | 33.2 / 30.0 / 26.9° (automatic, linear hub → shroud) |
| Blade properties | Slip δ hub / shroud | −5 / −5° |
| Blade properties | Blockage thickness LE / TE | 0.6 / 0.6 mm |
| Blade mean lines | Design mode | Conformal mapping, coupled mean lines |
| Blade mean lines | Stacking position | 0 % (LE) |
| Blade mean lines | Wrap angle Δφ | 10° |
| Blade mean lines | φLE / φTE | [0, 0, 0]° / [10, 10, 10]° |
| Blade mean lines | Overlap Δφ/t, overlap angle φB | 0.639, −5.7° |
| Blade profiles | Thickness hub (LE → TE control points) | 0 / 1.348 / 0.929 / 0 mm |
| Blade profiles | Thickness shroud (LE → TE control points) | 0 / 1.315 / 0.936 / 0 mm |
| Blade profiles | PS control points hub / shroud | 0.769, 1.119, 0.258, 0.303 / 0.778, 1.046, 0.274, 0.35 mm |
| Blade profiles | Max. thickness | 1.356 mm (hub), 1.323 mm (shroud), both at 29.2 % |
| Blade profiles | LE / TE | rounded / rounded |

Passage values (Blade edges): LE cross-section 59.0 mm² (blade-to-blade 7.358 mm), throat at TE 42.60 mm² (blade-to-blade 5.318 mm, hub-to-shroud 7.974 mm), largest sphere radius 2.659 mm.

## Method and checks

### Throat requirement

A_throat ≈ ṁ / (ρ₂ w₂) = 0.25 / (0.50 × 516) ≈ **970 mm²**

The local speed of sound at the rotor outlet (T₂ = 570.7 °C) is about 582 m/s. Throat relative velocity is ṁ / (ρ₂ · A_throat):

| Version | Throat total | w at throat | Relative Mach |
|---|---|---|---|
| 2.3 | 988 mm² | 506 m/s | 0.87 |
| 2.4 | 847 mm² | 590 m/s | 1.01 (choked) |
| 2.6 | 980 mm² | 510 m/s | 0.88 |

A choked rotor raises the stator exit pressure, cuts cu₁ and the work output, and lowers the turbine flow capacity, which moves the compressor operating line toward surge.

### Wrap angle sets the throat

With βB1, βB2 and axial length fixed, more wrap moves the turning toward the leading edge and leaves a more curved rear section, which narrows the passage at the trailing edge. The throat therefore grows as wrap is **reduced**. A 2D midspan cascade model of 2.4 (23 blades, b_x 7.94 mm, βB1 108.8°, βB2 30°, 2.4 thickness), [`analysis/throat_vs_wrap.py`](analysis/throat_vs_wrap.py):

| Wrap | Throat gap | Total throat |
|---|---|---|
| 13.4° | 4.68 mm | 858 mm² |
| 11.3° | 4.98 mm | 913 mm² |
| 8.9° | 5.39 mm | 989 mm² |
| 6.7° | 5.86 mm | 1074 mm² |

The model agrees with CFturbo for 2.4 to within about 3 %. In CFturbo itself, going from 2.4 to 2.4b changed the midspan wrap by −4.2° and the throat by +222 mm², about **53 mm² per degree** for this blade row.

As a scaling rule, 2.3 carried 13.5° over 13.9 mm of axial chord (about 1.0° per mm). Applied to 7.94 mm, that gives 8–9°. 2.4 had carried the long rotor's wrap onto the short one (1.6° per mm).

### Coupled wrap and stacking: where the lean came from

In Blade-angle mode each span's wrap is a result of its own β distribution. The spans have very different inlet angles (132° hub, 79° shroud), so the same control-point pattern gives different wraps (2.4b: 7.5 / 8.4 / 9.4°). With the blade stacked at the TE, the difference appears as LE lean. Each span's natural wrap for a near-linear β distribution is about 4.5° (hub), 9° (mid) and 12.5° (shroud). Giving each span its own wrap would lean the TE about 30° circumferentially.

Conformal mapping with one coupled wrap angle and equal φLE at every span keeps both edges radial. **φLE is the circumferential position of the leading edge, not the blade inlet angle.** βB1 stays matched to the stator exit flow. The absolute value of φLE is arbitrary because the rotor has no fixed clocking to the stator; only equal values across span matter.

### Why lean matters on this rotor

Centrifugal force on a blade section acts along the radius through that section. If the section sits at a different φ from the root, the force acts off the root's radial line, with a moment arm of r_hub · sin(Δφ).

For 2.5 (1.5° φ difference hub to tip, about 0.75° at the blade centre of mass): pull per blade about 3.7 kN, arm about 0.4 mm, root bending about **1.5 N·m**. On a section this thin that is roughly 150–300 MPa on top of the direct centrifugal stress. Gas bending at the root is about 0.02 N·m (tangential force about 5.5 N per blade), so lean cannot be used to offset it.

### Blade-angle mode control points

In Blade-angle mode CFturbo stores the mean-line β distribution as a Bezier curve. Its end points are βB1 and βB2 and the listed control points are **β in radians** at 25 / 50 / 75 % of the meridional length. This decoding reproduces all six wrap angles in reports 01 and 02 to within 0.1° ([`analysis/beta_control_points.py`](analysis/beta_control_points.py)).

Decoded 2.4 hub curve: β drops from 132° to 45° by mid-chord, undershoots βB2 to 28.8° at 83 % chord and returns to 33.2° at the TE, which is an S-bend at the trailing edge. 2.4b's curves are monotonic at every span. Conformal-mapping reports do not list the β control points; check the β-vs-m plot in the dialog.

### Blade loading (Zweifel)

Midspan estimate, force form with outlet axial velocity (incompressible):

| Version | Pitch at mean | b_x | s / b_x | Zweifel (mid) |
|---|---|---|---|---|
| 2.3 (24 blades, 13.87 mm) | 9.27 mm | 13.87 mm | 0.67 | ≈ 0.68 |
| 2.6 (23 blades, 7.94 mm) | 9.68 mm | 7.94 mm | 1.22 | ≈ 1.23 |

Going from 24 to 23 blades raises the pitch by 4.3 %. The November record gives hub Zweifel ≈ 1.25 (compressible) for 24 blades at the same axial length; with 23 blades the hub is about **1.30**, above the usual 0.8–1.2 range. CFturbo shows ψ = 1.15 in every version; that field is a setting and does not track the geometry.

### Mass

Blade mass scales with blade count and section thickness: (23 / 24) × (1.34 / 1.43) ≈ 0.90 of the November 24-blade rotor, about **12 g** for the blade row. With the November profiled-disc estimate (≈ 135 g), the wheel is about **147 g**. The 14.45 mm, 24-blade baseline with a solid disc is about 365–372 g.

### Manufacturing

| | 2.3 | 2.4 | 2.6 |
|---|---|---|---|
| Throat gap / largest ball | 5.27 mm | 4.63 mm | 5.32 mm |
| Tool that fits with margin | 4 mm | 3 mm | 4 mm |
| LE / TE thickness | 0.8 mm | 0.6 mm | 0.6 mm |
| Blade surface to finish (relative) | 1.0 | ≈ 0.66 | ≈ 0.66 |
| Overlap Δφ/t | 0.90 | 0.82 | 0.64 |

2.6 keeps the shorter blades and lower stock removal of 2.4 and restores the 4 mm tool access of 2.3. The 0.6 mm edges and thinner blades (about 40 % less flap stiffness than 2.3) need light finishing passes and blade support in 316.

## Comparison: 2.3 against 2.6

| | 2.3 (14.45 mm, 24 blades) | 2.6 (8.27 mm, 23 blades) |
|---|---|---|
| Weight | ≈ 365–372 g (solid disc) | ≈ 147 g (profiled disc), ≈ 210 g (solid disc) |
| Polar inertia | baseline | ≈ 45–55 % lower |
| Flow capacity | throat 988 mm² | throat 980 mm² |
| Loading (mid Zweifel) | ≈ 0.68, under-loaded, more wetted area | ≈ 1.23 mid, ≈ 1.30 hub |
| Trailing-edge blockage (TE / throat gap) | 0.15 | 0.11 |
| Machining | thicker, stiffer, longer cuts | shorter cuts, less stock, thinner edges |

## Open items

1. **Rotor material.** The [tip-clearance and burst study](../tip-clearance-2026-12/) shows 316 is not viable at 120 000 rpm: blade root stress 354 MPa against 156 MPa yield at 590 °C, and disc burst at about 0.89 × design speed. A hand check here (untapered blade, ρω²(r_t² − r_h²)/2 ≈ 340 MPa) agrees. IN718 gives a 1.30 burst margin.
2. **Re-run the tip-clearance study for 2.6:** 23 blades and the 2.6 blade section (max 1.356 / 1.323 mm, LE/TE 0.6 mm) in `config.py`. The study was set up for 24 blades.
3. **Hub loading.** Hub Zweifel ≈ 1.30 with 23 blades. Hub suction-side separation is the main aerodynamic risk of this blade row.
4. **β-vs-m curves for 2.6.** Confirm in the Blade mean lines dialog that β falls steadily from LE to TE at hub, mid and shroud, with no hump above βB1 or dip below βB2.
5. **Root fillet.** Add a hub fillet equal to the finishing tool's corner radius (about 0.5 mm for a 4 mm bull-nose) to the CAD before FEA.
6. **3D FEA** at 120 000 rpm and 110–120 % overspeed with metal at about 590 °C: blade root stress, hot tip growth against the 0.396 mm clearance, blade modes against 17-vane excitation (17 × 2000 rev/s ≈ 34 kHz).
7. **Blade count 24 → 23.** The change first appears in 2.4; the reports do not record the reason.

## Files

| Path | Contents |
|---|---|
| `cfturbo-reports/00_…` to `04_…` | CFturbo stage reports for each version: 2.3 and 2.4b as printed PDF, 2.4 as HTML export, 2.5 and 2.6 as tab-separated text |
| `analysis/throat_vs_wrap.py` | 2D midspan cascade model: throat gap against wrap angle and βB2 |
| `analysis/beta_control_points.py` | Decodes Blade-angle mode β control points and recomputes wrap per span |
