"""Blade radial stretch, shroud ring growth and tip-clearance closure."""
import math

import config as C
from materials import MATERIALS, prop, thermal_strain


def blade_root_stress(mat, rpm):
    """Centrifugal root stress of an untapered blade, MPa."""
    w = rpm * 2 * math.pi / 60
    rho = MATERIALS[mat]["rho"] * 1e-12
    return rho * w ** 2 * (C.R_TIP ** 2 - C.R_HUB ** 2) / 2


def blade_stretch(mat, rpm, T_blade):
    """Radial growth of the tip relative to the blade root (elastic + thermal), mm."""
    w = rpm * 2 * math.pi / 60
    rho = MATERIALS[mat]["rho"] * 1e-12
    E = prop(mat, "E", T_blade) * 1e3
    Rt, Rh = C.R_TIP, C.R_HUB
    mech = rho * w ** 2 / (2 * E) * (Rt ** 2 * (Rt - Rh) - (Rt ** 3 - Rh ** 3) / 3)
    therm = thermal_strain(mat, T_blade) * (Rt - Rh)
    return mech, therm


def casing_growth(T_casing):
    """Radial growth of the shroud ring bore (thermal + gas pressure), mm."""
    mat = C.CASING_MATERIAL
    R = C.R_SHROUD_NOW
    therm = thermal_strain(mat, T_casing) * R
    p = C.GAS_P_GAUGE_BAR * 0.1
    press = p * R ** 2 / (prop(mat, "E", T_casing) * 1e3 * C.CASING_WALL)
    return therm + press


def closure(mat, case, u_rim):
    """Reduction of tip clearance from cold, for one case (mm, positive = closes)."""
    name, rpm, T_bore, T_rim, T_blade, T_casing, margin = case
    b_mech, b_therm = blade_stretch(mat, rpm, T_blade)
    u_tip = u_rim + b_mech + b_therm
    u_cas = casing_growth(T_casing)
    return {
        "case": name, "rpm": rpm, "u_rim": u_rim, "blade_mech": b_mech,
        "blade_therm": b_therm, "u_tip": u_tip, "u_casing": u_cas,
        "closure": u_tip - u_cas, "min_margin": margin,
        "needed": u_tip - u_cas + C.ALLOW_MECH + margin,
        "root_stress": blade_root_stress(mat, rpm),
        "blade_Sy": prop(mat, "Sy", T_blade), "blade_Su": prop(mat, "Su", T_blade),
    }
