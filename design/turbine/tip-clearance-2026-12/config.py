"""Inputs for the turbine rotor tip-clearance study.

Every value marked ASSUMED is a placeholder until measured or drawn. Edit here
and re-run `./run.sh`. Lengths in mm, temperatures in degC, speeds in rpm.
"""

# --- Materials ---------------------------------------------------------------
ROTOR_MATERIAL = "316"      # "316" or "IN718" (see materials.py)
CASING_MATERIAL = "316"

# --- Rotor geometry (CFturbo turbine2.3, final report 06) --------------------
R_TIP = 78.41 / 2           # blade tip radius, cold (CFturbo dTip)
R_SHROUD_NOW = 79.2 / 2     # current shroud radius (CFturbo dS), cold clearance 0.396
R_HUB = 62.5 / 2            # blade root / rim outer radius
N_BLADES = 24
BLADE_AXIAL = 7.94          # blade axial length LE->TE
# Blade section area. Mean thickness ~1.02 mm (CFturbo thickness curve, max 1.43 mm
# at 29 %) x camber length ~10.85 mm (constant hub->shroud). Untapered blade.
BLADE_AREA = 11.0           # mm^2

# --- Disc profile (ASSUMED: profiled disc, not yet modelled in CAD) ----------
R_BORE = 4.0                # 8 mm shaft
R_BOSS = 9.0
BOSS_WIDTH = 10.0
WEB_T_INNER = 6.0           # web thickness at R_BOSS
WEB_T_OUTER = 3.0           # web thickness at rim
RIM_DEPTH = 4.0             # rim radial depth below R_HUB
RIM_WIDTH = 8.27            # = rotor axial extension
FILLET_CONCAVE = 1.5        # web-boss and web-rim fillets
FILLET_CONVEX = 0.5

# --- Shroud ring (ASSUMED) ---------------------------------------------------
CASING_WALL = 3.0           # radial wall thickness of the shroud ring
GAS_P_GAUGE_BAR = 0.8       # static gauge pressure at the rotor (p1 1.81 bar abs)

# --- Mechanical allowances (ASSUMED) -----------------------------------------
# Bearing radial play + shaft runout at the turbine + rotor deflection/orbit.
ALLOW_MECH = 0.05
# Minimum hot clearance to keep in normal operating cases.
MIN_RUNNING = 0.05

# --- Operating cases (temperatures ASSUMED) ----------------------------------
# Blade metal ~ rotor-relative total temperature: T1 + w1^2/2cp = 572 + 18 = 590 degC.
# Disc temperature varies from bore to rim as T_bore + (T_rim-T_bore)*x^DISC_T_EXP.
DISC_T_EXP = 2.0
DESIGN_RPM = 120000
CASES = [
    # name,          rpm,             T_bore, T_rim, T_blade, T_casing, min_margin
    ("steady",       DESIGN_RPM,        400,   560,   590,     550,     MIN_RUNNING),
    ("acceleration", DESIGN_RPM,        100,   300,   560,     350,     MIN_RUNNING),
    ("hot_restart",  DESIGN_RPM,        450,   500,   590,     250,     MIN_RUNNING),
    ("overspeed120", 1.2 * DESIGN_RPM,  400,   560,   590,     550,     0.0),
]

# --- Mesh ---------------------------------------------------------------------
MESH_SIZE = 0.3             # element size, mm (CAX6)
MESH_SIZE_FILLET = 0.1
