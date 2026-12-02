# GMACH Dragon 100: design records

Engineering design records for the GMACH Dragon 100 micro jet engine (100 N, 0.25 kg/s, 120 000 rpm, 3.2:1 compressor pressure ratio, centrifugal compressor, annular combustor, single-stage axial turbine).

| Folder | Contents |
|---|---|
| [`engine/`](engine/) | Engine knowledge base: design targets, architecture, component status, turbine design point, decision log and open items. Shaft fits and GD&T, start sequence and instrumentation, CFturbo workflow notes, in-house machining setup, technical animation. |
| [`turbine/rotor-axial-reduction-2026-11/`](turbine/rotor-axial-reduction-2026-11/) | Axial turbine rotor redesign in CFturbo: axial length 14.45 → 8.27 mm with the machined stator and 24 blades retained. Final settings, iteration log, throat and loading checks, mass estimate, CFturbo reports, open items (disc, FEA, CFD). |
| [`turbine/rotor-23-blade-throat-and-stacking-2026-12/`](turbine/rotor-23-blade-throat-and-stacking-2026-12/) | 23-blade rotor at 8.27 mm, versions 2.4 → 2.6: throat restored from 847 to 980 mm² through the wrap angle (10°), blade lean removed (radial stacking). 2.3 against 2.6 comparison, CFturbo reports, throat-vs-wrap and β control-point scripts. **Current rotor: 2.6.** |
| [`turbine/tip-clearance-2026-12/`](turbine/tip-clearance-2026-12/) | Rotor tip clearance and disc/blade strength: axisymmetric CalculiX model plus blade and shroud growth over four operating cases. Required shroud bore, burst margin, 316 vs IN718. Runnable scripts (`./run.sh`). |

Each design record has a `README.md` with the summary, final settings, method and open items, plus the source exports (CFturbo reports, screenshots) in subfolders.
