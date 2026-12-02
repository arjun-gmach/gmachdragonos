"""Decode CFturbo Blade-angle mode mean-line control points and recompute wrap.

In Blade-angle mode CFturbo stores each mean line's beta distribution as a Bezier
curve: end points beta_B1 and beta_B2, control points [u; beta in radians] at
u = 0.25 / 0.5 / 0.75 of the meridional length. Integrating cot(beta) along the
axial chord gives the wrap angle, which this script checks against the report.

Usage: python3 beta_control_points.py
"""
from math import comb

import numpy as np

B_X = 8.101 - 0.165   # mm, axial chord LE -> TE
T = np.linspace(0, 1, 4001)

# (version, span, control points [rad], beta_B1, beta_B2, radius mm, reported wrap deg)
MEAN_LINES = [
    ("2.4", "hub", [1.203, 0.583, 0.352], 132.2, 33.2, 31.25, 12.6),
    ("2.4", "mid", [0.946, 0.636, 0.488], 108.8, 30.0, 35.425, 12.6),
    ("2.4", "shroud", [0.689, 0.690, 0.624], 79.4, 26.9, 39.204, 13.1),
    ("2.4b", "hub", [1.211, 1.152, 0.652], 132.2, 33.2, 31.25, 7.5),
    ("2.4b", "mid", [1.217, 1.139, 0.620], 108.8, 30.0, 35.425, 8.4),
    ("2.4b", "shroud", [1.223, 1.126, 0.588], 79.4, 26.9, 39.204, 9.4),
]


def bezier(points):
    n = len(points) - 1
    return sum(comb(n, i) * T**i * (1 - T) ** (n - i) * points[i] for i in range(n + 1))


def beta_curve(cps, beta1, beta2):
    return np.degrees(bezier([np.radians(beta1), *cps, np.radians(beta2)]))


def wrap_deg(beta, radius):
    return np.degrees(np.trapezoid(1 / np.tan(np.radians(beta)), T * B_X) / radius)


if __name__ == "__main__":
    for version, span, cps, b1, b2, r, reported in MEAN_LINES:
        beta = beta_curve(cps, b1, b2)
        at = [beta[int(f * 4000)] for f in (0.1, 0.25, 0.5, 0.75, 0.9)]
        print(
            f"{version:5}{span:7} wrap {wrap_deg(beta, r):5.1f} (report {reported:4.1f})  "
            f"beta @10/25/50/75/90 %: {' '.join(f'{b:4.0f}' for b in at)}  "
            f"min {beta.min():.1f} at {T[beta.argmin()]:.2f} (beta_B2 {b2})"
        )
