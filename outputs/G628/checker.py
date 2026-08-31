from fractions import Fraction as F
from math import gcd

# Exact equality exponent checks at the two open-strip endpoints.
for beta in (F(9,16), F(7,12)):
    H = beta - F(1,2)
    R = 2*beta - 1
    G = F(3,2) - 2*beta
    assert R == 2*H
    assert R + G == F(1,2)
    assert H + R + G == beta
    assert G > R
    assert F(1,2) > H
    # N/(Q0*P) = N^{-H}; multiplying by h of length N^H is critical O(1).
    assert 1 - F(1,2) - beta == -H
print('PASS equality identities and fixed-power scale separations')

# h-fibre uniqueness: q1*h2-q2*h1=c has differences (q1*t,q2*t).
# If the h-box width is < min(q1,q2), there is at most one solution.
def max_box_multiplicity(q1, q2, H):
    assert gcd(q1,q2) == 1
    counts = {}
    for h1 in range(-H,H+1):
        for h2 in range(-H,H+1):
            c = q1*h2-q2*h1
            counts[c] = counts.get(c,0)+1
    return max(counts.values())
for q1,q2,H in [(119,209,20),(221,253,30),(437,899,40)]:
    assert 2*H < min(q1,q2)
    assert max_box_multiplicity(q1,q2,H) == 1
print('PASS h-fibre uniqueness on exact toy boxes')

# Prime-residual zero-shift toy rigidity under p > H*r_max.
Hs = 4
rs = [5,7]
ps = [29,31]
seen = {}
for h in range(1,Hs+1):
    for r in rs:
        for p in ps:
            v = h*r*p
            seen.setdefault(v,[]).append((h,r,p))
assert all(len(v)==1 for v in seen.values())
print('PASS zero-shift literal-diagonal toy rigidity')

# Log ledger: raw L^-4 energy -> L^-2 after sqrt -> L^-1 after the compulsory +L lift.
raw_energy_exp = -4
linear_pre_lift = F(raw_energy_exp,2)
linear_post_lift = linear_pre_lift + 1
assert linear_post_lift == -1
# Any additional energy L^-delta gives linear L^(-1-delta/2).
print('PASS log ledger: raw -4 -> sqrt -2 -> Route125 lift -1')
print('ALL G628 DIAGNOSTICS PASS')

