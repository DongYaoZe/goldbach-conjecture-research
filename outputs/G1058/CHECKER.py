from fractions import Fraction
import cmath
import math

# G1058 diagnostics only.  No finite computation proves an asymptotic claim.

# 1. Restoration power ledger for the new cross-level zero-mode/rank-one term.
for eta in (Fraction(1, 7), Fraction(1, 6)):
    energy_ratio = 2 * eta - 2      # H^2 / Q^2
    linear_ratio = eta - 1          # square root of energy ratio
    assert energy_ratio < 0
    assert linear_ratio < 0
    print(f"eta={eta}: rank/critical energy = Q^({energy_ratio}), linear = Q^({linear_ratio})")

# 2. Finite common-lcm cross-Parseval / punctured-frame centering check.
D1, D2 = 15, 21
g = math.gcd(D1, D2)
a, b = D1 // g, D2 // g
M = math.lcm(D1, D2)
hs = [1, 2, 4]
p1s = [11, 13, 17]
p2s = [19, 23, 29]
weights = [1.0, 0.5, -0.25]

assert all(math.gcd(h, D1) == 1 and math.gcd(h, D2) == 1 for h in hs)
assert all(math.gcd(p, M) == 1 for p in p1s + p2s)

def inv(x, m):
    return pow(x, -1, m)

def eM(t):
    return cmath.exp(2j * math.pi * (t % M) / M)

def A(mult, x):
    return sum(eM(mult * h * inv(p, M) * x) for h in hs for p in p1s)

full = sum(A(b, x) * A(a, x).conjugate() for x in range(M))
assert abs(full) < 1e-8

sample = sum(
    w * A(b, inv(p, M)) * A(a, inv(p, M)).conjugate()
    for p, w in zip(p2s, weights)
)
W = sum(weights)
point_weight = {inv(p, M): w for p, w in zip(p2s, weights)}
centered = 0j
for x in range(1, M):
    nu = point_weight.get(x, 0.0) - W / (M - 1)
    centered += nu * A(b, x) * A(a, x).conjugate()
rank = -W / (M - 1) * A(b, 0) * A(a, 0).conjugate()
assert abs(sample - (centered + rank)) < 1e-8
print("finite punctured-centering identity: PASS")

# 3. Frequency gcd localization: any common divisor with M lies in shared g.
for h in hs:
    for p in p1s:
        for hh in hs:
            for pp in p1s:
                k = (b * h * inv(p, M) - a * hh * inv(pp, M)) % M
                assert math.gcd(k, M) <= g
                assert g % math.gcd(k, M) == 0
print("cross-frequency gcd localization: PASS")

# 4. Crude reciprocal-lcm summation sanity on dyadic integer blocks.
for X in (20, 40, 80):
    vals = range(X, 2 * X + 1)
    lhs = sum(1 / math.lcm(m, n) for m in vals for n in vals)
    # The proof uses O(log X); this loose numerical majorant is diagnostic only.
    assert lhs < 20 * (1 + math.log(2 * X))
print("reciprocal-lcm dyadic sanity: PASS")
print("G1058_CHECKER_PASS")
