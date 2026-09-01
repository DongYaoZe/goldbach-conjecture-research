from fractions import Fraction
from math import gcd, pi, sqrt
import cmath

# Diagnostic only: finite checks of the exact collision/Parseval lemma and scale exponents.

# M2 exponent ledger.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    h_exp = 2*beta - 1
    hp_exp = 3*beta - 1
    small_ratio_exp = 5*beta - 3
    assert h_exp > 0
    assert hp_exp < 1
    assert small_ratio_exp < 0

assert 5*Fraction(7,12) - 3 == Fraction(-1,12)
assert 5*Fraction(4,7) - 3 == Fraction(-1,7)
print("PASS M2 scale: HP=o(Q) and small-shell ratio <= Q^(-1/12) at upper edge")

# Korolev--Changa comparison: termwise use after Cauchy only halves its exponent,
# far below the H exponent throughout M2.
alpha_k = (29 - 5*sqrt(33))/8
kappa = alpha_k/20
assert kappa/2 < 1/7
print(f"PASS KC-after-Cauchy comparison: kappa/2={kappa/2:.12f} << 1/7")

# Finite composite-modulus test of injectivity (h,p) -> h * p^{-1} mod d.
d = 1729  # 7*13*19, squarefree
hs = [3, 4, 5]
ps = [29, 31, 37]
assert d > 8 * max(hs) * max(ps)
assert max(hs) < min(ps)
assert all(gcd(p, d) == 1 for p in ps)

z = {}
for h in hs:
    for p in ps:
        zz = (h * pow(p, -1, d)) % d
        assert zz not in z, (h, p, zz, z.get(zz))
        z[zz] = (h, p)
print(f"PASS injective frequency map on composite d={d}, pairs={len(z)}")

# Deterministic complex coefficients.
coeff = {}
for i, h in enumerate(hs):
    for j, p in enumerate(ps):
        coeff[(h,p)] = complex((i+1)/(j+2), (j+1)/(i+3))

def T(a):
    total = 0j
    for (h,p), c in coeff.items():
        zz = (h * pow(p, -1, d)) % d
        total += c * cmath.exp(2j*pi*a*zz/d)
    return total

parseval_lhs = sum(abs(T(a))**2 for a in range(d))
parseval_rhs = d * sum(abs(c)**2 for c in coeff.values())
rel = abs(parseval_lhs - parseval_rhs) / max(1.0, abs(parseval_rhs))
assert rel < 1e-11, rel
print(f"PASS full additive Parseval relerr={rel:.3e}")

# p2 inverse samples are distinct, so their second moment is bounded by the full residue moment.
p2s = [29, 31, 37]
samples = [(pow(p, -1, d)) % d for p in p2s]
assert len(set(samples)) == len(samples)
sample_m2 = sum(abs(T(a))**2 for a in samples)
assert sample_m2 <= parseval_lhs * (1 + 1e-12)

b2 = {29: 1+0.2j, 31: -0.3+0.7j, 37: 0.6-0.1j}
S = sum(b2[p] * T(pow(p, -1, d)) for p in p2s)
b2norm2 = sum(abs(v)**2 for v in b2.values())
assert abs(S)**2 <= b2norm2 * sample_m2 * (1 + 1e-12)
assert abs(S)**2 <= b2norm2 * parseval_rhs * (1 + 1e-11)
print("PASS one-sided Cauchy + injective inverse sampling + Parseval bound")

print("ALL_G825_DIAGNOSTICS_PASSED")
