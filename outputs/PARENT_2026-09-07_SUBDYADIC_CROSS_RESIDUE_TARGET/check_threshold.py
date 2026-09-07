from fractions import Fraction

def rho_low(b): return (20*b-11)/(40*(2*b-1))
def rho_high(b): return (b-Fraction(9,16))/(2*b-1)
lo,mid,hi=Fraction(9,16),Fraction(23,40),Fraction(7,12)
assert rho_low(lo)==Fraction(1,20)
assert rho_low(mid)==Fraction(1,12)
assert rho_high(mid)==Fraction(1,12)
assert rho_high(hi)==Fraction(1,8)
# sigma=1/2 gives a strict power saving at both endpoints.
assert Fraction(1,2)*(2*lo-1) > (Fraction(1,2)*lo+Fraction(29,40)-1)
assert Fraction(1,2)*(2*hi-1) > (hi+Fraction(7,16)-1)
print('U57 threshold checks passed')
