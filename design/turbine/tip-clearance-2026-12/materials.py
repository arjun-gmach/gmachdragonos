"""Temperature-dependent material data (typical values, not design minima).

316: UTS / 0.2 % yield / 1000 h rupture from the AK Steel 316/316L data bulletin
(typical properties). Mean CTE (20 degC -> T) from the same bulletin. Modulus per
typical austenitic stainless values.
IN718: typical solution-treated + aged values, for comparison runs.
"""
import numpy as np

MATERIALS = {
    "316": {
        "rho": 8000.0,                                   # kg/m^3
        "nu": 0.29,
        "E":     ([20, 100, 200, 300, 400, 500, 600, 700],
                  [193, 189, 183, 176, 169, 162, 155, 147]),          # GPa
        "alpha": ([20, 100, 315, 538, 649, 700],
                  [15.9, 16.0, 16.2, 17.5, 18.5, 18.7]),              # 1e-6/K mean from 20 degC
        "Sy":    ([20, 204, 316, 427, 538, 649, 760],
                  [290, 241, 214, 190, 165, 145, 124]),               # MPa
        "Su":    ([20, 204, 316, 427, 538, 649, 760],
                  [579, 558, 538, 524, 483, 393, 241]),               # MPa
        "rupture_1000h": ([593, 649, 704, 760], [248, 165, 106, 69]), # MPa
    },
    "IN718": {
        "rho": 8190.0,
        "nu": 0.29,
        "E":     ([20, 100, 200, 300, 400, 500, 600, 700],
                  [200, 196, 191, 186, 180, 175, 170, 164]),
        "alpha": ([20, 100, 200, 300, 400, 500, 600, 700],
                  [12.8, 13.0, 13.5, 13.9, 14.0, 14.4, 14.8, 15.4]),
        "Sy":    ([20, 200, 400, 600, 700], [1035, 980, 950, 920, 850]),
        "Su":    ([20, 200, 400, 600, 700], [1240, 1180, 1140, 1100, 950]),
        "rupture_1000h": ([600, 650, 700], [900, 750, 550]),
    },
}


def prop(mat, name, T):
    """Interpolate property `name` of material `mat` at temperature T (degC)."""
    xs, ys = MATERIALS[mat][name]
    return float(np.interp(T, xs, ys))


def thermal_strain(mat, T):
    """Total thermal strain from 20 degC using the mean coefficient."""
    return prop(mat, "alpha", T) * 1e-6 * (T - 20.0)
