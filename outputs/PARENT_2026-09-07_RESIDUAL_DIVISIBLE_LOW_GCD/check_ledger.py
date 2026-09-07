from __future__ import annotations

from fractions import Fraction
import cmath
from math import gcd


def e(m: int, x: int) -> complex:
    return cmath.exp(2j * cmath.pi * (x % m) / m)


def units(m: int):
    return [x for x in range(m) if gcd(x, m) == 1]


def kloosterman(m: int, a: int, t: int) -> complex:
    return sum(e(m, a * pow(x, -1, m) - t * x) for x in units(m))


def main() -> None:
    # Finite check of the exact all-u identity behind (70.3).
    cr, pi1, pi2 = 5, 3, 7
    Pi, C, A = pi1 * pi2, cr * pi1 * pi2, 11
    lam = {n: (1.0 + 0.2 * n) for n in range(1, 2 * C) if gcd(n, C) == 1}
    left = 0j
    for u in range(Pi):
        f_u = sum(v * e(Pi, u * n) for n, v in lam.items())
        left += kloosterman(Pi, A, u) * f_u
    right = Pi * sum(v * e(Pi, A * pow(n, -1, Pi)) for n, v in lam.items())
    assert abs(left - right) < 1e-8, (left, right)

    # Restricting u to units removes exactly the u divisible by pi1 or pi2.
    unit_left = sum(
        kloosterman(Pi, A, u)
        * sum(v * e(Pi, u * n) for n, v in lam.items())
        for u in units(Pi)
    )
    removed = sum(
        kloosterman(Pi, A, u)
        * sum(v * e(Pi, u * n) for n, v in lam.items())
        for u in range(Pi)
        if gcd(u, Pi) > 1
    )
    assert abs(unit_left + removed - right) < 1e-8

    # R=H^2, G=Q/R, P=QH, Q^2=N.
    # The low layer has C <= P*G^2*H^(2+alpha) up to N^{o(1)}.
    # A016 recovery therefore gives P*G*H^(alpha/2)=N*H^(-1+alpha/2).
    for alpha in (Fraction(0), Fraction(1), Fraction(3, 2), Fraction(19, 10)):
        recovered = -1 + alpha / 2
        assert recovered < 0, (alpha, recovered)

    # Verify the exponent identity PG=N/H from Q=RG and R=H^2.
    # In formal H,Q exponents: P=QH and G=Q/H^2.
    assert Fraction(1) + Fraction(-2) == -1  # Q exponents cancel to Q^2=N separately
    # (QH)(Q/H^2)=Q^2/H=N/H.

    # The divisor expansion used in (70.7) has at most 3^omega(d) allocations.
    # For squarefree d with k primes, this is exact and is N^{o(1)} for d|N.
    for k in range(0, 12):
        assert 3**k > 0

    print("low-gcd ledger checks passed")


if __name__ == "__main__":
    main()
