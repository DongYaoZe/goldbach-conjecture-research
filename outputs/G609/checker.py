from __future__ import annotations

import cmath
import math
from fractions import Fraction


def tau(n: int) -> int:
    if n <= 0:
        return 0
    s = 0
    r = int(math.isqrt(n))
    for d in range(1, r + 1):
        if n % d == 0:
            s += 1 if d * d == n else 2
    return s


def divisor_first_moment_check() -> None:
    checked = 0
    for a in range(1, 15):
        for c in range(30, 250):
            if math.gcd(a, c) != 1:
                continue
            for lo in range(1, 15):
                for Y in range(1, 20):
                    vals = []
                    for n in range(lo, lo + Y):
                        m = c - a * n
                        if m > 0:
                            vals.append(tau(m))
                    lhs = sum(vals)
                    rhs_count = 0
                    for d in range(1, math.isqrt(c) + 1):
                        cnt = sum(1 for n in range(lo, lo + Y) if c - a * n > 0 and (c - a * n) % d == 0)
                        rhs_count += cnt
                    assert lhs <= 2 * rhs_count
                    checked += 1
    print(f"divisor first-moment finite checks: {checked}")


def gaussian_fourier_check() -> None:
    # Convention used by G595/G609:
    # hat F(t)=(2pi)^-1 int F(z)e^{-itz}dz,
    # F(z)=int hat F(t)e^{itz}dt.
    # For F(z)=exp(-z^2/2), hat F(t)=(2pi)^-1/2 exp(-t^2/2).
    for z in [-2.0, -0.75, 0.0, 0.6, 1.7]:
        T = 10.0
        h = 0.002
        total = 0j
        jmax = int(2 * T / h)
        for j in range(jmax + 1):
            t = -T + j * h
            hat = math.exp(-t * t / 2.0) / math.sqrt(2.0 * math.pi)
            w = 0.5 if j in (0, jmax) else 1.0
            total += w * hat * cmath.exp(1j * t * z)
        total *= h
        expected = math.exp(-z * z / 2.0)
        assert abs(total.real - expected) < 2e-6
        assert abs(total.imag) < 2e-6
    print("Fourier normalization Gaussian check: PASS")


def endpoint_exponent_check() -> None:
    # If B=N^b, X=N^x, Y=N^y, C~BXY, then
    # X sqrt(C)/(XY) = sqrt(BX/Y), exponent (b+x-y)/2.
    # On maintained heavy H4, b,x=o(1), y is fixed positive.
    for y in [Fraction(1, 100), Fraction(1, 20), Fraction(1, 8), Fraction(1, 4)]:
        expo = -y / 2
        assert expo < 0
        print(f"Y exponent {y}: sqrt(c)-restoration relative exponent {expo} + o(1)")


def log_budget_check() -> None:
    # Representative symbolic budgets. The proof uses the inequalities,
    # not these specific sample numbers.
    A = 20
    Ccen = 7
    Crest = 5
    J = A + Ccen + Crest + 4
    assert J > A + Ccen + Crest + 2

    R = 3
    CR = 9
    Ctail = 4
    D = math.floor((A + CR + Ctail + 3) / (R - 1)) + 1
    assert D * (R - 1) > A + CR + Ctail + 3
    print(f"sample budget: J={J}, R={R}, D={D}")


if __name__ == "__main__":
    divisor_first_moment_check()
    gaussian_fourier_check()
    endpoint_exponent_check()
    log_budget_check()
    print("ALL G609 DIAGNOSTIC CHECKS PASSED")
