# Turbine rotor tip clearance and disc stress (Dec 2026)

Hot tip clearance of the 8.27 mm axial turbine rotor ([redesign record](../rotor-axial-reduction-2026-11/)) against the shroud ring. The study gives the cold shroud bore to machine. The same model gives disc and blade strength, which decides whether the clearance result is usable.

## Results

### Shroud bore

| Rotor / shroud | Required cold radial clearance | Required shroud bore Ø | Current bore Ø 79.20 mm (0.395 mm) |
|---|---|---|---|
| 316 / 316 | 0.351 mm (hot restart governs) | 79.112 mm | No material removal needed |
| IN718 / 316 | 0.292 mm (hot restart governs) | 78.995 mm | No material removal needed |

Tip Ø 78.41 mm. Includes 0.05 mm for bearing play, runout and rotor orbit, and a 0.05 mm minimum running gap in normal cases (no running gap required at 120 % overspeed).

Hot running clearance with the current 79.20 mm bore, 316 rotor: 0.27 mm steady (3.4 % of blade height), 0.05 mm in the hot-restart case.

**Sensitivity to the hot-restart shroud temperature** (the governing assumption):

| Shroud temperature at hot restart | 316 rotor: bore Ø / radial removal | IN718 rotor: bore Ø / radial removal |
|---|---|---|
| 350 °C | 78.977 mm / none | 78.860 mm / none |
| 250 °C (baseline) | 79.112 mm / none | 78.995 mm / none |
| 150 °C | 79.240 mm / 0.020 mm | 79.124 mm / none |
| 20 °C (shroud fully cold, disc still hot) | 79.406 mm / 0.103 mm | 79.289 mm / 0.044 mm |

Measuring shroud and disc temperatures through a shutdown and restart on the rig sets this case. The thermocouple plan covers the shroud.

### Strength: 316 rotor is not viable at 120 000 rpm

| | 316 | IN718 |
|---|---|---|
| Blade root centrifugal stress (untapered) | 354 MPa | 362 MPa |
| Blade yield / UTS at 590 °C | 156 / 441 MPa | 922 / 1102 MPa |
| Disc burst speed / design speed (steady temperatures) | **0.89**, about 107 000 rpm | 1.30, about 156 000 rpm |
| Disc max von Mises / yield (bore) | 5.96 | 1.22 |
| Average disc hoop stress | 525 MPa | 537 MPa |

- **316 blades.** Root stress is 2.3 times the 0.2 % yield and above the 1000 h rupture strength (248 MPa at 593 °C). The blades stretch plastically and creep, which closes the tip clearance by more than this elastic study shows.
- **316 disc.** The average hoop stress (525 MPa) exceeds what 316 supports at the disc's mean temperature. Burst is predicted at about 107 000 rpm, below design speed. This follows from tip speed and density, not from the disc shape: a uniform disc of the same rim width still gives a burst ratio of about 0.94.
- **IN718** gives a 1.30 burst margin and blade stress at about 40 % of yield. The assumed disc still yields locally at the bore (von Mises / yield 1.22), so the disc needs a wider or deeper boss before the design is final.

The clearance result for the 316 rotor holds only up to the speed at which the rotor stays elastic.

## Model

| Item | Method |
|---|---|
| Disc | Axisymmetric CalculiX model, CAX6 elements, Gmsh mesh. Centrifugal load, temperature field T(r), blade pull as a radial rim traction. Temperature-dependent E and mean CTE. |
| Blades | 24 untapered blades, section area 11.0 mm² (mean thickness 1.02 mm × camber length 10.85 mm, from CFturbo report 06). Root pull 3894 N per blade at 120 000 rpm (316). Radial stretch = ∫σ/E dr + thermal. |
| Shroud ring | Thermal growth at shroud temperature plus gas-pressure hoop growth (0.8 bar gauge, 3 mm wall). |
| Clearance | Cold clearance = max over cases (tip growth − shroud growth + allowance + running gap). |
| Burst | Average-hoop-stress method: ω_burst/ω = √(0.8 · UTS(T_avg) / σθ,avg). |
| Checks | Average hoop stress 525 MPa against 524 MPa by hand (hoop force per radian / section area). Blade stretch checked by hand. Mesh converged: rim growth unchanged and bore stress within 0.5 % between 0.8, 0.3 and 0.15 mm meshes. |

## Assumptions

All inputs are in [`config.py`](config.py).

| Input | Value | Basis |
|---|---|---|
| Rotor and shroud material | 316 (IN718 rotor as comparison) | Specified 316 |
| 316 properties | Typical UTS, 0.2 % yield, 1000 h rupture, mean CTE (AK Steel 316/316L data bulletin); typical austenitic modulus | [`materials.py`](materials.py) |
| Disc profile | Ø8 mm bore; boss r 4–9 mm, 10 mm wide; web tapering 6 → 3 mm; rim 4 mm deep × 8.27 mm wide; fillets 1.5 mm (concave), 0.5 mm (convex) | Assumed; replace with CAD |
| Shroud ring | 3 mm wall, free to grow | Assumed |
| Blade temperature | 590 °C | Rotor-relative total temperature T₁ + w₁²/2cp |
| Disc temperature | T_bore + (T_rim − T_bore)·x², x from bore to rim | Assumed |
| Mechanical allowance | 0.05 mm | Assumed bearing play + runout + orbit |

| Case | rpm | Bore / rim / blade / shroud (°C) |
|---|---|---|
| steady | 120 000 | 400 / 560 / 590 / 550 |
| acceleration (blades hot, disc and shroud lagging) | 120 000 | 100 / 300 / 560 / 350 |
| hot_restart (disc soaked hot, shroud cooled) | 120 000 | 450 / 500 / 590 / 250 |
| overspeed120 | 144 000 | 400 / 560 / 590 / 550 |

## Running it

```bash
sudo apt install -y calculix-ccx python3-pip
pip install --user gmsh numpy matplotlib
cd design/turbine/tip-clearance-2026-12
./run.sh            # 316 rotor
./run.sh IN718      # IN718 rotor
./run.sh 316 0.15   # finer mesh
```

Each run writes `results/<material>/summary.md`, `clearance.csv`, `stress_<case>.png`, and the CalculiX decks and `.frd` results in `ccx/` (not committed; open with `cgx` or ParaView). One run solves four cases in under a minute on two cores.

## Next steps

1. **Rotor material:** 316 does not reach 120 000 rpm. Options are a nickel alloy wheel (IN718 or IN713C), or a lower design speed with 316. Burst speed scales with the square root of UTS/ρ, so 316 at 0.89 × 120 000 ≈ 107 000 rpm with no margin.
2. **Disc boss:** for IN718, widen or deepen the boss until bore von Mises is below yield. Re-run with the CAD profile in `config.py`.
3. **Shroud temperature on the rig:** log shroud and disc-side temperatures through shutdown and hot restart to replace the 250 °C hot-restart assumption.
4. **3D cyclic-sector model** from the CFturbo STEP: blade root stress concentration, blade modes against the 17-vane excitation (about 34 kHz).
