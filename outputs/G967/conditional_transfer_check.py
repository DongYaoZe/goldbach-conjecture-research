from __future__ import annotations

import math
from fractions import Fraction

# G967 finite diagnostic / algebra checker only.
# It does NOT prove the missing analytic growing-residue theorem and does NOT prove Goldbach.

TARGET = 1.9728
N_INNER = 800
N_OUTER = 800


def simpson(f, a: float, b: float, n: int) -> float:
    if b <= a:
        return 0.0
    if n % 2:
        n += 1
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4.0 if i % 2 else 2.0) * f(a + i * h)
    return total * h / 3.0


def hfun(u: float) -> float:
    if u <= 2.0:
        return 0.0
    if u <= 4.0 + 1e-12:
        return math.log(u - 1.0) / u
    raise ValueError(f"h argument beyond audited [0,4] range: {u}")


def theta_pascadi(s: float) -> float:
    return min((1.0 + s) / 2.0, (2.0 - 3.0 * s) / 2.0)


def sigma(L: float) -> float:
    return max(1.0 / 9.0, 2.0 * L - 1.0)


def delta_p(L: float) -> float:
    lo = sigma(L)
    hi = 1.0 / 5.0
    if lo >= hi:
        return 0.0

    def integrand(s: float) -> float:
        return 4.0 * (
            hfun(theta_pascadi(s) / s - 1.0) - hfun(L / s - 1.0)
        ) / (s * s)

    return simpson(integrand, lo, hi, N_INNER)


def Kp(a: float) -> tuple[float, float]:
    upper_L = 1.0 / a
    K0 = 4.0 * (2.0 - a - math.log(a - 1.0))
    correction = simpson(
        lambda L: delta_p(L) / (L * (1.0 - L)),
        0.5,
        upper_L,
        N_OUTER,
    )
    return K0 - correction, correction


def exact_checks() -> None:
    one_fifth = Fraction(1, 5)
    one_ninth = Fraction(1, 9)

    # On s < 1/5, theta_P is certainly the first branch (indeed until s=1/4),
    # and theta_P(s) > 3s exactly reduces to s < 1/5.
    assert (Fraction(1, 1) + one_fifth) / 2 < (Fraction(2, 1) - 3 * one_fifth) / 2
    assert (Fraction(1, 1) + one_fifth) / 2 == 3 * one_fifth

    # h-domain endpoint for theta_P(s)/s - 1 on the first branch:
    # at s=1/9 it equals 4 and decreases thereafter.
    assert (Fraction(1, 1) - one_ninth) / (2 * one_ninth) == 4

    # Geometry: sigma(L)<1/5 follows from L<3/5.  The target a=1.751 has 1/a<3/5.
    a = Fraction(1751, 1000)
    assert Fraction(1, 1) / a < Fraction(3, 5)

    # Overlong-sequence consequence for any 5/8-scale S and H>=1:
    # N_spec/q_spec ~ |a|H/S, so with |a|~x and S<=x^(5/8), exponent >=3/8.
    assert Fraction(1, 1) - Fraction(5, 8) == Fraction(3, 8)

    # 2511.08445 composite-level large sieve: if N>=q, selecting the first
    # entry of each min gives q^(-1/3) and q^(-1/4) or smaller.
    assert Fraction(2, 1) - Fraction(7, 3) == Fraction(-1, 3)
    assert Fraction(7, 4) - Fraction(2, 1) == Fraction(-1, 4)

    # 2607.24311 arbitrary-level improvement: if N>=q, the first min entry
    # is <= q^(-5/11), while q^2/N^3 <= q^(-1).
    assert Fraction(18, 11) - Fraction(23, 11) == Fraction(-5, 11)
    assert Fraction(2, 1) - Fraction(3, 1) == Fraction(-1, 1)


def grid_h_domain() -> tuple[float, float]:
    max_u_theta = 0.0
    max_u_L = 0.0
    for j in range(1001):
        L = 0.5 + (0.6 - 0.5) * j / 1000.0
        lo = sigma(L)
        if lo >= 0.2:
            continue
        for k in range(1001):
            s = lo + (0.2 - lo) * k / 1000.0
            if s <= 0:
                continue
            max_u_theta = max(max_u_theta, theta_pascadi(s) / s - 1.0)
            max_u_L = max(max_u_L, L / s - 1.0)
    assert max_u_theta <= 4.0 + 1e-10
    assert max_u_L <= 4.0 + 1e-10
    return max_u_theta, max_u_L


def numerical_checks() -> None:
    vals = {}
    for a in [1.75095, 1.75096, 1.75097, 1.75100]:
        kval, corr = Kp(a)
        vals[a] = (kval, corr)
        print(
            f"a={a:.8f} K_P={kval:.12f} E_P={corr:.12f} "
            f"K_P-1.9728={kval-TARGET:+.12f}"
        )

    # Reproduce the G907 diagnostic to stable displayed precision.
    assert abs(vals[1.75100][0] - 1.972440055135) < 5e-10
    assert vals[1.75096][0] > TARGET
    assert vals[1.75097][0] < TARGET


def main() -> None:
    exact_checks()
    max_u_theta, max_u_L = grid_h_domain()
    print(f"max theta_P(s)/s-1 on audited grid = {max_u_theta:.12f}")
    print(f"max L/s-1 on audited grid = {max_u_L:.12f}")
    numerical_checks()
    print("PASS: G967 algebra/geometry/finite conditional diagnostic checks")


if __name__ == "__main__":
    main()
