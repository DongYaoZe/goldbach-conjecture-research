from __future__ import annotations

import cmath
import math
from fractions import Fraction


def mobius_squarefree(n: int) -> int:
    m = n
    s = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            s += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        s += 1
    return -1 if s % 2 else 1


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return 1 if x == 1 else -1


def tau_induced(d: int, r: int) -> tuple[complex, complex]:
    """Primitive quadratic psi mod prime d, induced to q=d*r."""
    q = d * r
    lhs = 0j
    for a in range(q):
        if math.gcd(a, q) != 1:
            chi = 0
        else:
            chi = legendre(a, d)
        lhs += chi * cmath.exp(2j * math.pi * a / q)

    tau_d = sum(
        legendre(a, d) * cmath.exp(2j * math.pi * a / d)
        for a in range(d)
    )
    rhs = mobius_squarefree(r) * legendre(r, d) * tau_d
    return lhs, rhs


def check_gauss() -> None:
    cases = [(3, 5), (3, 35), (5, 3), (5, 21), (7, 5), (7, 55), (11, 3), (11, 35)]
    worst = 0.0
    for d, r in cases:
        assert math.gcd(d, r) == 1
        assert mobius_squarefree(r) != 0
        lhs, rhs = tau_induced(d, r)
        err = abs(lhs - rhs)
        worst = max(worst, err)
        assert err < 1e-9, (d, r, lhs, rhs, err)
    print(f"induced Gauss checks: {len(cases)}, max error={worst:.3e}")


def check_exponent_ledger() -> None:
    # beta in (4/7, 7/12), H=N^(beta-1/2), Q=N^(1/2).
    # Exceptional projected component ratio to Q^2 H: H/(Q sqrt(d0)) <= H/Q.
    # Entire d<K imprimitive spectrum: H K^(3/2)/Q <= H^(5/2)/Q.
    beta_top = Fraction(7, 12)
    exc_top = beta_top - 1  # H/Q exponent
    all_low_top = Fraction(5, 2) * (beta_top - Fraction(1, 2)) - Fraction(1, 2)
    assert exc_top == Fraction(-5, 12)
    assert all_low_top == Fraction(-7, 24)
    print(f"exceptional worst exponent <= {exc_top}")
    print(f"all d<K worst exponent <= {all_low_top}")

    # Linear induced-conductor block frontier D_lin=(Q/H)^(2/3).
    # Its N-exponent is (2/3)(1-beta), always much larger than kappa<=1/12.
    dlin_min = Fraction(2, 3) * (1 - beta_top)
    assert dlin_min == Fraction(5, 18)
    assert dlin_min > Fraction(1, 12)
    print(f"D_lin exponent >= {dlin_min} > 1/12 >= kappa")

    # Dense rational grid inside strict M1 interval verifies negativity.
    lo, hi = Fraction(4, 7), Fraction(7, 12)
    for j in range(1, 1000):
        beta = lo + (hi - lo) * Fraction(j, 1000)
        exc = beta - 1
        low = Fraction(5, 2) * (beta - Fraction(1, 2)) - Fraction(1, 2)
        assert exc < Fraction(-5, 12)
        assert low < Fraction(-7, 24)
        dlin = Fraction(2, 3) * (1 - beta)
        assert dlin > Fraction(5, 18)


def check_zero_free_ranges() -> None:
    # Numerical sanity only for the asymptotic shape
    # R(L,D)=min(L/log(2D), L^(3/5)/(log L)^(1/5)).
    # If log K=o(sqrt L), then for D<=K, log(KD)=o(R).
    for L in [10**6, 10**8, 10**10]:
        logK = L ** 0.45
        logD = logK
        R0 = L ** 0.6 / (math.log(L) ** 0.2)
        R = min(L / logD, R0)
        ratio = (2 * logK) / R
        assert ratio < 1.0
        print(f"L={L:g}: 2logK/R={ratio:.4g} (b=.45 sanity)")

        # A larger subpower K can still allow a much smaller D block.
        logK2 = L ** 0.55 / (math.log(L) ** 0.3)
        logD2 = L ** 0.35
        R2 = min(L / logD2, R0)
        ratio2 = (logK2 + logD2) / R2
        assert ratio2 < 1.0
        print(f"L={L:g}: (logK+logD)/R={ratio2:.4g} (anisotropic sanity)")


if __name__ == "__main__":
    check_gauss()
    check_exponent_ledger()
    check_zero_free_ranges()
    print("ALL G531 CHECKS PASSED")
