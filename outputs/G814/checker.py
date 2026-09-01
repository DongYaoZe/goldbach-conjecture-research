from __future__ import annotations

import cmath
import math


def finite_circle_model(m: int = 101, C: float = 10_000.0) -> dict:
    # Two G724-shaped states.  x0 is exactly on Ap1-Bp2-cn=0; x1 is off shell by +1.
    # x0: 1*5 - 1*3 - 1*2 = 0
    # x1: 1*5 - 1*3 - 1*1 = 1
    deltas = [0, 1]
    W0 = [1.0, 0.0]
    WC = [1.0, C]

    zeta = cmath.exp(2j * math.pi / m)

    def fourier(weights):
        return [sum(w * (zeta ** (j * d)) for w, d in zip(weights, deltas)) for j in range(m)]

    F0 = fourier(W0)
    FC = fourier(WC)
    count0 = sum(F0) / m
    countC = sum(FC) / m

    # Take the single zero frequency as an exact finite-model "major arc".
    major0 = F0[0] / m
    majorC = FC[0] / m
    minor0 = count0 - major0
    minorC = countC - majorC

    l2_0 = math.sqrt(sum(abs(v) ** 2 for v in F0) / m)
    l2_C = math.sqrt(sum(abs(v) ** 2 for v in FC) / m)

    assert abs(count0 - 1) < 1e-9
    assert abs(countC - 1) < 1e-9
    assert abs((majorC - major0) - C / m) < 1e-9
    assert abs((minorC - minor0) + C / m) < 1e-9
    assert abs(l2_0 - 1.0) < 1e-9
    assert abs(l2_C - math.sqrt(1.0 + C * C)) < 1e-7

    return {
        "m": m,
        "C": C,
        "exact_count_both": countC.real,
        "major_shift": (majorC - major0).real,
        "minor_shift": (minorC - minor0).real,
        "fourier_l2_before": l2_0,
        "fourier_l2_after": l2_C,
    }


def continuous_main_model(C: float = 60.0) -> dict:
    # Integer-shell data at the two lattice points t=0,1 is unchanged by E(t)=C*t*(1-t),
    # but the continuous singular-integral model along the real shell changes by C/6.
    E0 = C * 0.0 * (1.0 - 0.0)
    E1 = C * 1.0 * (1.0 - 1.0)
    integral = C / 6.0
    assert E0 == 0.0 and E1 == 0.0
    assert integral != 0.0
    return {"C": C, "integer_shell_endpoint_shift": [E0, E1], "real_shell_integral_shift": integral}


def strong_shell_compatibility_model() -> dict:
    # D(x,y)=(x-y)(1+x+y) vanishes on the entire real shell x=y, not merely lattice points.
    vals = []
    for k in range(11):
        t = k / 10
        d = (t - t) * (1 + t + t)
        vals.append(d)
    assert max(abs(v) for v in vals) == 0.0
    return {"max_real_shell_difference": 0.0, "criterion": "difference vanishes on whole real shell"}


if __name__ == "__main__":
    a = finite_circle_model()
    b = continuous_main_model()
    c = strong_shell_compatibility_model()
    print("finite_circle_model=PASS")
    for k, v in a.items():
        print(f"  {k}={v}")
    print("continuous_main_model=PASS")
    for k, v in b.items():
        print(f"  {k}={v}")
    print("strong_shell_compatibility_model=PASS")
    for k, v in c.items():
        print(f"  {k}={v}")
    print("checks=PASS")
