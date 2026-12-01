# Tip clearance and disc stress: 316 rotor, 316 shroud

Mesh: 54763 nodes, 27066 CAX6 elements (size 0.30 mm). Allowance for bearing play, runout and rotor orbit: 0.05 mm.

## Required cold clearance

| | Value |
|---|---|
| Required cold radial clearance | **0.351 mm** (set by `hot_restart`) |
| Required shroud bore Ø (tip Ø 78.41 mm) | **79.111 mm** |
| Current shroud bore Ø | 79.200 mm (clearance 0.395 mm) |
| Material to remove from shroud, radial | 0.000 mm |

## Radial growth per case (mm)

| Case | rpm | T bore / rim / blade / casing (°C) | Disc rim | Blade elastic | Blade thermal | Tip total | Shroud | Closure | Hot clearance |
|---|---|---|---|---|---|---|---|---|---|
| steady | 120000 | 400 / 560 / 590 / 550 | 0.309 | 0.009 | 0.081 | 0.400 | 0.370 | 0.030 | 0.271 |
| acceleration | 120000 | 100 / 300 / 560 / 350 | 0.145 | 0.009 | 0.076 | 0.231 | 0.215 | 0.016 | 0.285 |
| hot_restart | 120000 | 450 / 500 / 590 / 250 | 0.307 | 0.009 | 0.081 | 0.398 | 0.147 | 0.251 | 0.050 |
| overspeed120 | 144000 | 400 / 560 / 590 / 550 | 0.337 | 0.014 | 0.081 | 0.432 | 0.370 | 0.062 | 0.239 |

Hot clearance = cold clearance − closure − 0.05 mm allowance. Blade height 7.95 mm.

## Strength

| Case | Blade root stress | Blade yield / UTS at T | Disc max von Mises (r, z) | Max VM / yield | Bore hoop | Avg hoop | Burst speed / case speed |
|---|---|---|---|---|---|---|---|
| steady | 354 MPa | 156 / 441 MPa | 1167 MPa (4.0, 4.1) | 5.96 | 1005 MPa | 525 MPa | 0.89 |
| acceleration | 354 MPa | 161 / 465 MPa | 1198 MPa (4.0, 4.1) | 4.46 | 1031 MPa | 525 MPa | 0.93 |
| hot_restart | 354 MPa | 156 / 441 MPa | 1025 MPa (4.0, 4.1) | 5.55 | 885 MPa | 525 MPa | 0.88 |
| overspeed120 | 510 MPa | 156 / 441 MPa | 1594 MPa (4.0, 4.1) | 8.14 | 1375 MPa | 756 MPa | 0.74 |

Burst speed from the average-hoop-stress method: ω_burst/ω = √(0.8·UTS(T_avg)/σθ,avg). Linear-elastic results; where von Mises exceeds yield the real stress redistributes plastically and the real growth is larger than shown.

