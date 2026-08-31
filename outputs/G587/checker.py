from __future__ import annotations

import cmath
import math


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    s = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            s += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        s += 1
    return -1 if s % 2 else 1


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def projector(q: int, m: int, tau: float) -> complex:
    total = 0j
    for e in divisors(m):
        mu = mobius(e)
        if not mu:
            continue
        k = m // e
        if math.gcd(k, q) != 1:
            continue
        total += mu * math.log(k) * cmath.exp(1j * tau * math.log(k / e))
    return total


def is_squarefree(n: int) -> bool:
    return mobius(n) != 0


def von_mangoldt(n: int) -> float:
    if n <= 1:
        return 0.0
    for p in range(2, n + 1):
        isprime = all(p % r for r in range(2, int(math.isqrt(p)) + 1))
        if not isprime:
            continue
        x = n
        j = 0
        while x % p == 0:
            x //= p
            j += 1
        if x == 1 and j >= 1:
            return math.log(p)
    return 0.0


# 1. Independent finite diagnostic for the all-tau physical collapse.
taus = [0.0, 0.17, 1.0, -0.73]
cases = 0
maxerr = 0.0
for q in range(1, 35):
    for C in range(1, 60):
        g = math.gcd(q, C)
        a = q // g
        c = C // g
        for n in range(1, 35):
            m = C - q * n
            if m <= 0:
                break
            assert m % g == 0
            M = m // g
            assert math.gcd(a, c) == 1
            assert math.gcd(a, M) == 1
            for tau in taus:
                lhs = projector(q, m, tau)
                if is_squarefree(g) and math.gcd(M, g) == 1:
                    rhs = mobius(g) * cmath.exp(-1j * tau * math.log(g)) * projector(1, M, tau)
                else:
                    rhs = 0j
                err = abs(lhs - rhs)
                maxerr = max(maxerr, err)
                assert err < 2e-11, (q, C, n, tau, lhs, rhs)
                cases += 1

# 2. At tau=0, the q=1 projector is von Mangoldt.
for m in range(1, 300):
    assert abs(projector(1, m, 0.0) - von_mangoldt(m)) < 2e-12

# 3. Residue legality: d | (c-a n), (a,c)=1 => (a,d)=1.
residue_cases = 0
for a in range(1, 50):
    for c in range(1, 70):
        if math.gcd(a, c) != 1:
            continue
        for n in range(1, 60):
            M = c - a * n
            if M <= 0:
                break
            for d in divisors(M):
                assert math.gcd(a, d) == 1
                inv = pow(a, -1, d) if d > 1 else 0
                if d > 1:
                    assert (n - c * inv) % d == 0
                residue_cases += 1

# 4. Coefficientwise centering noncommutation already appears at tau=0,g=1.
noncommuting = 0
for a in range(2, 50):
    phi = sum(1 for j in range(1, a + 1) if math.gcd(j, a) == 1)
    comm = 1.0 - phi / a
    if abs(comm) > 1e-15:
        noncommuting += 1
assert noncommuting == 48

print(f"PASS: G587 finite algebra diagnostics")
print(f"all-tau collapse cases: {cases}, max error {maxerr:.3e}")
print(f"residue legality cases: {residue_cases}")
print(f"tau=0 g=1 noncommuting a-values: {noncommuting}")
