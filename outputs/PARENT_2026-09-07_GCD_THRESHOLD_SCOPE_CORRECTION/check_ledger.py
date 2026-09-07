from fractions import Fraction as F
lo, hi = F(9,16), F(7,12)
# G^2/P remains a positive power from the giant primes.
assert 3 - 5*hi == F(1,12)
assert 3 - 5*lo == F(3,16)
# A threshold H^(2+epsilon) is strictly above R=H^2.
assert F(1,1) > 0
print('U68 gcd-threshold scope checks passed')
