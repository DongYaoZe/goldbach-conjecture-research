from __future__ import annotations

import math
from fractions import Fraction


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
    if n <= 0:
        return 0
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def lam(n: int) -> float:
    f = factor(n)
    if len(f) != 1:
        return 0.0
    p = next(iter(f))
    return math.log(p)


def divisors(n: int):
    ds = [1]
    for p, e in factor(n).items():
        old = list(ds)
        ds = []
        pe = 1
        for _ in range(e + 1):
            ds.extend(d * pe for d in old)
            pe *= p
    return sorted(ds)


# 1. Independently check the integrated Lambda_tau*h_tau reindex identity
#    against a nontrivial physical profile F_m(z).
def F(m: int, z: float) -> float:
    return math.exp(-0.13 * z * z) * (1.0 + 0.01 * (m % 17)) + 0.03 * math.cos(0.7 * z)

max_err = 0.0
proj_cases = 0
for m in range(2, 401):
    lhs = 0.0
    for a in divisors(m):
        la = lam(a)
        if la == 0.0:
            continue
        b = m // a
        for r in divisors(b):
            lhs += la * mu(r) * F(m, math.log(m / (r * r)))
    rhs = 0.0
    for r in divisors(m):
        rhs += mu(r) * math.log(m / r) * F(m, math.log(m / (r * r)))
    err = abs(lhs - rhs)
    max_err = max(max_err, err)
    assert err < 2e-11, (m, lhs, rhs, err)
    proj_cases += 1


# 2. Exact target-gcd/affine endpoint identities and fixed-target determinant.
affine_cases = 0
reparam_cases = 0
for c in range(31, 161):
    for a in range(2, 14):
        if math.gcd(a, c) != 1:
            continue
        for k in range(2, 23):
            if math.gcd(a, k) != 1:
                continue
            for E in range(2, 50):
                if math.gcd(a, E) != 1 or math.gcd(E, c) != 1:
                    continue
                num = c - k * E
                if num <= 0 or num % a:
                    continue
                n = num // a
                if math.gcd(n, c) != 1:
                    continue
                # short linked shifts that keep both endpoints positive
                for r in range(1, 8):
                    Ep = E + a * r
                    np = n - k * r
                    if np <= 0:
                        break
                    assert k * Ep + a * np == c
                    assert Ep - E == a * r
                    assert np - n == -k * r
                    assert E * np - Ep * n == -c * r
                    affine_cases += 1

                    # unique k residue class mod a and j-reparametrization
                    invE = pow(E, -1, a)
                    kap = (c * invE) % a
                    assert k % a == kap
                    assert Ep % a == E % a
                    assert (kap * Ep - c) % a == 0
                    j = (k - kap) // a
                    qE = (c - kap * E) // a
                    qEp = (c - kap * Ep) // a
                    assert n == qE - E * j
                    assert np == qEp - Ep * j
                    assert Ep * qE - E * qEp == c * r
                    reparam_cases += 1


# 3. Scale ledger: K' T^2 is the trivial mean square and K' T the diagonal.
#    Use exact rationals to verify the algebraic formulas.
scale_cases = 0
for Y in [10_000, 24_000, 60_000]:
    for d in [1, 2, 3, 5]:
        for e in [1, 2, 3, 7]:
            if math.gcd(d, e) != 1:
                continue
            for K in [20, 30, 50]:
                # symbolic continuous lengths; exact divisibility is irrelevant
                Kp = Fraction(K, e)
                T = Fraction(Y, d * K)
                trivial = Kp * T * T
                diagonal = Kp * T
                assert trivial == Fraction(Y * Y, d * d * e * K)
                assert diagonal == Fraction(Y, d * e)
                assert trivial / diagonal == T
                scale_cases += 1


# 4. Harmonic target-state restoration is logarithmic rather than tau(c).
#    Numerically verify the elementary envelopes used in the write-up.
state_cases = 0
for c in range(2, 700):
    ds = divisors(c)
    s1 = sum(Fraction(1, d) for d in ds)
    assert s1 <= Fraction(1, 1) + Fraction.from_float(math.log(c) + 1e-12)
    nested = Fraction(0, 1)
    nested2 = Fraction(0, 1)
    for d in ds:
        for e in divisors(c // d):
            nested += Fraction(1, d * e)
            nested2 += Fraction(1, d * d * e)
    assert nested <= s1 * s1
    assert nested2 <= s1 * s1
    state_cases += 1

print(f"G647 integrated projector cases: {proj_cases}, maxerr={max_err:.3e}")
print(f"G647 linked affine/determinant cases: {affine_cases}")
print(f"G647 unique-residue two-point reparametrizations: {reparam_cases}")
print(f"G647 exact mean-square scale cases: {scale_cases}")
print(f"G647 harmonic state-restoration cases: {state_cases}")
print("G647 exact algebra/scale checks: PASS")
