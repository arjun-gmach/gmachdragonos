"""Turbine rotor tip-clearance and disc stress study.

Usage:  python3 run_study.py [--material 316|IN718] [--mesh 0.3] [--out results]
Writes results/<material>/summary.md, clearance.csv, stress plots, CalculiX decks.
"""
import argparse
import csv
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C  # noqa: E402
import rotor_axisym as R  # noqa: E402
from clearance import closure  # noqa: E402
from materials import prop  # noqa: E402


def plot_case(res, path, title):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.tri as mtri
    xy, idx = res["_xy"], res["_idx"]
    tris = np.array([[idx[n] for n in e[:3]] for e in res["_tri"]])
    t = mtri.Triangulation(xy[:, 1], xy[:, 0], tris)
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.5), constrained_layout=True)
    for a, val, lab in [(ax[0], res["_vm"], "von Mises stress [MPa]"),
                        (ax[1], res["_vm"] / res["_sy"], "von Mises / yield at local temperature")]:
        cs = a.tricontourf(t, val, levels=20, cmap="turbo")
        if "yield" in lab:
            a.tricontour(t, val, levels=[1.0], colors="k", linewidths=1.2)
        a.set_aspect("equal"); a.set_xlabel("axial z [mm]"); a.set_ylabel("radius r [mm]")
        fig.colorbar(cs, ax=a, label=lab)
    fig.suptitle(title)
    fig.savefig(path, dpi=130); plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--material", default=C.ROTOR_MATERIAL)
    ap.add_argument("--mesh", type=float, default=C.MESH_SIZE)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"))
    a = ap.parse_args()
    mat = a.material
    out = os.path.join(a.out, mat); os.makedirs(out, exist_ok=True)

    nodes, tri = R.build_mesh(a.mesh)
    rows, fea = [], {}
    for case in C.CASES:
        res = R.solve_case(os.path.join(out, "ccx"), nodes, tri, mat, case)
        fea[case[0]] = res
        rows.append(closure(mat, case, res["u_rim"]))
        plot_case(res, os.path.join(out, "stress_%s.png" % case[0]),
                  "%s rotor, case %s (%d rpm)" % (mat, case[0], case[1]))

    c_cold = max(r["needed"] for r in rows)
    gov = max(rows, key=lambda r: r["needed"])["case"]
    D_req = 2 * (C.R_TIP + c_cold)
    for r in rows:
        r["hot_clearance"] = c_cold - r["closure"] - C.ALLOW_MECH

    with open(os.path.join(out, "clearance.csv"), "w", newline="") as f:
        keys = ["case", "rpm", "u_rim", "blade_mech", "blade_therm", "u_tip", "u_casing",
                "closure", "min_margin", "needed", "hot_clearance", "root_stress", "blade_Sy", "blade_Su"]
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})

    L = []
    L.append("# Tip clearance and disc stress: %s rotor, %s shroud\n" % (mat, C.CASING_MATERIAL))
    L.append("Mesh: %d nodes, %d CAX6 elements (size %.2f mm). Allowance for bearing play, runout "
             "and rotor orbit: %.2f mm.\n" % (len(nodes), len(tri), a.mesh, C.ALLOW_MECH))
    L.append("## Required cold clearance\n")
    L.append("| | Value |\n|---|---|")
    L.append("| Required cold radial clearance | **%.3f mm** (set by `%s`) |" % (c_cold, gov))
    L.append("| Required shroud bore Ø (tip Ø %.2f mm) | **%.3f mm** |" % (2 * C.R_TIP, D_req))
    L.append("| Current shroud bore Ø | %.3f mm (clearance %.3f mm) |" % (2 * C.R_SHROUD_NOW, C.R_SHROUD_NOW - C.R_TIP))
    L.append("| Material to remove from shroud, radial | %.3f mm |" % max(0.0, C.R_TIP + c_cold - C.R_SHROUD_NOW))
    L.append("")
    L.append("## Radial growth per case (mm)\n")
    L.append("| Case | rpm | T bore / rim / blade / casing (°C) | Disc rim | Blade elastic | Blade thermal | Tip total | Shroud | Closure | Hot clearance |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for case, r in zip(C.CASES, rows):
        L.append("| %s | %d | %d / %d / %d / %d | %.3f | %.3f | %.3f | %.3f | %.3f | %.3f | %.3f |" % (
            r["case"], r["rpm"], case[2], case[3], case[4], case[5], r["u_rim"], r["blade_mech"],
            r["blade_therm"], r["u_tip"], r["u_casing"], r["closure"], r["hot_clearance"]))
    L.append("\nHot clearance = cold clearance − closure − %.2f mm allowance. Blade height 7.95 mm.\n" % C.ALLOW_MECH)
    L.append("## Strength\n")
    L.append("| Case | Blade root stress | Blade yield / UTS at T | Disc max von Mises (r, z) | Max VM / yield | Bore hoop | Avg hoop | Burst speed / case speed |")
    L.append("|---|---|---|---|---|---|---|---|")
    for case, r in zip(C.CASES, rows):
        f_ = fea[case[0]]
        L.append("| %s | %.0f MPa | %.0f / %.0f MPa | %.0f MPa (%.1f, %.1f) | %.2f | %.0f MPa | %.0f MPa | %.2f |" % (
            case[0], r["root_stress"], r["blade_Sy"], r["blade_Su"], f_["vm_max"], *f_["vm_max_at"],
            f_["vm_over_sy_max"], f_["bore_hoop"], f_["hoop_avg"], f_["burst_ratio"]))
    L.append("\nBurst speed from the average-hoop-stress method: ω_burst/ω = √(0.8·UTS(T_avg)/σθ,avg). "
             "Linear-elastic results; where von Mises exceeds yield the real stress redistributes plastically "
             "and the real growth is larger than shown.\n")
    open(os.path.join(out, "summary.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
