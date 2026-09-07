from fractions import Fraction

def exponents(beta):
    return [-Fraction(1,16), Fraction(1,16)-beta/Fraction(4), beta/Fraction(20), Fraction(3,20)-Fraction(7,20)*beta, Fraction(3,16)-beta/Fraction(2)]
lo,hi=Fraction(9,16),Fraction(7,12)
for b in (lo,(lo+hi)/2,hi):
    assert max(exponents(b))==b/Fraction(20), (b,exponents(b))
assert Fraction(1,2)+Fraction(21,20)*lo == Fraction(349,320)
print('U55 orientation checks passed')
