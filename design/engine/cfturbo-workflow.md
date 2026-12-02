# CFturbo workflow notes

Collected from the Dragon 100 axial turbine work (CFturbo 2025 R1.2, project `turbine2.3`). Details and numbers are in the turbine design records.

## Stage setup

- **Impeller before stator.** CFturbo designs the impeller (rotor) first. The degree of reaction is a stage property set on the impeller, not a separate stator parameter.
- **Stator exit angle.** Setting the stator αBTE to "Automatic" makes the stator solve on its own, independent of the rotor. Keep the impeller on "Upstream swirl" and set αBTE manually; **"Set αTE"** derives the stator trailing-edge angle from the rotor's cu₁ requirement.
- **Interface check.** Stator exit cu must equal rotor inlet cu (505.9 m/s at mean for Dragon 100).

## Angles and positions

- **β convention.** Blade and flow angles are measured from the circumferential direction. A larger βB2 means a more axial outlet, less turning and a larger throat.
- **φLE / φTE are positions, not angles of the blade.** They set where the leading and trailing edges sit around the circumference in the conformal map. βB1 / βB2 are the blade inlet and outlet angles. Changing φLE does not change incidence.
- **Equal φLE at all spans gives a radial leading edge.** With coupled mean lines and one wrap angle, φTE is then equal too and the whole blade is radially stacked. Unequal φLE leans the blade; on a rotor this adds centrifugal bending at the root.

## Mean-line design modes

| Mode | Wrap angle | Use |
|---|---|---|
| Conformal mapping | Entered directly; one value for all spans with coupled mean lines | Throat tuning and radial stacking |
| Blade angle | Result of each span's β distribution; differs between spans with different βB1 | Shaping the loading distribution |

- In **Blade-angle mode** the control points are **β in radians** on a Bezier curve whose end points are βB1 and βB2, at 25 / 50 / 75 % of the meridional length.
- Spans with very different inlet angles get different wraps from the same control-point pattern. With stacking at the TE, that shows up as LE lean.
- Control points carried over from one mode to the other can leave kinks or leftover φLE offsets. Check φLE, lean and rake after switching modes.

## Throat and wrap

- **Wrap angle is not rescaled when the axial extension changes.** Rescale it roughly in proportion to axial chord after changing Δz.
- **Throat grows as wrap is reduced** (βB1, βB2, chord fixed): less wrap keeps the rear of the blade straighter and opens the passage at the TE. For the 23-blade, 8.27 mm rotor, about 53 mm² of total throat per degree of wrap.
- **βB2 moves the throat much less than wrap** once the wrap is too large for the chord.
- **Throat check:** Blade edges → Throat → Cross section area × blade count, against ṁ / (ρ₂ w₂).

## Results that don't mean what they seem

- **Mean-line power and efficiency do not see chord or blade count.** η_tt is an input and ζh, ζs default to zero.
- **The Zweifel coefficient in Blade properties is a setting.** It stays at 1.15 whatever the axial length or blade count; calculate Zweifel separately.
- **Euler against enthalpy power** differ by about a factor of 2 in this project (rotor Tt drop 98 K against 223 kJ/kg Euler work). Likely an internal Tt₂ calculation; not caused by the setup.
- **Rounded edges.** With "Leading/Trailing edge rounded" on, the thickness list ends in 0; the physical edge is the rounded cap.
- **Overlap Δφ/t below 1** is normal for an axial turbine.

## Export

Export blades and hub surface, not a solid, for CAD.
