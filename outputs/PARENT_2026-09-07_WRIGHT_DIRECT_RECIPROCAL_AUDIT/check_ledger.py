from fractions import Fraction

# Exponents in N for Wright BCimprovement after
# M=Q=N^(1/2), N1=P=N^beta, A=H=N^(beta-1/2), R=1.
def exponents(beta):
    return [
        -beta/Fraction(8),
        (beta-Fraction(1))/Fraction(8),
        Fraction(3,40)-beta/Fraction(5),
        -Fraction(1,40),
        Fraction(3,8)*beta-Fraction(1,4),
    ]

lo, hi = Fraction(9,16), Fraction(7,12)
for b in (lo, hi):
    es = exponents(b)
    assert max(es) == -Fraction(1,40), (b, es)
# The only possible competitors are monotone affine terms; endpoints suffice.
for b in (lo, (lo+hi)/2, hi):
    assert max(exponents(b)) == -Fraction(1,40), (b, exponents(b))
# Rank-one post-H^{-1} exponent beta+1/2-1/40.
assert lo + Fraction(1,2) - Fraction(1,40) == Fraction(83,80)
# Nuclear-loss exponent beta+1/2+(beta-1/2)/2-1/40.
assert lo + Fraction(1,2) + (lo-Fraction(1,2))/2 - Fraction(1,40) == Fraction(171,160)
print('U54 ledger checks passed')
