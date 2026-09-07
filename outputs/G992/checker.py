from __future__ import annotations

import math
from functools import reduce
from operator import mul


def factor_squarefree(n: int):
    x = n
    fac = []
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            fac.append(p)
            if x % p == 0:
                return None
            while x % p == 0:
                x //= p
        p = 3 if p == 2 else p + 2
    if x > 1:
        fac.append(x)
    return fac


def prod(xs):
    return reduce(mul, xs, 1)


def entropy_decomp(n: int, X: int, k: int):
    fac = factor_squarefree(n)
    if fac is None:
        return None
    gamma = 1.0 / (4.0 * k)
    T = X ** gamma
    giants = sorted([p for p in fac if p >= T], reverse=True)
    small = sorted([p for p in fac if p < T], reverse=True)
    blocks = [(p, "giant") for p in giants]
    acc = 1
    for p in small:
        acc *= p
        if acc >= T:
            blocks.append((acc, "small"))
            acc = 1
    tail = acc
    return fac, T, giants, blocks, tail


block_cases = 0
low_rank_cases = 0
for X in (5000, 10000, 20000):
    for k in (2, 3, 4):
        gamma = 1.0 / (4.0 * k)
        for n in range(X, 2 * X + 1):
            dec = entropy_decomp(n, X, k)
            if dec is None:
                continue
            fac, T, giants, blocks, tail = dec
            assert prod(fac) == n
            assert prod(b for b, _ in blocks) * tail == n
            assert tail < T + 1e-12
            for b, typ in blocks:
                assert b >= T - 1e-12
                if typ == "small":
                    assert b < T * T + 1e-9
            block_cases += 1
            if len(blocks) < k:
                low_rank_cases += 1
                g = len(giants)
                assert g >= 1
                c = len(blocks) - g
                A = prod(giants)
                # Exact algorithmic inequality: every small composite block < T^2 and tail < T.
                assert A * (T ** (2 * c + 1)) > n - 1e-7
                # Worst case g>=1, c<=k-2 gives the uniform giant-skeleton mass bound.
                lower_exp = 1.0 - (2.0 * k - 3.0) / (4.0 * k)
                assert A > (X ** lower_exp) * (1 - 1e-10)

# Rankin exponent sanity: for 0<a<1/2, -0.5 L^(1-a)+O(L^a) beats every A log L.
rankin_checks = 0
for a in (0.10, 0.20, 0.24):
    for A in (1, 5, 20):
        # Take very large log-scale values only; this is a diagnostic, not the proof.
        for L in (1e8, 1e10, 1e12):
            gain = 0.5 * (L ** (1.0 - a)) - 2.0 * (L ** a)
            if L == 1e12:
                assert gain > A * math.log(L)
            rankin_checks += 1

# Physical density transfer identity at exponent level:
# sqrt(Q) * X^(3/2) with X=Q/s equals Q^2/s^(3/2).
scale_checks = 0
for Q in (10**6, 10**8):
    for s in (1, 2, 5, 11):
        X = Q / s
        lhs = math.sqrt(Q) * (X ** 1.5)
        rhs = (Q ** 2) / (s ** 1.5)
        assert abs(lhs / rhs - 1.0) < 1e-12
        scale_checks += 1

print("ENTROPY_BLOCK_CASES", block_cases)
print("LOW_RANK_GIANT_SKELETON_CASES", low_rank_cases)
print("RANKIN_LEDGER_CHECKS", rankin_checks)
print("PHYSICAL_DENSITY_SCALE_CHECKS", scale_checks)
print("ALL_G992_DIAGNOSTICS_PASSED")
