from __future__ import annotations

import cmath
import math


def chi4(n: int) -> int:
    r = n % 4
    if r % 2 == 0:
        return 0
    return 1 if r == 1 else -1


def chi8(n: int) -> int:
    r = n % 8
    if r % 2 == 0:
        return 0
    return 1 if r in (1, 7) else -1


def chim8(n: int) -> int:
    r = n % 8
    if r % 2 == 0:
        return 0
    return 1 if r in (1, 3) else -1


def mobius(n: int) -> int:
    m = n
    out = 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            out = -out
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        out = -out
    return out


def rad(n: int) -> int:
    out = 1
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            out *= p
            while m % p == 0:
                m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        out *= m
    return out


def target_part(u: int, C: int) -> int:
    r = rad(C)
    h = 1
    for p in range(2, r + 1):
        if r % p == 0:
            prime = True
            for d in range(2, int(math.isqrt(p)) + 1):
                if p % d == 0:
                    prime = False
                    break
            if prime and u % p == 0:
                h *= p
    return h


def kappa(q: int, chi, a: int, c: int) -> float:
    units = [r for r in range(q) if math.gcd(r, q) == 1]
    return sum(chi(r) * chi(c - a * r) for r in units) / len(units)


def v2(n: int) -> int:
    e = 0
    while n and n % 2 == 0:
        e += 1
        n //= 2
    return e


# 1. Exact conductor 4/8 collar tables and pointwise eigen-identities.
local_cases = 0
for q, nu, chi, name in [
    (4, 2, chi4, "chi_-4"),
    (8, 3, chi8, "chi_8"),
    (8, 3, chim8, "chi_-8"),
]:
    c = 2 ** (nu - 1)
    for a in range(1, q, 2):
        kap = kappa(q, chi, a, c)
        eps = -chi(-a)
        assert kap == eps, (name, a, c, kap, eps)
        for n in range(0, 4 * q):
            assert chi(c - a * n) == eps * chi(n), (name, a, c, n)
        local_cases += 1

# 2. Exhaustive small valuation check of the predicted collar support.
valuation_cases = 0
for nu in (2, 3):
    actual = set()
    for b in range(4):
        for C2 in range(6):
            for e in (0, 1):
                t = b + e
                g2 = min(t, C2)
                c2 = C2 - g2
                a2 = t - g2
                if g2 <= 1 and c2 == nu - 1 and a2 == 0:
                    actual.add((b, C2, e, g2))
    predicted = {
        (0, nu - 1, 0, 0),
        (0, nu, 1, 1),
        (1, nu, 0, 1),
    }
    assert actual == predicted, (nu, actual, predicted)
    valuation_cases += len(actual)

# 3. Direct h-v factorization on many pure 2-primary collar cases.
tau = 0.371
factor_cases = 0
for q, chi in [(4, chi4), (8, chi8), (8, chim8)]:
    nu = 2 if q == 4 else 3
    for B in range(1, 13):
        for C in range(2, 65, 2):
            for u in range(1, 220):
                if mobius(u) == 0:
                    continue
                g = math.gcd(B * u, C)
                if mobius(g) == 0:
                    continue
                c = C // g
                r = q // math.gcd(q, c)
                if r != 2:
                    continue
                a = B * u // g
                assert math.gcd(a, c) == 1
                direct = mobius(u) * mobius(g) * cmath.exp(-1j * tau * math.log(g)) * kappa(q, chi, a, c)
                h = target_part(u, C)
                v = u // h
                gh = math.gcd(B * h, C)
                assert gh == g
                ah = B * h // gh
                predicted = (
                    -mobius(h)
                    * mobius(gh)
                    * cmath.exp(-1j * tau * math.log(gh))
                    * chi(-ah)
                    * mobius(v)
                    * chi(v)
                )
                assert abs(direct - predicted) < 1e-12, (q, B, C, u, direct, predicted)
                factor_cases += 1

# 4. The only aligned+collar two-state 2-adic boundary factor cannot vanish at beta>0.
nonvanish_cases = 0
for beta in (0.51, 0.9, 0.999):
    for tau2 in (0.0, 0.2, 3.0, 10.0):
        z = 2 ** complex(-beta, -tau2)
        assert abs(1 - z) >= 1 - 2 ** (-beta) - 1e-12
        assert abs(1 - z) > 0
        nonvanish_cases += 1

print("LOCAL_COLLAR_CHARACTER_CASES", local_cases)
print("VALUATION_SUPPORT_ROWS", valuation_cases)
print("HV_FACTORIZATION_CASES", factor_cases)
print("BOUNDARY_NONVANISH_CASES", nonvanish_cases)
print("ALL_G621_DIAGNOSTICS_PASSED")
