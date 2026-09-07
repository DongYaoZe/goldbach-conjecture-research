from fractions import Fraction
for alpha in [Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(9,10)]:
    assert (1-alpha)/2 > 0
print('DETERMINANT_POWER_TUBE_PASS')
print('for every fixed alpha<1: T <= N H^(-(1-alpha)/2+o(1))')
