"""G39: exact P/P2 coefficient audit for the two Chen weights behind Wu 2008 Lemma 2.2.

This is a finite algebraic/configuration checker, not a proof of Goldbach.
It only checks the case analysis used in TRACE/RESULT and computes a heuristic
integral used to reject an over-strong semiprime-only bridge.
"""
from __future__ import annotations

import math
import itertools
import random

A = 1 / 11.49
B = 1 / 6.18
G = 0.5 - 3 * A
H = 25 / 128
R57 = 57 / 224


def two_delta_prime(u: float, kappa: float, sigma: float) -> int:
    """2*delta_{kappa,sigma} for a prime q=N^u, away from endpoints."""
    if u < kappa:
        return 0
    return 1 if u < sigma else 2


def two_delta_semiprime_direct(u: float, v: float, kappa: float, sigma: float) -> int:
    """Direct evaluation of 2*delta for distinct q=r*s, u=log_N r < v=log_N s.

    Implements Wu 2004 Lemma 9.1 pointwise weight
      delta = 1 - s1/2 - s2 - s3/2
    on squarefree, kappa-rough P2 support (s4=0).
    """
    if not (u < v and u + v < 1):
        raise ValueError("need ordered distinct factors with rs<N")
    if u < kappa:
        return 0
    s1 = int(kappa <= u < sigma) + int(kappa <= v < sigma)
    split = u + 2 * v < 1
    s2 = int(sigma <= u and split)
    s3 = int(kappa <= u < sigma <= v and split)
    return 2 - s1 - 2 * s2 - s3


def two_delta_semiprime_formula(u: float, v: float, kappa: float, sigma: float) -> int:
    if u < kappa or u + 2 * v < 1:
        return 0
    return 1 if u < sigma else 2


def combined_prime(u: float) -> int:
    return two_delta_prime(u, A, 1 / 3) + two_delta_prime(u, B, G)


def combined_semiprime(u: float, v: float) -> int:
    return (
        two_delta_semiprime_direct(u, v, A, 1 / 3)
        + two_delta_semiprime_direct(u, v, B, G)
    )


def c_of_u(u: float) -> int:
    if u < A:
        return 0
    if u < B:
        return 1
    if u < G:
        return 2
    if u < 1 / 3:
        return 3
    return 4


def expected_combined_semiprime_formula(u: float, v: float) -> int:
    return c_of_u(u) * int(u + 2 * v >= 1)


def li_final_prime_term_weight(u: float) -> int:
    """Direct net coefficient from Li Lemma 3.1 S1--S7 on q prime."""
    w = 3 * int(u >= A) + int(u >= B)
    w -= 2 * int(A <= u < H)       # S3
    w -= int(H <= u < 1 / 4)       # S4
    w -= int(1 / 4 <= u < R57)     # S5
    w -= int(R57 <= u < 1 / 3)     # S6
    w -= int(H <= u < G)           # S7
    return w


def li_final_semiprime_term_weight(u: float, v: float) -> int:
    """Direct net coefficient from Li Lemma 3.1 S1--S13 for q=r*s."""
    if not (u < v and u + v < 1):
        raise ValueError("need ordered distinct factors with rs<N")
    w = 3 * int(u >= A) + int(u >= B)
    # In a one-factor term, the unextracted factor must still be A-rough.
    # Thus none of S3--S7 survives when the least factor u<A.
    if u >= A:
        for t in (u, v):
            w -= 2 * int(A <= t < H)
            w -= int(H <= t < 1 / 4)
            w -= int(1 / 4 <= t < R57)
            w -= int(R57 <= t < 1 / 3)
            w -= int(H <= t < G)
    w += int(A <= u < v < B)                         # S8
    w += int(A <= u < B <= v < H)                   # S9
    w += int(A <= u < B and H <= v < G)             # S10
    split = u + 2 * v < 1
    w -= 2 * int(G <= u < v and split)               # S11
    w -= int(A <= u < 1 / 3 <= v and split)          # S12
    w -= int(B <= u < G <= v and split)              # S13
    return w


def li_final_squarefree_weight(xs: tuple[float, ...]) -> int:
    """Literal Li Lemma 3.1 coefficient on a clean squarefree configuration.

    xs are strictly increasing log_N prime-factor exponents with sum(xs)<1.
    This encodes residual roughness/sieving conditions for S1--S15.
    """
    k = len(xs)
    if not (all(xs[i] < xs[i+1] for i in range(k-1)) and sum(xs) < 1):
        raise ValueError("need strictly ordered squarefree exponents with product<N")
    w = 3 * int(xs[0] >= A) + int(xs[0] >= B)

    # S3--S7: choose one extracted factor t; all residual factors must be A-rough.
    for i, t in enumerate(xs):
        residual = xs[:i] + xs[i+1:]
        if residual and min(residual) < A:
            continue
        w -= 2 * int(A <= t < H)
        w -= int(H <= t < 1/4)
        w -= int(1/4 <= t < R57)
        w -= int(R57 <= t < 1/3)
        w -= int(H <= t < G)

    # S8--S10: extract an ordered pair p2<p1; residual must be A-rough.
    for i, j in itertools.combinations(range(k), 2):
        u, v = xs[i], xs[j]
        residual = tuple(x for m, x in enumerate(xs) if m not in (i, j))
        if residual and min(residual) < A:
            continue
        w += int(A <= u < v < B)
        w += int(A <= u < B <= v < H)
        w += int(A <= u < B and H <= v < G)

    # S11, S12: after p1<p2 extraction every residual prime must exceed p2.
    # S13: residual primes must be at least sqrt(N/(p1 p2)).
    for i, j in itertools.combinations(range(k), 2):
        u, v = xs[i], xs[j]
        residual = tuple(x for m, x in enumerate(xs) if m not in (i, j))
        split = u + 2*v < 1
        residual_gt_v = all(x > v for x in residual)
        w -= 2 * int(G <= u < v and split and residual_gt_v)
        w -= int(A <= u < 1/3 <= v and split and residual_gt_v)
        z0 = (1-u-v)/2
        residual_ge_z0 = all(x >= z0 for x in residual)
        w -= int(B <= u < G <= v and split and residual_ge_z0)

    # S14: p4<p3<p2<p1 all in [A,B); residual is p3-rough.
    # S15: p1<p2<p3<B<=p4 with p4< N^(1/2-2A)/p3; residual p2-rough.
    for inds in itertools.combinations(range(k), 4):
        ys = tuple(xs[i] for i in inds)
        residual = tuple(x for m, x in enumerate(xs) if m not in inds)
        y0, y1, y2, y3 = ys
        w -= int(A <= y0 < y1 < y2 < y3 < B and all(x >= y1 for x in residual))
        w -= int(
            A <= y0 < y1 < y2 < B <= y3 < 0.5 - 2*A - y2
            and all(x >= y1 for x in residual)
        )
    return w


def primitive(l: float, r: float) -> float:
    # integral_l^r du/(u(1-u))
    return math.log(r / (1 - r)) - math.log(l / (1 - l))


# Dense endpoint-avoiding grid checks.
for kappa, sigma in [(A, 1 / 3), (B, G)]:
    for i in range(1, 900):
        u = 0.001 + i * 0.00045
        for j in range(i + 1, 1000, 17):
            v = 0.001 + j * 0.00045
            if u + v >= 0.999:
                continue
            # avoid exact boundaries in floating point
            if min(abs(u-kappa), abs(u-sigma), abs(v-sigma), abs(u+2*v-1)) < 1e-8:
                continue
            d = two_delta_semiprime_direct(u, v, kappa, sigma)
            f = two_delta_semiprime_formula(u, v, kappa, sigma)
            assert d == f, (kappa, sigma, u, v, d, f)

for i in range(1, 800):
    u = 0.001 + i * 0.00055
    if min(abs(u-A), abs(u-B), abs(u-G), abs(u-1/3)) < 1e-8:
        continue
    assert combined_prime(u) == c_of_u(u), (u, combined_prime(u), c_of_u(u))
    assert li_final_prime_term_weight(u) == c_of_u(u), (u, li_final_prime_term_weight(u), c_of_u(u))
    for j in range(i + 1, 900, 13):
        v = 0.001 + j * 0.00055
        if u + v >= 0.999:
            continue
        if abs(u + 2*v - 1) < 1e-8:
            continue
        got = combined_semiprime(u, v)
        want = expected_combined_semiprime_formula(u, v)
        assert got == want, (u, v, got, want)
        got_li = li_final_semiprime_term_weight(u, v)
        assert got_li == want, (u, v, got_li, want)

# Full-certificate hostile check on squarefree Omega>=3 configurations.
rng = random.Random(390828)
max_high_weight = -10**9
min_high_weight = 10**9
worst_max = None
worst_min = None
checked_high = 0
positive_high = 0
negative_high = 0
zero_high = 0
for k in range(3, 7):
    for _ in range(50000):
        # Generate ordered exponent cells broadly across (0,1), then keep product<N.
        xs = sorted(rng.uniform(0.003, 0.37) for _ in range(k))
        if sum(xs) >= 0.995 or min(xs[i+1]-xs[i] for i in range(k-1)) < 1e-6:
            continue
        wt = li_final_squarefree_weight(tuple(xs))
        checked_high += 1
        if wt > max_high_weight:
            max_high_weight, worst_max = wt, tuple(xs)
        if wt < min_high_weight:
            min_high_weight, worst_min = wt, tuple(xs)
        positive_high += int(wt > 0)
        negative_high += int(wt < 0)
        zero_high += int(wt == 0)

# Sanity check that the full evaluator reproduces the P/P2 formulas too.
for i in range(1, 600):
    u = 0.002 + i*0.0007
    if u < 0.99:
        assert li_final_squarefree_weight((u,)) == c_of_u(u)
    for j in range(i+1, 700, 19):
        v = 0.002 + j*0.0007
        if u+v >= 0.995:
            continue
        assert li_final_squarefree_weight((u,v)) == expected_combined_semiprime_formula(u,v)

# Heuristic ratio integral from the usual fixed-power least-factor model.
I_unweighted = primitive(A, 0.5)
I_weighted = (
    primitive(A, B)
    + 2 * primitive(B, G)
    + 3 * primitive(G, 1 / 3)
    + 4 * primitive(1 / 3, 0.5)
)

print(f"a={A:.12f}")
print(f"b={B:.12f}")
print(f"g={G:.12f}")
print("grid checks: PASS")
print(f"Omega>=3 full-certificate samples checked = {checked_high}")
print(f"sampled Omega>=3 coefficient range         = [{min_high_weight}, {max_high_weight}]")
print(f"positive/zero/negative samples             = {positive_high}/{zero_high}/{negative_high}")
print(f"sample attaining max                       = {worst_max}")
print(f"sample attaining min                       = {worst_min}")
print(f"unweighted semiprime/prime heuristic integral = {I_unweighted:.12f}")
print(f"weighted semiprime/prime heuristic integral   = {I_weighted:.12f}")
print(f"if D_11 ~ 2 M, weighted semiprime heuristic constant ~ {2*I_weighted:.12f} M")
print("published Li lower-certificate constant = 7.8912 M")
