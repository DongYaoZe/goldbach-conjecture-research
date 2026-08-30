from __future__ import annotations

from fractions import Fraction as F
from math import gcd


def factor(n: int):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mu(n: int) -> int:
    if n == 1:
        return 1
    fs = factor(n)
    if any(e > 1 for e in fs.values()):
        return 0
    return -1 if len(fs) % 2 else 1


def add(*vecs):
    keys = set().union(*(v.keys() for v in vecs))
    out = {k: sum((v.get(k, F(0)) for v in vecs), F(0)) for k in keys}
    return {k: v for k, v in out.items() if v}


def scale(v, q):
    q = F(q)
    return {k: q * x for k, x in v.items()}


def V(**kw):
    return {k: F(v) for k, v in kw.items()}


# Variables are original scales A, M, S, N0, g, c.
# Wright mapping after opening kappa=m=rs and extracting
# g=(a,r), c=(a/g,s), d=gc, followed by Poisson in b:
#   amplitude H = A M /(g c N0)
#   inverse length X = A/(g c)
#   variable denominator Rr = M/(S g)
#   fixed denominator s1 = S/c
#   theta = N0/(gc)
A = V(A=1)
M = V(M=1)
S = V(S=1)
N0 = V(N0=1)
g = V(g=1)
c = V(c=1)
H = add(A, M, scale(g, -1), scale(c, -1), scale(N0, -1))
X = add(A, scale(g, -1), scale(c, -1))
Rr = add(M, scale(S, -1), scale(g, -1))
s1 = add(S, scale(c, -1))
theta = add(N0, scale(g, -1), scale(c, -1))

# Poisson prefactor H^-1 and coefficient norms H^1/2 X^1/2 Rr^1/2.
pref_norm = add(scale(H, -F(1, 2)), scale(X, F(1, 2)), scale(Rr, F(1, 2)))
# Wright common factor (A_th M_th N_th)^1/2 R^1/4 conductor^1/4.
# conductor theta*H/(X*Rr)=s1 exactly.
cond = add(theta, H, scale(X, -1), scale(Rr, -1))
assert cond == s1, (cond, s1)
common = add(pref_norm, scale(H, F(1, 2)), scale(X, F(1, 2)), scale(Rr, F(1, 2)), scale(s1, F(1, 4)), scale(cond, F(1, 4)))

# Five bracket terms from Wright Theorem 2.1, with theorem N variable = Rr,
# M variable = X, amplitude = H, fixed R=s1.
brackets = [
    scale(Rr, -F(1, 8)),
    add(scale(s1, F(1, 8)), scale(Rr, F(1, 8)), scale(X, -F(1, 4))),
    add(scale(X, F(1, 10)), scale(s1, -F(3, 20)), scale(H, -F(1, 20)), scale(Rr, -F(3, 20))),
    add(scale(Rr, F(3, 20)), scale(H, -F(3, 20)), scale(X, -F(1, 5))),
    add(scale(Rr, F(3, 8)), scale(X, -F(1, 2))),
]
terms = [add(common, b) for b in brackets]
expected = [
    V(A=1, M=F(7, 8), S=-F(3, 8), g=-F(15, 8), c=-F(3, 2)),
    V(A=F(3, 4), M=F(9, 8), S=-F(1, 2), g=-F(15, 8), c=-F(11, 8)),
    V(N0=F(1, 20), A=F(21, 20), M=F(4, 5), S=-F(1, 2), g=-F(19, 10), c=-F(7, 5)),
    V(N0=F(3, 20), A=F(13, 20), M=1, S=-F(13, 20), g=-F(9, 5), c=-F(23, 20)),
    V(A=F(1, 2), M=F(11, 8), S=-F(7, 8), g=-F(15, 8), c=-1),
]
for got, want in zip(terms, expected):
    keys = set(got) | set(want)
    assert all(got.get(k, F(0)) == want.get(k, F(0)) for k in keys), (got, want)

# Primitive d=1 exponent ledger in alpha,beta,sigma.
fixed_sigma = [
    (F(1), F(7, 8), -F(3, 8), F(0)),
    (F(3, 4), F(9, 8), -F(1, 2), F(0)),
    (F(21, 20), F(4, 5), -F(1, 2), F(1, 20)),
    (F(13, 20), F(1), -F(13, 20), F(3, 20)),
    (F(1, 2), F(11, 8), -F(7, 8), F(0)),
]
# Restoring S individual fixed-s applications by triangle adds +sigma.
family_sigma = [x[2] + 1 for x in fixed_sigma]
assert family_sigma == [F(5, 8), F(1, 2), F(1, 2), F(7, 20), F(1, 8)]

# At alpha=1/2 and sigma=0, Wright's best fixed-factor orientation is first
# limited by term 4: beta<21/40, still short of BC 10/19.
alpha = F(1, 2)
boundaries = []
for ca, cb, cs, const in fixed_sigma:
    boundaries.append((F(1) - const - ca * alpha) / cb)
assert min(boundaries) == F(21, 40), boundaries
assert F(21, 40) < F(10, 19)

# Exact comparison at the hostile-certified BC wall alpha=1/2, beta=10/19.
beta_bc = F(10, 19)
wall_values = [const + ca * alpha + cb * beta_bc for ca, cb, cs, const in fixed_sigma]
assert wall_values == [F(73, 76), F(147, 152), F(757, 760), F(761, 760), F(37, 38)]
# Only term 4 is above 1. With no family penalty it is repaired once sigma>1/494.
assert (wall_values[3] - 1) / F(13, 20) == F(1, 494)
# A hypothetical L2-sized variable-R family penalty S^(1/2) would leave
# term 4 coefficient -13/20+1/2=-3/20, requiring sigma>1/114.
assert (wall_values[3] - 1) / F(3, 20) == F(1, 114)
# The actual separate-Wright triangle penalty is S^1, leaving +7/20: no sigma helps.
assert -F(13, 20) + 1 == F(7, 20)
# The fixed-s application is legal near these tiny sigma values under M_th << N_th^2:
# alpha <= 2(beta-sigma).
assert alpha < 2 * (beta_bc - F(1, 494))

# Optimistic direct signed-Mobius reciprocal average in s using Deng's theorem.
# After reciprocity and restoring a,r,h, its two N-exponents are
# beta+alpha/2 and beta+6alpha/5-sigma/5. Optimizing sigma<=beta gives
# beta+6alpha/5-beta/5=4beta/5+6alpha/5. At alpha=1/2 and beta=10/19
# this is already >1, so it cannot enter the H5 exterior even before gcd losses.
deng2_at_bc = F(4, 5) * beta_bc + F(6, 5) * alpha
assert deng2_at_bc == F(97, 95) and deng2_at_bc > 1

# Exact two-stage gcd/sign decomposition on squarefree a,r,s.
count = 0
for a in range(1, 61):
    if mu(a) == 0:
        continue
    for r in range(1, 61):
        if mu(r) == 0:
            continue
        for s in range(1, 61):
            if mu(s) == 0:
                continue
            gg = gcd(a, r)
            ap, rp = a // gg, r // gg
            cc = gcd(ap, s)
            a1, s1i = ap // cc, s // cc
            d = gg * cc
            assert d == gcd(a, r * s)
            assert gcd(a1, rp * s1i) == 1
            assert mu(a) * mu(r) * mu(s) == mu(a1) * mu(rp) * mu(s1i)
            # Check additive equation normalization on a few b,f choices.
            for b in (1, 2, 5):
                for f in (1, 3):
                    NN = a * b + r * s * f
                    assert NN % d == 0
                    assert NN // d == a1 * b + rp * s1i * f
            count += 1

# Restricted convolution recombination: for dyadic integer interval [S0,2S0),
# sum_s mu(s) mu(m/s) exactly equals a single restricted-kappa coefficient.
recomb = 0
for S0 in (2, 3, 5, 8, 13):
    for m in range(1, 301):
        lhs = 0
        for s in range(S0, 2 * S0):
            if m % s == 0:
                lhs += mu(s) * mu(m // s)
        # same coefficient obtained by enumerating factorizations m=r*s
        rhs = sum(mu(s) * mu(r) for s in range(S0, 2 * S0) for r in range(1, m + 1) if r * s == m)
        assert lhs == rhs
        # trivial divisor bound, enough to show no automatic S power gain in L2
        tau = 1
        for e in factor(m).values():
            tau *= e + 1
        assert abs(lhs) <= tau
        recomb += 1

print(f"G336 exact gcd/sign decomposition: PASS ({count} squarefree triples)")
print("Wright conductor identity theta*H/(X*Rr)=s1: PASS")
print("Wright five-term fixed-s ledger: PASS")
print("Full fixed-s family restoration adds sigma coefficients:", family_sigma)
print("At alpha=1/2, fixed-s Wright R=1 wall = 21/40 < BC wall 10/19: PASS")
print("At BC wall, free fixed-s repair threshold sigma=1/494; hypothetical L2-family threshold sigma=1/114: PASS")
print("Optimistic direct Deng signed-s exponent at BC wall = 97/95 > 1: PASS")
print(f"Restricted signed convolution recombination: PASS ({recomb} cells)")
