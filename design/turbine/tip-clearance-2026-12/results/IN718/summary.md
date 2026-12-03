# Tip clearance and disc stress: IN718 rotor, 316 shroud

Mesh: 54763 nodes, 27066 CAX6 elements (size 0.30 mm). Allowance for bearing play, runout and rotor orbit: 0.05 mm.

## Required cold clearance

| | Value |
|---|---|
| Required cold radial clearance | **0.292 mm** (set by `hot_restart`) |
| Required shroud bore Ø (tip Ø 78.41 mm) | **78.995 mm** |
| Current shroud bore Ø | 79.200 mm (clearance 0.395 mm) |
| Material to remove from shroud, radial | 0.000 mm |

## Radial growth per case (mm)

| Case | rpm | T bore / rim / blade / casing (°C) | Disc rim | Blade elastic | Blade thermal | Tip total | Shroud | Closure | Hot clearance |
|---|---|---|---|---|---|---|---|---|---|
| steady | 120000 | 400 / 560 / 590 / 550 | 0.265 | 0.009 | 0.067 | 0.341 | 0.370 | -0.029 | 0.271 |
| acceleration | 120000 | 100 / 300 / 560 / 350 | 0.130 | 0.009 | 0.063 | 0.202 | 0.215 | -0.013 | 0.255 |
| hot_restart | 120000 | 450 / 500 / 590 / 250 | 0.264 | 0.009 | 0.067 | 0.340 | 0.147 | 0.192 | 0.050 |
| overspeed120 | 144000 | 400 / 560 / 590 / 550 | 0.292 | 0.013 | 0.067 | 0.372 | 0.370 | 0.002 | 0.241 |

Hot clearance = cold clearance − closure − 0.05 mm allowance. Blade height 7.95 mm.

## Strength

| Case | Blade root stress | Blade yield / UTS at T | Disc max von Mises (r, z) | Max VM / yield | Bore hoop | Avg hoop | Burst speed / case speed |
|---|---|---|---|---|---|---|---|
| steady | 362 MPa | 922 / 1102 MPa | 1162 MPa (4.0, 4.1) | 1.22 | 1002 MPa | 537 MPa | 1.30 |
| acceleration | 362 MPa | 926 / 1108 MPa | 1197 MPa (4.0, 4.1) | 1.18 | 1031 MPa | 537 MPa | 1.33 |
| hot_restart | 362 MPa | 922 / 1102 MPa | 1039 MPa (4.0, 4.1) | 1.10 | 898 MPa | 537 MPa | 1.30 |
| overspeed120 | 522 MPa | 922 / 1102 MPa | 1598 MPa (4.0, 4.1) | 1.68 | 1379 MPa | 774 MPa | 1.08 |

Burst speed from the average-hoop-stress method: ω_burst/ω = √(0.8·UTS(T_avg)/σθ,avg). Linear-elastic results; where von Mises exceeds yield the real stress redistributes plastically and the real growth is larger than shown.

