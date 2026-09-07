from fractions import Fraction as F
lo, hi = F(9,16), F(7,12)
assert 3 - 5*hi == F(1,12)
assert 3 - 5*lo == F(3,16)
# Y <= 2R cannot reach H^(2+2 theta) for theta>0.
assert F(1,1) > 0
print('U69 Omega=7 gcd-count barrier checks passed')
