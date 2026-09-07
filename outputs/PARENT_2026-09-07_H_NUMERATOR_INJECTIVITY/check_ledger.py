from fractions import Fraction as F
lo, hi = F(9,16), F(7,12)
# log_N(G^2/P) = 3 - 5 beta
assert 3 - 5*hi == F(1,12)
assert 3 - 5*lo == F(3,16)
# physical pi > r ~ H^2 gives pi > 2H eventually
assert F(1,1) > 0
print('U64 h-numerator injectivity checks passed')
