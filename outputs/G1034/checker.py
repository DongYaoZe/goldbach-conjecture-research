#!/usr/bin/env python3
from fractions import Fraction
from math import gcd, pi, log


def is_prime(n):
    if n < 2:
        return False
    p = 2
    while p * p <= n:
        if n % p == 0:
            return n == p
        p += 1
    return True

# 1. Prime-residual reopened zero-shift diagonalization under the exact size guardrails.
H = 3
rs = [11, 13, 17]
ps = [107, 109, 113]
assert min(rs) > H
assert min(ps) > H * max(rs)
zero_shift_checks = 0
for h1 in range(1, H + 1):
    for h2 in range(1, H + 1):
        for r1 in rs:
            for r2 in rs:
                for p1 in ps:
                    for p2 in ps:
                        if h2 * r1 * p1 == h1 * r2 * p2:
                            assert (h1, r1, p1) == (h2, r2, p2)
                        zero_shift_checks += 1

# 2. Exact local-density ratio and finite quotient-resonance transform.
primes = [3, 5, 7, 11, 13]
local_ratio_checks = 0
for p in primes:
    m0 = Fraction(p * p, p * p - 1)
    m1 = Fraction(p, p - 1)
    assert m1 / m0 == Fraction(p + 1, p)
    local_ratio_checks += 1

# Sample bounded quotient layers and arbitrary signed rational shell masses.
cs = [1, 3, 5, 15]
X = {1: Fraction(7, 5), 3: Fraction(-2, 7), 5: Fraction(11, 13), 15: Fraction(-5, 9)}
alpha = Fraction(17, 11)

def rad_odd(c):
    r = 1
    for p in primes:
        if c % p == 0:
            r *= p
    return r

def divisors(n):
    out = []
    for d in range(1, n + 1):
        if n % d == 0:
            out.append(d)
    return out

def A(c):
    prod = Fraction(1, 1)
    for p in primes:
        if c % p == 0:
            prod *= Fraction(p + 1, p)
    return alpha * prod

direct = sum((A(c) - 1) * X[c] for c in cs)
Ds = sorted({d for c in cs for d in divisors(rad_odd(c))})
M = {d: sum(X[c] for c in cs if c % d == 0) for d in Ds}
resonant = (alpha - 1) * M[1] + alpha * sum(M[d] / d for d in Ds if d > 1)
assert direct == resonant
resonance_transform_checks = len(cs) + len(Ds)

# 3. Exact U1 scale identities used by the central-dual and Stage-A fixed-scale reductions.
scale_checks = 0
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    # Store only exponents of N.
    q0 = Fraction(1,2)
    P = beta
    Hexp = beta - q0
    R = 2 * Hexp
    G = q0 - R
    assert Hexp + R + G == P       # H R G = P
    assert 2 * R + 2 * G == 1      # R^2 G^2 = N
    assert Hexp + q0 == P           # H Q0 = P
    scale_checks += 3

# 4. G983 bare-profile primitive rank-one constant algebra.
# If the one-sided bare Mellin residue is -i log(2)/(2*pi*e*d),
# primitive restoration multiplies |.|^2 by sum mu(d)/d^2 = 1/zeta(2)=6/pi^2.
e = 1
rank_one_expected = Fraction(3, 2) * (log(2) ** 2) / (pi ** 4 * e * e)
rank_one_from_factors = (log(2) ** 2) / (4 * pi ** 2 * e * e) * (6 / pi ** 2)
assert abs(float(rank_one_expected) - rank_one_from_factors) < 1e-15

print('G1034 HOSTILE DIAGNOSTICS PASS')
print('zero_shift_cases', zero_shift_checks)
print('local_ratio_checks', local_ratio_checks)
print('resonance_transform_checks', resonance_transform_checks)
print('scale_identity_checks', scale_checks)
print('bare_rank_one_constant', float(rank_one_expected))
print('finite checks are diagnostic only')
