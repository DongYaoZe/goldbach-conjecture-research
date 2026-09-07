from __future__ import annotations

"""Finite diagnostics for G1046 hostile audit of G997.

The proof is in RESULT.md.  This script checks exact elementary identities,
threshold ledgers, and representative finite shell inequalities only.
"""

from math import gcd, log, sqrt


def phi(n: int) -> int:
    out = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            out -= out // p
        p += 1
    if x > 1:
        out -= out // x
    return out


def factor(n: int):
    fs = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            fs.append((p, e))
        p += 1
    if x > 1:
        fs.append((x, 1))
    return fs


def omega(n: int) -> int:
    return len(factor(n))


def tau(n: int) -> int:
    z = 1
    for _, e in factor(n):
        z *= e + 1
    return z


def squarefree(n: int) -> bool:
    return all(e == 1 for _, e in factor(n))


def pmax(n: int) -> int:
    fs = factor(n)
    return max((p for p, _ in fs), default=1)


# 1. Squarefree tau and omega additivity / largest-prime inequality.
sf = 0
rv = 0
for n in range(1, 30001):
    if squarefree(n):
        assert tau(n) == 2 ** omega(n)
        if n > 1:
            assert pmax(n) ** omega(n) >= n
        sf += 1

for v in range(1, 180):
    if not squarefree(v):
        continue
    for d in range(1, 180):
        if squarefree(d) and gcd(v, d) == 1:
            assert squarefree(v * d)
            assert omega(v * d) == omega(v) + omega(d)
            rv += 1

# 2. Divisor first moment used in the Markov step.
running = 0
for X in range(1, 30001):
    running += tau(X)
    assert running <= X * (1.0 + log(max(1, X))) + 1e-9

# 3. Complement tail: crude phi>=1 majorant and V^{-1/2} envelope.
for V in (10, 30, 100, 300, 1000):
    partial = sum(1.0 / (v ** 1.5 * phi(v)) for v in range(V + 1, 100000))
    assert partial < 2.0 / sqrt(V)

# 4. Restoration exponents.  G997 full-v tail exponent is C-B/2.
# High-omega exponent is C+1-a*log(2), after +L Route125 cancels 1/log P.
for C in (0, 1, 3, 8, 20):
    for R in (1, 3, 7, 15):
        B = 2.0 * (C + R + 1)
        assert C - B / 2 <= -R - 1 + 1e-12
        a = (C + R + 2) / log(2.0)
        assert C + 1 - a * log(2.0) <= -R - 1 + 1e-12

# 5. Representative shell relation: r in [Q/s,2Q/s) and r=vd implies
# d in [Q/(sv),2Q/(sv)); there is no additional independent d-shell count.
Q = 2 ** 18
shell_cases = 0
for s in range(1, 20):
    lo_r = Q // s
    hi_r = 2 * Q // s
    for r in range(max(1, lo_r), min(hi_r, lo_r + 250)):
        for d in range(1, int(sqrt(r)) + 1):
            if r % d:
                continue
            for dd in (d, r // d):
                v = r // dd
                assert v * dd == r
                assert Q / (2 * s * v) <= dd <= 2 * Q / (s * v) + 1
                shell_cases += 1

# 6. Super-polylog scale comparison: exp(c L/log L) eventually dominates L^K.
# The finite checks are examples only; the proof is L/(log L)^2 -> infinity.
for c in (0.01, 0.03, 0.1):
    for K in (1, 5, 20):
        L = 10 ** 8
        assert c * L / log(L) > K * log(L)

print(f"squarefree identity cases={sf}")
print(f"coprime omega-additivity cases={rv}")
print(f"shell relation cases={shell_cases}")
print("v-tail ledger: C_rest-B/2")
print("high-omega ledger: C_rest+1-a*log(2)")
print("Route125: +1 log exponent cancels clean -1/logP, leaving the Markov +1")
print("super-polylog consequence: exp(c logN/loglogN) dominates every fixed log power")
print("G1046_G997_AUDIT_DIAGNOSTICS=PASS")
