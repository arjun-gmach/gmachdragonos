"""Axisymmetric FEA of the turbine disc (Gmsh mesh, CalculiX CAX6 solve).

Model plane: x = radius, y = axial (mm, N, MPa, t/mm^3). Loads per case:
centrifugal body force, temperature field T(r), and the 24 blades' centrifugal
pull applied as a radial traction on the rim. Outputs rim radial growth and
disc stresses.
"""
import math
import os
import subprocess

import numpy as np

import config as C
from materials import MATERIALS, prop


# ---------------------------------------------------------------- geometry ---
def _round_corners(verts, radii, n_arc=10):
    """Closed polygon -> point list with circular fillets at each vertex."""
    pts, is_fillet = [], []
    n = len(verts)
    for i in range(n):
        p0, p1, p2 = (np.array(verts[(i - 1) % n]), np.array(verts[i]),
                      np.array(verts[(i + 1) % n]))
        R = radii[i]
        if R <= 0:
            pts.append(tuple(p1)); is_fillet.append(False); continue
        a, b = p0 - p1, p2 - p1
        la, lb = np.linalg.norm(a), np.linalg.norm(b)
        a, b = a / la, b / lb
        theta = math.acos(np.clip(np.dot(a, b), -1, 1))
        d = R / math.tan(theta / 2)
        d = min(d, 0.45 * la, 0.45 * lb)
        R_eff = d * math.tan(theta / 2)
        t1, t2 = p1 + a * d, p1 + b * d
        bis = (a + b) / np.linalg.norm(a + b)
        c = p1 + bis * (R_eff / math.sin(theta / 2))
        a1 = math.atan2(*(t1 - c)[::-1]); a2 = math.atan2(*(t2 - c)[::-1])
        da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        for k in range(n_arc + 1):
            ang = a1 + da * k / n_arc
            pts.append((c[0] + R_eff * math.cos(ang), c[1] + R_eff * math.sin(ang)))
            is_fillet.append(True)
    return pts, is_fillet


def disc_profile():
    zc = C.RIM_WIDTH / 2
    hb, wi, wo, hr = C.BOSS_WIDTH / 2, C.WEB_T_INNER / 2, C.WEB_T_OUTER / 2, C.RIM_WIDTH / 2
    r_rim_in = C.R_HUB - C.RIM_DEPTH
    v = [(C.R_BORE, zc - hb), (C.R_BOSS, zc - hb), (C.R_BOSS, zc - wi),
         (r_rim_in, zc - wo), (r_rim_in, zc - hr), (C.R_HUB, zc - hr),
         (C.R_HUB, zc + hr), (r_rim_in, zc + hr), (r_rim_in, zc + wo),
         (C.R_BOSS, zc + wi), (C.R_BOSS, zc + hb), (C.R_BORE, zc + hb)]
    cv, cc = C.FILLET_CONVEX, C.FILLET_CONCAVE
    radii = [0, cv, cc, cc, cv, 0, 0, cv, cc, cc, cv, 0]
    return v, radii


def build_mesh(size=None):
    import gmsh
    size = size or C.MESH_SIZE
    v, radii = disc_profile()
    pts, fil = _round_corners(v, radii)
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.add("disc")
    tags = [gmsh.model.geo.addPoint(x, y, 0,
                                     min(size, C.MESH_SIZE_FILLET) if f else size)
            for (x, y), f in zip(pts, fil)]
    lines = [gmsh.model.geo.addLine(tags[i], tags[(i + 1) % len(tags)])
             for i in range(len(tags))]
    loop = gmsh.model.geo.addCurveLoop(lines)
    gmsh.model.geo.addPlaneSurface([loop])
    gmsh.model.geo.synchronize()
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.SecondOrderLinear", 1)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 1)
    gmsh.model.mesh.generate(2)
    ntags, coords, _ = gmsh.model.mesh.getNodes()
    xyz = coords.reshape(-1, 3)[:, :2]
    nodes = {int(t): xyz[i] for i, t in enumerate(ntags)}
    etypes, _, enodes = gmsh.model.mesh.getElements(2)
    gmsh.finalize()
    tri6 = enodes[list(etypes).index(9)].reshape(-1, 6).astype(int)
    # enforce counter-clockwise ordering (positive area in the r-z plane)
    for e in tri6:
        p = [nodes[n] for n in e[:3]]
        area = (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[2][0] - p[0][0]) * (p[1][1] - p[0][1])
        if area < 0:
            e[[1, 2]] = e[[2, 1]]; e[[3, 5]] = e[[5, 3]]
    return nodes, tri6


# ------------------------------------------------------------------- solve ---
def blade_pull(mat, rpm):
    """Centrifugal force of one untapered blade at its root, N."""
    w = rpm * 2 * math.pi / 60
    rho = MATERIALS[mat]["rho"] * 1e-12           # t/mm^3
    return rho * C.BLADE_AREA * w ** 2 * (C.R_TIP ** 2 - C.R_HUB ** 2) / 2


def disc_T(r, T_bore, T_rim):
    x = np.clip((r - C.R_BORE) / (C.R_HUB - C.R_BORE), 0, 1)
    return T_bore + (T_rim - T_bore) * x ** C.DISC_T_EXP


def write_inp(path, nodes, tri6, mat, case):
    name, rpm, T_bore, T_rim, _, _, _ = case
    w2 = (rpm * 2 * math.pi / 60) ** 2
    tol = 1e-6
    rim_nodes = [n for n, p in nodes.items() if abs(p[0] - C.R_HUB) < tol]
    bore_nodes = [n for n, p in nodes.items() if abs(p[0] - C.R_BORE) < tol]
    p_rim = -C.N_BLADES * blade_pull(mat, rpm) / (2 * math.pi * C.R_HUB * C.RIM_WIDTH)
    faces = []
    for eid, e in enumerate(tri6, 1):
        for k, (a, b) in enumerate([(0, 1), (1, 2), (2, 0)], 1):
            if abs(nodes[e[a]][0] - C.R_HUB) < tol and abs(nodes[e[b]][0] - C.R_HUB) < tol:
                faces.append((eid, k))
    M = MATERIALS[mat]
    with open(path, "w") as f:
        f.write("*HEADING\nGMACH turbine disc, case %s\n*NODE, NSET=NALL\n" % name)
        for n, p in nodes.items():
            f.write("%d, %.6f, %.6f\n" % (n, p[0], p[1]))
        f.write("*ELEMENT, TYPE=CAX6, ELSET=EALL\n")
        for eid, e in enumerate(tri6, 1):
            f.write("%d, %s\n" % (eid, ", ".join(str(x) for x in e)))
        f.write("*NSET, NSET=NBORE\n" + "\n".join(map(str, bore_nodes)) + "\n")
        f.write("*NSET, NSET=NRIM\n" + "\n".join(map(str, rim_nodes)) + "\n")
        f.write("*MATERIAL, NAME=M\n*ELASTIC\n")
        for T, E in zip(*M["E"]):
            f.write("%.1f, %.3f, %.1f\n" % (E * 1e3, M["nu"], T))
        f.write("*EXPANSION, ZERO=20.\n")
        for T, a in zip(*M["alpha"]):
            f.write("%.4e, %.1f\n" % (a * 1e-6, T))
        f.write("*DENSITY\n%.4e\n" % (M["rho"] * 1e-12))
        f.write("*SOLID SECTION, ELSET=EALL, MATERIAL=M\n")
        # axial restraint at one bore node only (mid-width), so thermal growth is free
        zc = C.RIM_WIDTH / 2
        anchor = min(bore_nodes, key=lambda n: abs(nodes[n][1] - zc))
        f.write("*BOUNDARY\n%d, 2, 2\n" % anchor)
        f.write("*INITIAL CONDITIONS, TYPE=TEMPERATURE\nNALL, 20.\n")
        f.write("*STEP\n*STATIC\n*DLOAD\nEALL, CENTRIF, %.6e, 0., 0., 0., 0., 1., 0.\n" % w2)
        for eid, k in faces:
            f.write("%d, P%d, %.5f\n" % (eid, k, p_rim))
        f.write("*TEMPERATURE\n")
        for n, p in nodes.items():
            f.write("%d, %.2f\n" % (n, disc_T(p[0], T_bore, T_rim)))
        f.write("*NODE FILE\nU, NT\n*EL FILE\nS\n*END STEP\n")
    return rim_nodes, bore_nodes, len(faces), p_rim


def read_frd(path):
    blocks, cur, name = {}, None, None
    with open(path) as f:
        for line in f:
            if line.startswith(" -4"):
                name = line.split()[1]; cur = blocks.setdefault(name, {})
            elif line.startswith(" -1") and cur is not None:
                n = int(line[3:13]); s = line[13:].rstrip("\n")
                cur[n] = [float(s[i:i + 12]) for i in range(0, len(s), 12) if s[i:i + 12].strip()]
            elif line.startswith(" -3"):
                cur = None
    return blocks


def solve_case(workdir, nodes, tri6, mat, case):
    os.makedirs(workdir, exist_ok=True)
    job = os.path.join(workdir, case[0])
    rim, bore, nfaces, p_rim = write_inp(job + ".inp", nodes, tri6, mat, case)
    r = subprocess.run(["ccx", "-i", job], capture_output=True, text=True, cwd=workdir)
    if r.returncode != 0 or not os.path.exists(job + ".frd"):
        raise RuntimeError("ccx failed for %s:\n%s" % (case[0], r.stdout[-2000:]))
    fr = read_frd(job + ".frd")
    U, S = fr["DISP"], fr["STRESS"]
    T_bore, T_rim = case[2], case[3]
    ids = np.array(sorted(nodes)); xy = np.array([nodes[i] for i in ids])
    s = np.array([S[i] for i in ids])  # SXX(r) SYY(z) SZZ(hoop) SXY SYZ SZX
    vm = np.sqrt(0.5 * ((s[:, 0] - s[:, 1]) ** 2 + (s[:, 1] - s[:, 2]) ** 2 + (s[:, 2] - s[:, 0]) ** 2)
                 + 3 * (s[:, 3] ** 2 + s[:, 4] ** 2 + s[:, 5] ** 2))
    Tn = disc_T(xy[:, 0], T_bore, T_rim)
    Sy = np.array([prop(mat, "Sy", t) for t in Tn])
    # Average hoop stress over the meridional section (area-weighted): equals the
    # hoop force per radian / section area, the quantity used for burst margin.
    idx = {n: i for i, n in enumerate(ids)}
    num = den = Tsum = 0.0
    for e in tri6:
        p = xy[[idx[n] for n in e[:3]]]
        A = 0.5 * abs((p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[2][0] - p[0][0]) * (p[1][1] - p[0][1]))
        rc = p[:, 0].mean(); wgt = A
        num += s[[idx[n] for n in e], 2].mean() * wgt
        Tsum += disc_T(rc, T_bore, T_rim) * wgt
        den += wgt
    hoop_avg, T_avg = num / den, Tsum / den
    w = case[1] * 2 * math.pi / 60
    i_max = int(np.argmax(vm)); i_ratio = int(np.argmax(vm / Sy))
    bore_hoop = max(S[n][2] for n in bore)
    return {
        "u_rim": float(np.mean([U[n][0] for n in rim])),
        "vm_max": float(vm[i_max]), "vm_max_at": tuple(np.round(xy[i_max], 2)),
        "vm_over_sy_max": float((vm / Sy)[i_ratio]), "vm_over_sy_at": tuple(np.round(xy[i_ratio], 2)),
        "bore_hoop": float(bore_hoop), "hoop_avg": float(hoop_avg), "T_avg": float(T_avg),
        "burst_ratio": math.sqrt(0.8 * prop(mat, "Su", T_avg) / hoop_avg),
        "rim_traction": p_rim, "n_rim_faces": nfaces,
        "_xy": xy, "_vm": vm, "_sy": Sy, "_tri": tri6, "_idx": idx,
    }
