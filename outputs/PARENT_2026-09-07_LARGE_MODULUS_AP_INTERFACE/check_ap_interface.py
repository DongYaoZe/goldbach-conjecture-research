from fractions import Fraction
lo,hi=Fraction(9,16),Fraction(7,12)
assert Fraction(1,2)/hi == Fraction(6,7)
assert Fraction(1,2)/lo == Fraction(8,9)
assert Fraction(3)-4*hi == Fraction(2,3)
assert Fraction(3)-4*lo == Fraction(3,4)
assert (Fraction(3)-4*hi)/hi > Fraction(17,32)
print('LARGE_MODULUS_AP_INTERFACE_PASS')
print('physical q exponent in P: (6/7,8/9); C_eff exponent >= (8/7,4/3)')
