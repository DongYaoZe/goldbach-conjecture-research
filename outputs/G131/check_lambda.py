#!/usr/bin/env python3
"""Finite sanity checks for G131. Pure Python; no external packages."""
import math

M = 1_100_000
spf = list(range(M + 1))
for i in range(2, int(M**0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, M + 1, i):
            if spf[j] == j:
                spf[j] = i
isprime = [False, False] + [spf[i] == i for i in range(2, M + 1)]
primes = [i for i in range(2, M + 1) if isprime[i]]

def factor(n):
    out = []
    while n > 1:
        p = spf[n]
        out.append(p)
        n //= p
    return out

def mu(n):
    fs = factor(n)
    return 0 if len(fs) != len(set(fs)) else (-1) ** len(fs)

def pminus(n):
    return math.inf if n == 1 else spf[n]

def lam_direct(q, alpha, t=0.0, log_weight=False):
    ans = 0.0
    for p in primes:
        if p > alpha or p > q:
            break
        if q % p:
            continue
        c = q // p
        if pminus(c) > p:
            w = math.log(p) if log_weight else 1.0
            ans += w * mu(c) * c ** (-t)
    return ans

def lam_formula(q, alpha, t=0.0, log_weight=False):
    p = pminus(q)
    if p is math.inf or p > alpha or mu(q) == 0:
        return 0.0
    w = math.log(p) if log_weight else 1.0
    return -w * mu(q) * (q / p) ** (-t)

# 1. Structural formula.
for alpha in (5, 11, 23):
    for t in (0.0, 0.3, 1.0):
        bad = [q for q in range(2, 300)
               if abs(lam_direct(q, alpha, t) - lam_formula(q, alpha, t)) > 1e-12]
        assert not bad, (alpha, t, bad[:10])

# 2. In alpha < Q and 2Q < alpha^2, lambda_0 = -mu - 1_prime on (Q,2Q].
for alpha, Q in ((101, 1500), (53, 500)):
    assert alpha < Q and 2 * Q < alpha * alpha
    lhs = sum(round(lam_direct(q, alpha)) for q in range(Q + 1, 2 * Q + 1))
    rhs = -sum(mu(q) for q in range(Q + 1, 2 * Q + 1)) \
          -sum(1 for q in range(Q + 1, 2 * Q + 1) if isprime[q])
    assert lhs == rhs, (alpha, Q, lhs, rhs)
    print("interval identity", alpha, Q, lhs, rhs)

# 3. Canonical selector can contain several primes <= alpha; clean selector cannot.
for q in (2 * 3, 2 * 5 * 17, 3 * 7 * 31, 2 * 101):
    fs = sorted(set(factor(q)))
    can = lam_formula(q, 20)
    clean = can if mu(q) and fs and fs[0] <= 20 and all(p > 20 for p in fs[1:]) else 0.0
    print("selector", q, fs, can, clean)

# 4. Balanced well-factorability support obstruction: q=2r, r>sqrt(D).
for D in (10_000, 100_000, 1_000_000):
    rs = [r for r in primes if D // 3 < r <= D // 2]
    r = rs[-1]
    q = 2 * r
    divs = (1, 2, r, q)
    legal = [(a, q // a) for a in divs
             if q % a == 0 and a <= math.sqrt(D) and q // a <= math.sqrt(D)]
    assert not legal
    assert lam_formula(q, max(2, int(D ** 0.1))) != 0
    print("well-factor obstruction", D, q, r, legal)

print("G131 finite checks: PASS")
