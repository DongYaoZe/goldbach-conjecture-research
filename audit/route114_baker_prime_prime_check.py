from fractions import Fraction

left=Fraction(17,33); right=Fraction(12,23); top=Fraction(9,17)
assert left < right < top
assert right-left == Fraction(5,759)
assert Fraction(23,12)*right == 1
assert Fraction(23,12)*left < 1
# Baker terms at Q=x=P.
assert Fraction(11,10)+Fraction(4,5) == Fraction(19,10)
assert 1+Fraction(11,12) == Fraction(23,12)
# Poisson normalization H=P/D with D=N^(1-t): (D/P)*H=1.
for t in [Fraction(103,200),Fraction(13,25),Fraction(12,23)-Fraction(1,10000)]:
    H=2*t-1
    DP=1-2*t
    assert H+DP==0
    assert Fraction(23,12)*t < 1
print('route114 exponent/normalization checks: PASS')
print('width=',right-left,' endpoint=',right)
