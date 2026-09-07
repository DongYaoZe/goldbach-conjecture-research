from fractions import Fraction
import math

# Exact exponent ledger for G1055.
for k in range(2, 65):
    gamma = Fraction(1, 4*k)
    assert 1 - gamma >= Fraction(1, 2) + 3*gamma

    # Fouvry--Shparlinski after G926 reciprocity:
    # U = Q^(2 beta), skeleton-prime length x = Q/m,
    # and absolute summation over m <= T = Q^gamma.
    beta = Fraction(4, 7)  # smallest M2 beta, hence the most favorable exponent
    E1 = Fraction(13, 5)*beta + Fraction(3, 5) + Fraction(2, 5)*gamma
    E2 = Fraction(13, 6)*beta + Fraction(5, 6) + Fraction(1, 6)*gamma
    assert E1 > 2
    assert E2 > 2

# Even before the positive gamma-cost from summing the tail, the two F-S terms
# miss Q^2 by fixed powers throughout M2.
beta0 = Fraction(4, 7)
base1 = Fraction(13, 5)*beta0 + Fraction(3, 5)
base2 = Fraction(13, 6)*beta0 + Fraction(5, 6)
assert base1 - 2 == Fraction(3, 35)
assert base2 - 2 == Fraction(1, 14)

# Direct/original orientation: modulus r ~ Q, use one physical prime in F-S,
# restore the other physical prime trivially. Also strictly above Q^2.
orig1 = Fraction(13, 10) + Fraction(8, 5)*beta0
orig2 = Fraction(13, 12) + Fraction(11, 6)*beta0
assert orig1 == Fraction(31, 14)
assert orig2 == Fraction(179, 84)
assert orig1 > 2 and orig2 > 2

# Elementary squarefree-harmonic union bound used in the proof:
# sum_{n>=2} 1/n^2 <= 1/4 + integral_2^infty t^-2 dt = 3/4.
assert Fraction(1, 4) + Fraction(1, 2) == Fraction(3, 4)

# Dusart's displayed pi-bounds imply a positive dyadic-prime density for
# sufficiently large z. Numerical sanity check of the derived lower expression.
def dusart_dyadic_lower_ratio(z: float) -> float:
    # lower pi(2z) - upper pi(z), normalized by z/log z
    L = math.log(z)
    lower = 2*z/(math.log(2*z)-1.0)
    upper = z/(L-1.1)
    return (lower-upper) / (z/L)

for z in (1e6, 1e9, 1e20, 1e100):
    assert dusart_dyadic_lower_ratio(z) > 0.5

print('GIANT_SKELETON_EXPONENT_IDENTITY_PASS')
print('FS_RECIPROCITY_GAP_TERM1', base1 - 2)
print('FS_RECIPROCITY_GAP_TERM2', base2 - 2)
print('FS_DIRECT_EXPONENTS', orig1, orig2)
print('SQUAREFREE_HARMONIC_UNION_BOUND', Fraction(3, 4))
print('DUSART_DYADIC_LOWER_SANITY_PASS')
print('ALL_G1055_DIAGNOSTICS_PASSED')
