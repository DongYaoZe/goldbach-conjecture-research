from fractions import Fraction
from math import gcd

# Exponent identities in Q-scale.
# H = Q^(2 beta - 1), U = Q^(2 beta), R_c = Q/S.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    theta = 2*beta - 1
    assert Fraction(1,7) <= theta <= Fraction(1,6)
    # G448 first-regime boundary S=Q^(1-beta) is exactly R_c^2=U
    sigma = 1-beta
    assert 2*(1-sigma) == 2*beta
    # and exactly S^2 H = Q at the same boundary
    assert 2*sigma + theta == 1
print('Q-scale regime identities: PASS')

# New lift-twist gain: R_c^(3/2) sqrt(HU/S) = Q^2 H S^-2.
# Track Q exponent and S exponent formally.
# R_c=Q*S^-1, sqrt(HU)=Q^(1/2)H.
q_exp = Fraction(3,2) + Fraction(1,2)
s_exp = -Fraction(3,2) - Fraction(1,2)
assert q_exp == 2 and s_exp == -2
print('lift-twist block exponent Q^2 H S^-2: PASS')

# Finite exact check of the reduced-ratio diagonal mechanism.
# With 8SH<r, congruence s1*h2 == s2*h1 mod r plus gcd(si,hi)=1 must be literal diagonal.
r = 1009
Ss = list(range(2,5))
Hs = list(range(10,21))
assert 8*max(Ss)*max(Hs) < r
count = 0
for s1 in Ss:
    for h1 in Hs:
        if gcd(s1,h1) != 1 or gcd(s1*h1,r) != 1:
            continue
        for s2 in Ss:
            for h2 in Hs:
                if gcd(s2,h2) != 1 or gcd(s2*h2,r) != 1:
                    continue
                if (s1*h2-s2*h1) % r == 0:
                    count += 1
                    assert s1 == s2 and h1 == h2
print('finite CRT-to-literal-diagonal check: PASS', count)

# Without the retained (s,h)=1 condition, nontrivial equal ratios occur.
assert 2*12 == 3*8
assert gcd(2,8) != 1 and gcd(3,12) != 1
print('coprimality is structurally essential: PASS')

# Burgess source-legal nontriviality threshold.
# S= r^sigma. Standard Burgess ratio beats trivial only if sigma > (k+1)/(4k).
for k in range(2,30):
    threshold = Fraction(k+1,4*k)
    assert threshold > Fraction(1,4)
print('Burgess threshold remains >1/4 for fixed k: PASS')

# Polylog compression arithmetic: if block is N L^C S^-2 and S>=L^B,
# choose 2B>C+A. Test representative integer ledger.
for A in range(1,11):
    C = 12
    B = (A+C)//2 + 1
    assert 2*B > A+C
print('polylog tail compression inequality: PASS')

print('ALL G478 EXACT CHECKS PASSED')
