#!/usr/bin/env python3
from math import ceil, gcd

# Independent finite diagnostics for the exact algebra/exponent ledger in G999.


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    out = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                out = -out
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            out = -out
        a %= n
    return out if n == 1 else 0


def chi2(k, q2, kind):
    if q2 == 1:
        return 1
    if gcd(k, q2) > 1:
        return 0
    if q2 == 4:
        return 1 if k % 4 == 1 else -1
    if q2 == 8:
        # The two primitive real characters modulo 8: (2/.) and (-2/.).
        c2 = 1 if k % 8 in (1, 7) else -1
        cm1 = 1 if k % 4 == 1 else -1
        return c2 if kind == 0 else c2 * cm1
    raise ValueError(q2)


def split_identity(qo, q2, kind, lo, length):
    inv = pow(q2, -1, qo) if q2 > 1 else 1
    direct = []
    for k in range(lo + 1, lo + length + 1):
        val = chi2(k, q2, kind) * jacobi(k, qo)
        if val:
            direct.append((k, val))

    split = []
    residues = range(q2) if q2 > 1 else (0,)
    for a in residues:
        if q2 > 1 and gcd(a, q2) > 1:
            continue
        c2 = chi2(a, q2, kind) if q2 > 1 else 1
        if q2 == 1:
            for k in range(lo + 1, lo + length + 1):
                val = jacobi(k, qo)
                if val:
                    split.append((k, val))
            continue
        j0 = (lo + 1 - a + q2 - 1) // q2
        j1 = (lo + length - a) // q2
        for j in range(j0, j1 + 1):
            k = a + q2 * j
            val = c2 * jacobi(q2, qo) * jacobi(j + a * inv, qo)
            if val:
                split.append((k, val))
    return sorted(direct) == sorted(split)


split_checks = 0
for qo in (3, 5, 7, 11, 15, 21, 33, 35, 55, 77, 105):
    for q2 in (1, 4, 8):
        kinds = (0, 1) if q2 == 8 else (0,)
        for kind in kinds:
            for lo in (0, 1, 8, 37):
                for length in (1, 4, 13, 29):
                    assert split_identity(qo, q2, kind, lo, length)
                    split_checks += 1

# Burgess exponent audit. Source epsilon is inside the 3r-moment exponent,
# so after taking the 3r-th root it contributes eps_B/(3r).
ledger_checks = 0
for eta in (0.005, 0.01, 0.02, 0.05, 0.10, 0.20):
    r = max(3, ceil(1 / eta))
    eps_B = eta / 4
    source_H_exp = 1 / (2 * r) + eps_B
    physical_H_exp = 1 / 4 + eta
    assert source_H_exp < physical_H_exp
    relative = -physical_H_exp / r + (r + 1) / (4 * r * r) + eps_B / (3 * r)
    claimed = -2 * eta / (3 * r)
    assert relative <= claimed + 1e-15
    assert claimed < 0
    ledger_checks += 1

# Exact 2-primary conductor group fact used in the proof:
# for a>=4, the odd squares mod 2^a are exactly the units 1 mod 8.
square_checks = 0
for a in range(4, 14):
    mod = 2 ** a
    squares = {x * x % mod for x in range(1, mod, 2)}
    target = {x for x in range(1, mod, 2) if x % 8 == 1}
    assert squares == target
    square_checks += 1

print('G999 HOSTILE DIAGNOSTICS PASS')
print('bounded_2adic_split_checks', split_checks)
print('burgess_exponent_ledger_checks', ledger_checks)
print('two_primary_square_subgroup_checks', square_checks)
print('finite checks are diagnostic only')
