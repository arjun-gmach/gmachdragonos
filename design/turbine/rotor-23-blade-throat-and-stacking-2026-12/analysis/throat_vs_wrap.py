"""2D midspan cascade model: rotor throat gap against wrap angle and beta_B2.

Turbine rotor 2.4 midspan section (23 blades, axial chord 7.94 mm, beta_B1 108.8 deg,
beta_B2 30 deg, 2.4 thickness distribution). Angles are measured from the
circumferential direction, as in CFturbo.

The mean line is built from cot(beta) = c1 + (c2 - c1) * u**p, so p sets how early
the turning happens (p < 1 front-loaded, more wrap; p > 1 aft-loaded, less wrap).
Thickness is applied perpendicular to the mean line. The throat is the smallest
distance from the trailing edge (minus its radius) to the neighbouring blade.

Usage: python3 throat_vs_wrap.py
"""
import numpy as np
from scipy.interpolate import PchipInterpolator

R_MEAN = 35.425       # mm
B_X = 7.936           # mm, LE 0.165 -> TE 8.101
N_BLADES = 23
SPAN = 7.97           # mm, hub-to-shroud at the throat
TE_RADIUS = 0.3       # mm (0.6 mm trailing edge)
BETA1 = 108.8         # deg
BETA2 = 30.0          # deg

PITCH = 2 * np.pi * R_MEAN / N_BLADES
THICKNESS = PchipInterpolator([0, 0.292, 0.667, 1], [0.6, 1.356, 0.93, 0.6])


def blade(p, beta2=BETA2, n=2001):
    u = np.linspace(0, 1, n)
    x = u * B_X
    c1, c2 = 1 / np.tan(np.radians(BETA1)), 1 / np.tan(np.radians(beta2))
    cot = c1 + (c2 - c1) * u**p
    y = np.concatenate([[0], np.cumsum((cot[1:] + cot[:-1]) / 2 * np.diff(x))])
    dx, dy = np.gradient(x), np.gradient(y)
    length = np.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    half = THICKNESS(u) / 2
    side_a = np.c_[x + nx * half, y + ny * half]
    side_b = np.c_[x - nx * half, y - ny * half]
    return x, y, side_a, side_b


def throat(p, beta2=BETA2):
    x, y, side_a, side_b = blade(p, beta2)
    te = np.array([x[-1], y[-1]])
    gap = min(
        np.hypot(s[:, 0] - te[0], s[:, 1] + off - te[1]).min() - TE_RADIUS
        for off in (PITCH, -PITCH)
        for s in (side_a, side_b)
    )
    wrap = np.degrees(y[-1] / R_MEAN)
    return wrap, gap


if __name__ == "__main__":
    print("shape p  wrap [deg]  throat gap [mm]  total throat [mm2]")
    for p in (0.5, 0.7, 1.0, 1.4, 2.0, 3.0):
        wrap, gap = throat(p)
        print(f"{p:<8}{wrap:9.1f}{gap:15.2f}{gap * SPAN * N_BLADES:18.0f}")
    print("\nbeta_B2 sweep at p = 1:")
    for d in (0, 2, 3, 4, 5):
        wrap, gap = throat(1.0, BETA2 + d)
        print(f"beta_B2 {BETA2 + d:.0f} deg: wrap {wrap:.1f} deg, gap {gap:.2f} mm, "
              f"total {gap * SPAN * N_BLADES:.0f} mm2")
