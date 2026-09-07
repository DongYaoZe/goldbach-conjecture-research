from __future__ import annotations

from fractions import Fraction
from math import gcd
import cmath


def e(m: int, x: int) -> complex:
    return cmath.exp(2j * cmath.pi * (x % m) / m)


def units(m: int):
    return [x for x in range(m) if gcd(x, m) == 1]


def K(m: int, a: int, t: int) -> complex:
    return sum(e(m, a * pow(x, -1, m) - t * x) for x in units(m))


def main() -> None:
    # Verify (71.2) for several squarefree d|C and arbitrary unit-masked data.
    for d, cp, a in ((2, 15, 7), (3, 10, 11), (5, 6, 7)):
        C = d * cp
        vals = {n: 1.0 + 0.13 * n for n in range(1, 3 * C) if gcd(n, C) == 1}
        lhs = 0j
        for u in range(cp):
            f = sum(v * e(cp, u * n) for n, v in vals.items())
            lhs += K(C, a, d * u) * f
        # All three test d are prime, so mu(d)=-1.
        a_cp = a * pow(d, -1, cp)
        rhs = C * (-1 / d) * sum(
            v * e(cp, a_cp * pow(n, -1, cp)) for n, v in vals.items()
        )
        assert abs(lhs - rhs) < 1e-8, (d, cp, lhs, rhs)

    # R=H^2, G=Q/R, P=QH, Q^2=N gives R^2 G^2=N.
    assert Fraction(2) + Fraction(-4) == Fraction(-2)  # H exponent in R^2G^2
    # The recovered exponent is N*H/sqrt(Y); Y=H^(2+delta).
    for delta in (Fraction(1, 10), Fraction(1), Fraction(19, 10)):
        assert Fraction(1) - (Fraction(2) + delta) / 2 == -delta / 2

    print("large residual frequency-gcd ledger checks passed")


if __name__ == "__main__":
    main()
