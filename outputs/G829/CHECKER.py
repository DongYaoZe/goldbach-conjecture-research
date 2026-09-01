from __future__ import annotations

import cmath
import math
from fractions import Fraction
from itertools import product


def factor_squarefree(n: int):
    ps = []
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            m //= p
            if m % p == 0:
                raise ValueError(f"not squarefree: {n}")
        p += 1 if p == 2 else 2
    if m > 1:
        ps.append(m)
    return ps


def divisors_from_primes(ps):
    ds = [1]
    for p in ps:
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def phi(n: int) -> int:
    if n == 1:
        return 1
    ans = n
    for p in factor_squarefree(n):
        ans = ans // p * (p - 1)
    return ans


def units(n: int):
    return [a for a in range(1, n) if math.gcd(a, n) == 1]


def e(n: int, t: int):
    if n == 1:
        return 1.0 + 0.0j
    return cmath.exp(2j * math.pi * (t % n) / n)


def delta_direct(x: int, N: int, c: int, ell: int, p1: int):
    M = N - c * ell * p1
    out = 1.0
    for q in factor_squarefree(x):
        out *= (1.0 if M % q == 0 else 0.0) - 1.0 / (q - 1)
    return out


def delta_fourier(x: int, N: int, c: int, ell: int, p1: int):
    ps = factor_squarefree(x)
    out = 0.0 + 0.0j
    for d in divisors_from_primes(ps):
        coeff = 1.0 / phi(x // d)
        for a in units(x):
            phase1 = e(x, a * ell)
            if d == 1:
                phase2 = 1.0 + 0.0j
            else:
                inv_xd = pow(x // d, -1, d)
                inv_c = pow(c, -1, d)
                inv_p = pow(p1, -1, d)
                A = (-inv_xd * N * inv_c) % d
                phase2 = e(d, A * a * inv_p)
            out += coeff * phase1 * phase2
    return out / x


def check_exact_identity():
    cases = 0
    maxerr = 0.0
    for x in [3, 5, 7, 15, 21, 35, 55, 105]:
        us = units(x)
        # Deterministic sparse choices, all on the legal unit face.
        choices = us[: min(4, len(us))]
        for N, c, ell, p1 in product(choices, repeat=4):
            lhs = delta_direct(x, N, c, ell, p1)
            rhs = delta_fourier(x, N, c, ell, p1)
            err = abs(lhs - rhs)
            maxerr = max(maxerr, err)
            cases += 1
            if err > 2e-10:
                raise AssertionError((x, N, c, ell, p1, lhs, rhs, err))
    print(f"PASS exact active-projector/full-prime-Fourier identity cases={cases} maxerr={maxerr:.3e}")


def check_shell_mass():
    for x in [3, 5, 7, 15, 21, 35, 55, 105, 1155]:
        ds = divisors_from_primes(factor_squarefree(x))
        lhs = sum(Fraction(1, phi(x // d)) for d in ds)
        rhs = Fraction(x, phi(x))
        if lhs != rhs:
            raise AssertionError((x, lhs, rhs))
    print("PASS exact divisor-shell l1 mass = x/phi(x)")


def check_exponents():
    alpha = (29.0 - 5.0 * math.sqrt(33.0)) / 8.0
    kappa = alpha / 20.0
    eta = kappa / 4.0
    optimal = kappa / (1.0 + kappa)
    beta_min = Fraction(4, 7)
    kc_threshold = Fraction(17, 30)
    if not float(beta_min) > float(kc_threshold):
        raise AssertionError("M2 prime exponent does not clear KC threshold")
    if not (0.0 < eta < optimal < 1.0 / 7.0):
        raise AssertionError((eta, optimal))
    # If x~Q, deletion would require H <= Q^eta, impossible on H >= Q^(1/7).
    full_face_deficit = 1.0 / 7.0 - eta
    if full_face_deficit <= 0:
        raise AssertionError(full_face_deficit)
    print(f"PASS KC exponent ledger alpha={alpha:.12f} kappa={kappa:.12f} eta={eta:.12f}")
    print(f"PASS optimized raw x-saving exponent={optimal:.12f} > eta")
    print(f"PASS full-active M2 deficit exponent >= {full_face_deficit:.12f}")


def check_balanced_split():
    alpha = (29.0 - 5.0 * math.sqrt(33.0)) / 8.0
    kappa = alpha / 20.0
    # Algebraic exponent balance D/x = D^{-kappa}, D=x^{1/(1+kappa)}.
    a = 1.0 / (1.0 + kappa)
    small_exp = a - 1.0
    large_exp = -a * kappa
    if abs(small_exp - large_exp) > 1e-14:
        raise AssertionError((small_exp, large_exp))
    print(f"PASS balanced divisor split exponent={-small_exp:.12f}")


if __name__ == "__main__":
    check_exact_identity()
    check_shell_mass()
    check_exponents()
    check_balanced_split()
    print("ALL G829 EXACT/EXPONENT DIAGNOSTICS PASS")
