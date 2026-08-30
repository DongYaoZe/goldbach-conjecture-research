#!/usr/bin/env python3
"""Exact/small-n probes for G63 stable-tail convolution identities.

No external packages.  This is an audit aid, not a proof: the proof is the
Dirichlet-convolution algebra recorded in TRACE/RESULT.
"""
from __future__ import annotations

import math
from functools import lru_cache
from itertools import product


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def omega(n: int) -> int:
    r = 0
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            r += 1
        p += 1
    if n > 1:
        r += 1
    return r


def mobius(n: int) -> int:
    if n == 1:
        return 1
    m = n
    r = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            r += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        r += 1
    return -1 if r % 2 else 1


def von_mangoldt(n: int) -> float:
    if n <= 1:
        return 0.0
    m = n
    prime = None
    p = 2
    while p * p <= m:
        if m % p == 0:
            prime = p
            while m % p == 0:
                m //= p
            break
        p += 1
    if prime is None:
        return math.log(n)  # n prime
    if m != 1:
        return 0.0
    return math.log(prime)


@lru_cache(None)
def Hpow(r: int, n: int) -> int:
    """H^{*r}(n), H=1_{n>1}; H^{*0}=delta."""
    if r == 0:
        return int(n == 1)
    return sum(Hpow(r - 1, n // d) for d in divisors(n) if d > 1)


def F(s: int, n: int) -> float:
    """F_s=L*H^{*(s-1)} with L(n)=log n, L(1)=0."""
    return sum(math.log(d) * Hpow(s - 1, n // d) for d in divisors(n) if d > 1)


def lambda_Hpow(r: int, n: int) -> float:
    return sum(von_mangoldt(d) * Hpow(r, n // d) for d in divisors(n) if d > 1)


def stable_tail_direct(n: int) -> float:
    return sum(((-1) ** (s - 1)) * F(s, n) for s in range(4, omega(n) + 2))


def stable_tail_rhs(n: int) -> float:
    return -lambda_Hpow(3, n)


def finite_partial(K: int, n: int) -> float:
    return sum(((-1) ** (s - 1)) * F(s, n) for s in range(1, K + 1))


def finite_rhs(K: int, n: int) -> float:
    return von_mangoldt(n) + ((-1) ** (K + 1)) * lambda_Hpow(K, n)


def phi(n: int) -> int:
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


def centered_sign_examples(X: int = 250):
    f = {n: lambda_Hpow(3, n) for n in range(1, X + 1)}
    examples = []
    for q in range(3, 14):
        mean = sum(f[n] for n in range(1, X + 1) if math.gcd(n, q) == 1) / phi(q)
        for a in range(1, q):
            if math.gcd(a, q) != 1:
                continue
            ap = sum(f[n] for n in range(1, X + 1) if n % q == a)
            delta = ap - mean
            if delta != 0:
                examples.append((q, a, delta))
    pos = next(x for x in examples if x[2] > 0)
    neg = next(x for x in examples if x[2] < 0)
    return pos, neg


def localized_L_convolution_mu_at(n: int, selected: set[int]) -> float:
    # (L_selected * mu)(n), where L_selected(d)=log d for d in selected.
    return sum((math.log(d) if d in selected else 0.0) * mobius(n // d)
               for d in divisors(n))


def main():
    tol = 2e-10
    worst_tail = (0.0, None)
    worst_fin = (0.0, None)
    for n in range(1, 501):
        e = abs(stable_tail_direct(n) - stable_tail_rhs(n))
        if e > worst_tail[0]:
            worst_tail = (e, n)
        for K in range(1, 8):
            e2 = abs(finite_partial(K, n) - finite_rhs(K, n))
            if e2 > worst_fin[0]:
                worst_fin = (e2, (K, n))
    assert worst_tail[0] < tol, worst_tail
    assert worst_fin[0] < tol, worst_fin

    print("stable tail checked for n<=500: PASS", worst_tail)
    print("finite Bonferroni identity K<=7,n<=500: PASS", worst_fin)

    print("\nprime-power exact coefficient check (tail/log p = -C(e-1,3))")
    for p in (2, 3, 5):
        for e in range(1, 9):
            n = p ** e
            got = stable_tail_direct(n) / math.log(p)
            want = -math.comb(e - 1, 3) if e >= 4 else 0
            assert abs(got - want) < tol
            print(f"p={p:>2}, e={e}: {got:.0f}")

    print("\nsmall Omega support")
    for n in (2, 4, 6, 8, 12, 16, 30, 210, 330):
        print(n, "Omega=", omega(n), "tail=", stable_tail_direct(n))

    # A decisive warning for pre-localizing the distinguished logarithmic slot.
    # Localize L to d=2 before the geometric summation.  The collapsed first
    # factor is L_{2}*mu, which is nonzero at composite 6; it is NOT a dyadic
    # localization of Lambda.
    val = localized_L_convolution_mu_at(6, {2})
    print("\npre-localized distinguished L-slot warning")
    print("(L_{d=2} * mu)(6) / log(2) =", val / math.log(2))
    print("Lambda(6) =", von_mangoldt(6))
    assert abs(val + math.log(2)) < tol and von_mangoldt(6) == 0.0

    pos, neg = centered_sign_examples()
    print("\ncentered AP discrepancy of f=Lambda*H^3 has both signs")
    print("positive example (q,a,Delta_f):", pos)
    print("negative example (q,a,Delta_f):", neg)
    print("Therefore Delta_{-f} also has both signs (opposite signs).")


if __name__ == "__main__":
    main()
