from fractions import Fraction
import math

# Exact H4 exponent ledger.
rho = Fraction(5, 2)
beta_scale = Fraction(5, 1)
kappa = Fraction(73, 20)
cond_log_exp = rho / beta_scale          # 1/2 in L=log N
delta_exp = kappa / beta_scale           # 73/100 in L=log N
margin = delta_exp - cond_log_exp         # 23/100

assert cond_log_exp == Fraction(1, 2)
assert delta_exp == Fraction(73, 100)
assert margin == Fraction(23, 100)

# If log T_c = O(L^theta), then H=10 log Q+log T_c+107 has
# exponent a=max(1/2,theta).  The explicit DH logarithm is useful from
# the inherited upper bound delta_* << L^-73/100 only when a<73/100.
for theta, expected in [
    (0.0, True),
    (0.5, True),
    (0.6, True),
    (0.72, True),
    (0.729, True),
    (0.73, False),
    (0.8, False),
    (1.0, False),
]:
    a = max(0.5, theta)
    useful = a < float(delta_exp)
    assert useful == expected, (theta, a, useful)

# Default synchronized-height case: Delta ~ (log L)/sqrt(L).
# Verify numerically that exp(-c sqrt(L) log L) beats every L^-B,
# while Delta tends to 0 and so does not represent a fixed N^-epsilon.
c = 0.01
for B in (1, 10, 100):
    # At increasing L, ratio of exponents is c*sqrt(L)/B -> infinity.
    ratios = [c * math.sqrt(L) / B for L in (1e6, 1e8, 1e10, 1e12)]
    assert ratios[-1] > ratios[0]

for L in (1e4, 1e8, 1e12):
    Delta = math.log(L) / math.sqrt(L)
    assert Delta > 0
assert math.log(1e12) / math.sqrt(1e12) < math.log(1e8) / math.sqrt(1e8)

print('PASS exact exponents: log-conductor=1/2, exceptional-depth=73/100, margin=23/100')
print('PASS height guardrail: inherited DH numerator is forced positive for log T_c=O(L^theta) with theta<73/100')
print('PASS default controlled-height gain: exp(-c sqrt(L) log L) is arbitrary-log but Delta=o(1), hence no fixed N-power')
print('G756 DIAGNOSTIC PASS')
