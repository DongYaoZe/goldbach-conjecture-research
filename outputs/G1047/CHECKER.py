from fractions import Fraction
from math import gcd, lcm, pi, cos, sin, log


def mobius(n: int) -> int:
    m = n
    mu = 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            mu = -mu
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        mu = -mu
    return mu


def inv(a: int, q: int) -> int:
    return pow(a % q, -1, q)


def expq(a: int, q: int) -> complex:
    t = 2.0 * pi * (a % q) / q
    return complex(cos(t), sin(t))


# 1. Exact M2 exponent ledger.
beta_lo = Fraction(4, 7)
beta_hi = Fraction(7, 12)
h_lo = 2 * beta_lo - 1
h_hi = 2 * beta_hi - 1
kor_margin_hi = 1 - Fraction(3, 2) * beta_hi
assert h_lo == Fraction(1, 7)
assert h_hi == Fraction(1, 6)
assert kor_margin_hi == Fraction(1, 8)
print("M2 H exponent range:", h_lo, "to", h_hi)
print("Korolev epsilon=1/4 worst length margin exponent:", kor_margin_hi)


# 2. Complete cross-Parseval collision is level diagonal on legal squarefree levels.
#    If D1=g*a, D2=g*b with pairwise coprime a,b,g, a collision
#    b*h/p1 == a*h'/p1' (mod lcm) and all physical variables are units
#    forces a=b=1. Brute-force several legal examples.
levels = [35, 55, 77, 91]
hs = [2, 3, 4]
ps = [11, 13, 17]
checked_pairs = 0
for D1 in levels:
    for D2 in levels:
        if D1 == D2:
            continue
        g = gcd(D1, D2)
        a = D1 // g
        b = D2 // g
        M = lcm(D1, D2)
        # only examples satisfying the squarefree coprime decomposition used in G991
        if gcd(a, b) != 1 or gcd(a, g) != 1 or gcd(b, g) != 1:
            continue
        for h in hs:
            for hp in hs:
                for p in ps:
                    for pp in ps:
                        if gcd(h * p, D1) != 1 or gcd(hp * pp, D2) != 1:
                            continue
                        # Pull each additive character to M using its own-level inverse.
                        # No inverse modulo M is required (or generally available).
                        lhs = (b * h * inv(p, D1)) % M
                        rhs = (a * hp * inv(pp, D2)) % M
                        assert lhs != rhs, (D1, D2, h, hp, p, pp)
        checked_pairs += 1
assert checked_pairs > 0
print("Distinct-level complete cross-Parseval collisions absent in", checked_pairs, "level pairs")


# 3. Vector norm identity: global p2 Cauchy creates the signed r1,r2 Gram exactly.
#    Use a tiny legal toy packet and compare ||sum mu(r)F_r||_2^2 with the expanded Gram.
N = 19
s = 1
r_levels = [35, 55, 77]
p2s = [11, 13, 17]
hp1 = [(2, 11), (3, 13)]
F = {}
for r in r_levels:
    c = (N * inv(s, r)) % r
    vals = []
    for p2 in p2s:
        if gcd(p2, r) != 1:
            vals.append(0j)
            continue
        z = 0j
        for h, p1 in hp1:
            if gcd(h * p1, r) != 1:
                continue
            z += expq(c * h * inv((p1 * p2) % r, r), r)
        vals.append(z)
    F[r] = vals

vec = [sum(mobius(r) * F[r][j] for r in r_levels) for j in range(len(p2s))]
norm2 = sum(abs(z) ** 2 for z in vec)
gram = 0j
for r1 in r_levels:
    for r2 in r_levels:
        k = sum(F[r1][j] * F[r2][j].conjugate() for j in range(len(p2s)))
        gram += mobius(r1) * mobius(r2) * k
assert abs(norm2 - gram.real) < 1e-9 and abs(gram.imag) < 1e-9
print("Signed vector norm = expanded cross-level Gram, error", abs(norm2 - gram.real))


# 4. Generic arbitrary Hilbert coefficient extension is false in principle.
#    On one fixed scalar coordinate e, choose g_r = mu(r) * conjugate(reciprocal phase).
#    Then mu(r) g_r phase = mu(r)^2, so all oscillation is erased exactly.
q = 1009 * 1013
start, stop = 20000, 40000
count = 0
sumv = 0j
a_num = 7
for r in range(start, stop):
    mu = mobius(r)
    if mu == 0 or gcd(r, q) != 1:
        continue
    phase = expq(a_num * inv(r, q), q)
    g_r = mu * phase.conjugate()
    sumv += mu * g_r * phase
    count += 1
assert abs(sumv.real - count) < 1e-8 and abs(sumv.imag) < 1e-8
assert count > (stop - start) // 2
print("Adversarial bounded Hilbert/scalar coefficient removes all phase: mass", count,
      "out of", stop - start)
print("G1047 CHECK PASS")
