from __future__ import annotations

import cmath
import math
import random
from fractions import Fraction
from math import gcd


def e(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def inv_mod(a: int, n: int) -> int:
    return pow(a, -1, n)


def poisson_coeff(F: float, q: float, h: int) -> complex:
    # Diagnostic Fourier profile only: hat W(xi)=exp(-pi xi^2).
    xi = h * F / q
    return (F / q) * math.exp(-math.pi * xi * xi)


def poisson_coeff_alt(F: float, q: float, h: int) -> complex:
    Hq = q / F
    return (1.0 / Hq) * math.exp(-math.pi * (h / Hq) ** 2)


def flat_A(c: int, primes=(3, 5, 7, 11, 13, 17, 19)) -> Fraction:
    # Finite local analogue of the flat constant projection.
    out = Fraction(2, 1)
    ac = abs(c)
    for p in primes:
        if ac % p == 0:
            out *= Fraction(p, p - 1)
        else:
            out *= Fraction(p * p, p * p - 1)
    return out


def check_poisson_normalization() -> int:
    cases = 0
    for F in (3.0, 5.5, 11.0):
        for q in (13.0, 29.0, 41.0):
            for h in range(-20, 21):
                a = poisson_coeff(F, q, h)
                b = poisson_coeff_alt(F, q, h)
                assert abs(a - b) < 1e-15
                cases += 1
    return cases


def check_phase_identity() -> tuple[int, float]:
    rng = random.Random(917)
    cases = 0
    maxerr = 0.0
    # Use prime n and construct incidences h2*q1-h1*q2=k*n.
    for n in (17, 19, 23, 29, 31):
        for _ in range(500):
            q1 = rng.randrange(2, n)
            q2 = rng.randrange(2, n)
            if gcd(q1 * q2, n) != 1:
                continue
            h1 = rng.randrange(-30, 31)
            h2 = rng.randrange(-30, 31)
            det = h2 * q1 - h1 * q2
            if det == 0 or det % n:
                continue
            k = det // n
            N = 2 * rng.randrange(50, 500)

            modular_exp = Fraction(-N * h1 * inv_mod(q1, n), n) + Fraction(
                N * h2 * inv_mod(q2, n), n
            )
            arch_exp = Fraction(N * h1, q1 * n) - Fraction(N * h2, q2 * n)
            rhs_exp = Fraction(-N * k, q1 * q2)

            # Exact phase equality means the exponent difference is an integer.
            exact_diff = modular_exp + arch_exp - rhs_exp
            assert exact_diff.denominator == 1

            # Numerical check only after reducing exponents modulo 1.
            def unit_frac(x: Fraction) -> Fraction:
                return x - (x.numerator // x.denominator)

            lhs = e(float(unit_frac(modular_exp + arch_exp)))
            rhs = e(float(unit_frac(rhs_exp)))
            err = abs(lhs - rhs)
            maxerr = max(maxerr, err)
            assert err < 2e-14

            # Swapping copies sends k -> -k and conjugates the phase.
            rhs_swap = e(float(unit_frac(-rhs_exp)))
            assert abs(rhs_swap - rhs.conjugate()) < 2e-14
            cases += 1
    assert cases > 50
    return cases, maxerr


def check_constant_evenness() -> int:
    cases = 0
    for c in range(1, 101):
        assert flat_A(c) == flat_A(-c)
        assert flat_A(c) > 0
        cases += 1
    return cases


def check_real_aggregation() -> int:
    rng = random.Random(1917)
    cases = 0
    for _ in range(200):
        xs = {}
        full = 0j
        positive_real = 0.0
        for c in range(1, 6):
            x = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
            xs[c] = x
            xs[-c] = x.conjugate()
            kap = float(flat_A(c) - 1)
            full += kap * xs[c] + kap * xs[-c]
            positive_real += 2.0 * kap * x.real
        assert abs(full.imag) < 1e-12
        assert abs(full.real - positive_real) < 1e-12
        cases += 1
    return cases


def main() -> None:
    p = check_poisson_normalization()
    ph, err = check_phase_identity()
    ce = check_constant_evenness()
    ra = check_real_aggregation()
    print("G917 CHECKER PASS")
    print("poisson normalization cases=", p)
    print("phase/incidence cases=", ph)
    print("constant-evenness cases=", ce)
    print("real-aggregation cases=", ra)
    print("max phase numerical error=", err)


if __name__ == "__main__":
    main()
