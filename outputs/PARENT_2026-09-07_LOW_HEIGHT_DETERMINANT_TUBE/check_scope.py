from fractions import Fraction
for alpha in [Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(9,10)]:
    assert (1-alpha)/2 > 0
print('LOW_HEIGHT_DETERMINANT_SCOPE_PASS')
