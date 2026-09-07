#!/usr/bin/env python3
"""Finite diagnostics for G1080.

These checks verify only exact finite algebra used in the G1080 obstruction:
- coprime divisor splitting d=d1*d2;
- CRT relative-coordinate congruence equivalence;
- finite additive detector identity;
- exact shell-support compensation on complete residue boxes;
- the extreme d=C shell.
They are diagnostics, not a proof of any asymptotic Goldbach estimate.
"""
from __future__ import annotations

import cmath
import math
import random


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def invmod(a: int, m: int) -> int:
    return pow(a, -1, m)


def crt2(a: int, m: int, b: int, n: int) -> int:
    assert math.gcd(m, n) == 1
    return (a + m * (((b - a) * invmod(m, n)) % n)) % (m * n)


def detector(m: int, e: int) -> complex:
    return sum(cmath.exp(2j * math.pi * h * e / m) for h in range(m))


rng = random.Random(1080)
split_checks = 0
congruence_checks = 0
detector_checks = 0
compensation_checks = 0
extreme_checks = 0
principal_shadow_checks = 0

# Exact coprime divisor split and modular-shell equivalence.
for _ in range(260):
    while True:
        c1 = rng.randint(2, 55)
        c2 = rng.randint(2, 55)
        if math.gcd(c1, c2) == 1:
            break
    C = c1 * c2
    q1 = rng.choice([q for q in range(1, c1) if math.gcd(q, c1) == 1])
    q2 = rng.choice([q for q in range(1, c2) if math.gcd(q, c2) == 1])
    X1 = rng.randint(-200, 200)
    X2 = rng.randint(-200, 200)
    rho = crt2((X1 * invmod(q1, c1)) % c1, c1,
               (X2 * invmod(q2, c2)) % c2, c2)

    for d in divisors(C):
        d1 = math.gcd(d, c1)
        d2 = math.gcd(d, c2)
        assert d == d1 * d2
        assert c1 % d1 == 0 and c2 % d2 == 0
        m1, m2 = c1 // d1, c2 // d2
        assert C // d == m1 * m2
        assert math.gcd(m1, m2) == 1
        split_checks += 1

        for r in range(-35, 36):
            left = ((r - rho) % (C // d) == 0)
            E1 = X1 - q1 * r
            E2 = X2 - q2 * r
            right = (E1 % m1 == 0 and E2 % m2 == 0)
            assert left == right
            congruence_checks += 1

# Finite additive orthogonality: sum_h e_m(hE) = m 1_{m|E}.
for m in range(1, 45):
    for e in range(-70, 71):
        got = detector(m, e)
        want = m if e % m == 0 else 0
        assert abs(got - want) < 2e-10
        detector_checks += 1

# Exact compensation model.  For a unit a mod m and a complete number of
# residue periods B, m * #{b in [0,B): a*b == y mod m} = B.
# Thus the two-row shell coefficient m1*m2 is cancelled exactly by the
# enlarged congruence support in a positive rectangular box.
for _ in range(500):
    m1 = rng.randint(1, 35)
    m2 = rng.randint(1, 35)
    a1 = rng.choice([a for a in range(1, max(2, m1 + 1)) if math.gcd(a, m1) == 1]) if m1 > 1 else 1
    a2 = rng.choice([a for a in range(1, max(2, m2 + 1)) if math.gcd(a, m2) == 1]) if m2 > 1 else 1
    y1 = rng.randrange(m1) if m1 > 1 else 0
    y2 = rng.randrange(m2) if m2 > 1 else 0
    L = math.lcm(m1, m2)
    B = L * rng.randint(1, 5)
    n1 = sum(1 for b in range(B) if (a1 * b - y1) % m1 == 0)
    n2 = sum(1 for b in range(B) if (a2 * b - y2) % m2 == 0)
    assert m1 * n1 == B
    assert m2 * n2 == B
    assert m1 * m2 * n1 * n2 == B * B
    compensation_checks += 1

# Rough-circle principal shadow. If c1,c2 are distinct primes > D, then every
# nontrivial divisor d of C=c1*c2 lies in the high shell and
# sum_{d|C,d>D} mu(d) = -1. In the finite additive expansion of each shell,
# the double-zero detector frequency contributes exactly 1, independently of d.
# Hence the coherent high-shell zero-frequency shadow has coefficient -1,
# not a power-saving coefficient.
primes = [p for p in range(11, 100) if all(p % r for r in range(2, int(p**0.5) + 1))]
for c1 in primes[:12]:
    for c2 in primes[12:24]:
        if c1 == c2:
            continue
        D = 7
        C = c1 * c2
        high = [d for d in divisors(C) if d > D]
        def mobius_squarefree(d: int) -> int:
            n = d
            parity = 0
            p = 2
            while p * p <= n:
                if n % p == 0:
                    n //= p
                    parity ^= 1
                    if n % p == 0:
                        return 0
                    while n % p == 0:
                        n //= p
                p += 1
            if n > 1:
                parity ^= 1
            return -1 if parity else 1
        shadow = sum(mobius_squarefree(d) for d in high)
        assert shadow == -1
        principal_shadow_checks += 1

# Extreme shell d=C: m1=m2=1 and all modular restrictions disappear.
for _ in range(300):
    while True:
        c1 = rng.randint(2, 70)
        c2 = rng.randint(2, 70)
        if math.gcd(c1, c2) == 1:
            break
    C = c1 * c2
    d = C
    d1, d2 = c1, c2
    m1, m2 = c1 // d1, c2 // d2
    assert m1 == m2 == 1 and C // d == 1
    for E1 in (rng.randint(-500, 500), 0):
        for E2 in (rng.randint(-500, 500), 0):
            assert E1 % m1 == 0 and E2 % m2 == 0
            extreme_checks += 1

print("G1080 DIAGNOSTIC CHECK PASS")
print("coprime_divisor_split_checks", split_checks)
print("modular_shell_equivalence_checks", congruence_checks)
print("finite_detector_checks", detector_checks)
print("exact_support_compensation_checks", compensation_checks)
print("extreme_d_equals_C_checks", extreme_checks)
print("rough_principal_shadow_checks", principal_shadow_checks)
print("finite checks are diagnostic only")
