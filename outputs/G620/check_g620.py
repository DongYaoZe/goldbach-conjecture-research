from __future__ import annotations

from itertools import product
from math import gcd


def chi4(n: int) -> int:
    n %= 4
    if gcd(n, 4) > 1:
        return 0
    return 1 if n == 1 else -1


def chi8_plus(n: int) -> int:
    n %= 8
    if gcd(n, 8) > 1:
        return 0
    return {1: 1, 3: -1, 5: -1, 7: 1}[n]


def chi8_minus(n: int) -> int:
    n %= 8
    if gcd(n, 8) > 1:
        return 0
    return {1: 1, 3: 1, 5: -1, 7: -1}[n]


def mu(n: int) -> int:
    sign = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        sign = -sign
    return sign


def rad(n: int) -> int:
    out = 1
    p = 2
    while p * p <= n:
        if n % p == 0:
            out *= p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out *= n
    return out


def squarefree_divisors(r: int):
    primes = []
    p = 2
    while p * p <= r:
        if r % p == 0:
            primes.append(p)
            while r % p == 0:
                r //= p
        p += 1
    if r > 1:
        primes.append(r)
    for bits in product((0, 1), repeat=len(primes)):
        h = 1
        for p, bit in zip(primes, bits):
            if bit:
                h *= p
        yield h


def v_p(n: int, p: int) -> int:
    out = 0
    while n and n % p == 0:
        n //= p
        out += 1
    return out


def phase_ratio(chi, c: int, a: int, n: int = 1):
    den = chi(a) * chi(n)
    if den == 0:
        return None
    return chi(c - a * n) / den


# 1. Exact primitive-real 2-adic phase table on the repaired coherent collar.
expected = {
    "chi4": {0: -1, 2: 1},
    "chi8+": {0: 1, 4: -1},
    "chi8-": {0: -1, 4: 1},
}
for name, q, chi in [
    ("chi4", 4, chi4),
    ("chi8+", 8, chi8_plus),
    ("chi8-", 8, chi8_minus),
]:
    for cmod, want in expected[name].items():
        got = set()
        for a in range(1, q, 2):
            for n in range(1, q, 2):
                got.add(phase_ratio(chi, cmod, a, n))
        assert got == {want}, (name, cmod, got, want)
print("TWO_ADIC_PHASE_TABLE_PASS")


# 2. Exact local (M,g)=1 classification for every valuation pattern with v_p(g)=1.
for p in [2, 3, 5, 7]:
    for d in range(1, 5):
        for b in range(4):
            for eps in (0, 1):
                h = min(b + eps, d)
                if h != 1:
                    continue
                alpha = b + eps - h
                gamma = d - h
                a = p**alpha
                c = p**gamma
                for n in range(p):
                    actual = (c - a * n) % p != 0
                    if gamma >= 1:
                        predicted = n % p != 0
                    elif alpha >= 1:
                        predicted = True
                    else:
                        predicted = n % p != 1  # normalized unit a=c=1
                    assert actual == predicted, (p, d, b, eps, n)
print("LOCAL_M_GCD_TABLE_PASS")


# 3. Exact repaired-coherent p-adic criterion at conductor-support primes.
# lambda=v_p(q0/(q0,2)); coherent + squarefree g iff b+eps<=1 and b+eps<=d-lambda.
for lam in [1, 2]:
    for d in range(0, 6):
        for b in range(0, 5):
            for eps in (0, 1):
                h = min(b + eps, d)
                direct = h <= 1 and d - h >= lam
                simplified = b + eps <= 1 and b + eps <= d - lam
                assert direct == simplified, (lam, d, b, eps, h)
print("REPAIRED_PADIC_CRITERION_PASS")


# 4. Hostile diagnostic: finite target-sharing sum on the full repaired r_g in {1,2} collar.
# This is finite evidence only, not an infinite proof.  It stresses the mod-4 and mod-8 collars.
beta = 0.91
for q0, chi in [(4, chi4), (8, chi8_plus), (8, chi8_minus)]:
    qstar = q0 // 2
    tested = 0
    minimum = 10.0
    for C in range(1, 97):
        for B in range(1, 25):
            rows = []
            for h in squarefree_divisors(rad(C)):
                g = gcd(B * h, C)
                if mu(g) == 0:
                    continue
                c = C // g
                a = B * h // g
                if c % qstar:
                    continue
                if gcd(a, c) != 1:
                    raise AssertionError(("bad primitive reduction", B, C, h))
                eta = phase_ratio(chi, c, a, 1)
                if eta in (None, 0):
                    continue
                coeff = mu(h) * mu(g) * eta * chi(a)
                if coeff == 0:
                    raise AssertionError(("zero allowed coeff", q0, B, C, h))
                rows.append((h, g, coeff))
            if not rows:
                continue
            for tau in [0.0, 0.37, 2.1]:
                value = sum(
                    coeff * (g ** (-1j * tau)) * (h ** (-beta))
                    for h, g, coeff in rows
                )
                tested += 1
                minimum = min(minimum, abs(value))
                assert abs(value) > 1e-10, (q0, B, C, tau, rows, value)
    print(f"FINITE_COLLAR_q0={q0}_tested={tested}_minabs={minimum:.12g}")

print("ALL_G620_DIAGNOSTICS_PASSED")
