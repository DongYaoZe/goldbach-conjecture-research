from __future__ import annotations

import cmath
import math
from itertools import product


def units(n: int):
    return [a for a in range(n) if math.gcd(a, n) == 1]


def mobius_squarefree(n: int) -> int:
    x = n
    k = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            k += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        k += 1
    return -1 if k % 2 else 1


def phi(n: int) -> int:
    return len(units(n))


def e(n: int, a: int) -> complex:
    return cmath.exp(2j * math.pi * (a % n) / n)


def delta(n: int, C: int, x: int, y: int) -> float:
    if math.gcd(x * y * C, n) != 1:
        raise ValueError("delta only on unit face")
    return (1.0 if (x * y - C) % n == 0 else 0.0) - 1.0 / phi(n)


def kloosterman_centered(n: int, C: int, a: int, b: int) -> complex:
    us = units(n)
    S = sum(e(n, a * x + C * b * pow(x, -1, n)) for x in us)
    ca = sum(e(n, a * x) for x in us)
    cb = sum(e(n, b * y) for y in us)
    return S - ca * cb / len(us)


def dft_vec(n: int, coeff: dict[int, complex]):
    return [sum(v * e(n, -a * x) for x, v in coeff.items()) for a in range(n)]


def exact_bilinear(n: int, C: int, u: dict[int, complex], v: dict[int, complex]) -> complex:
    return sum(ux * vy * delta(n, C, x, y) for x, ux in u.items() for y, vy in v.items())


def fourier_bilinear(n: int, C: int, u: dict[int, complex], v: dict[int, complex]) -> complex:
    U = dft_vec(n, u)
    V = dft_vec(n, v)
    total = 0j
    for a in range(n):
        for b in range(n):
            total += U[a] * V[b] * kloosterman_centered(n, C, a, b)
    return total / (n * n)


def common_space_entry(moduli, weights, N, j, p, q):
    total = 0.0
    for d in moduli:
        if math.gcd(N * j * p * q, d) != 1:
            continue
        C = (N * pow(j, -1, d)) % d
        total += mobius_squarefree(d) * weights[d] * delta(d, C, p % d, q % d)
    return total


def direct_divisor_entry(moduli, weights, N, j, p, q):
    total = 0.0
    for d in moduli:
        if math.gcd(N * j * p * q, d) != 1:
            continue
        total += mobius_squarefree(d) * weights[d] * (
            (1.0 if (N - j * p * q) % d == 0 else 0.0) - 1.0 / phi(d)
        )
    return total


def test_fourier_identity():
    cases = 0
    maxerr = 0.0
    for n in [3, 5, 7, 15, 21, 35]:
        us = units(n)
        for C in us[: min(4, len(us))]:
            # deterministic sparse physical vectors on the unit face
            u = {x: complex((x % 5) - 2, (2 * x % 7) - 3) for x in us[: min(4, len(us))]}
            v = {y: complex((3 * y % 5) - 2, (y % 3) - 1) for y in us[-min(4, len(us)): ]}
            lhs = exact_bilinear(n, C, u, v)
            rhs = fourier_bilinear(n, C, u, v)
            err = abs(lhs - rhs)
            maxerr = max(maxerr, err)
            assert err < 2e-10, (n, C, lhs, rhs, err)
            cases += 1
    print(f"PASS centered Fourier/Kloosterman reconstruction cases={cases} maxerr={maxerr:.3e}")


def test_common_space_pullback_and_gram():
    moduli = [5, 7, 11, 13]
    weights = {5: 1.0, 7: 0.75, 11: 1.25, 13: 0.5}
    N = 1009
    j = 2
    P1 = [17, 19, 23, 29]
    P2 = [31, 37, 41, 43]
    # unit face for these choices
    A = {}
    for p in P1:
        for q in P2:
            a = common_space_entry(moduli, weights, N, j, p, q)
            b = direct_divisor_entry(moduli, weights, N, j, p, q)
            assert abs(a - b) < 1e-12
            A[p, q] = a

    hs1 = sum(abs(z) ** 2 for z in A.values())
    hs2 = 0.0
    for d in moduli:
        for f in moduli:
            muw = mobius_squarefree(d) * weights[d] * mobius_squarefree(f) * weights[f]
            cov = 0.0
            Cd = (N * pow(j, -1, d)) % d
            Cf = (N * pow(j, -1, f)) % f
            for p in P1:
                for q in P2:
                    cov += delta(d, Cd, p % d, q % d) * delta(f, Cf, p % f, q % f)
            hs2 += muw * cov
    assert abs(hs1 - hs2) < 1e-10, (hs1, hs2)
    print(f"PASS common-space pullback + exact cross-modulus Gram identity HS2={hs1:.12f}")


def test_direct_sum_sign_gauge():
    # On each full unit space the centered incidence operator P_C-P_const has
    # Frobenius norm^2 = phi(d)-1 and operator norm 1. Multiplying a block by
    # mu(d)=+/-1 changes neither. Verify the Frobenius certificate exactly.
    for d in [3, 5, 7, 15, 21, 35]:
        us = units(d)
        C = us[0]
        frob = 0.0
        frob_signed = 0.0
        mu = mobius_squarefree(d)
        assert mu in (-1, 1)
        for x in us:
            for y in us:
                z = delta(d, C, x, y)
                frob += z * z
                frob_signed += (mu * z) * (mu * z)
        target = len(us) - 1
        assert abs(frob - target) < 1e-10, (d, frob, target)
        assert abs(frob_signed - frob) < 1e-12
    print("PASS block-sign gauge: centered block norms invariant under squarefree mu(d)")


def test_overlap_factorization_bound():
    # For common incidences modulo d,e, l=lcm(d,e) and unit j imply one
    # product residue modulo l. Number of possible integer products in a box
    # is <= 1 + (maxproduct-minproduct)/l, before divisor multiplicity.
    P = 60
    lo, hi = P, 2 * P
    for d, f in product([31, 35, 37, 41], repeat=2):
        if math.gcd(2, math.lcm(d, f)) != 1:
            continue
        l = math.lcm(d, f)
        width = hi * hi - lo * lo
        k_bound = 2 + width // l
        # crude exact count of distinct products satisfying one chosen residue
        C = 1 % l
        vals = {p * q for p in range(lo, hi + 1) for q in range(lo, hi + 1) if math.gcd(p * q, l) == 1 and (p * q - C) % l == 0}
        assert len(vals) <= k_bound, (d, f, l, len(vals), k_bound)
    print("PASS lcm-overlap product-value bound")


if __name__ == "__main__":
    test_fourier_identity()
    test_common_space_pullback_and_gram()
    test_direct_sum_sign_gauge()
    test_overlap_factorization_bound()
    print("ALL G876 EXACT DIAGNOSTICS PASS")
