from fractions import Fraction
from math import factorial

# Exact rational checks supporting G899.  This is diagnostic/supporting arithmetic;
# the symbolic inequalities are written in RESULT.md.

# log(3) < 11/10 because exp(11/10) exceeds its degree-5 Taylor partial sum,
# and that partial sum already exceeds 3.
x = Fraction(11, 10)
taylor5 = sum(x**k / factorial(k) for k in range(6))
assert taylor5 > 3

# Optimistic second-stage level R=2/3.
R = Fraction(2, 3)
# At the worst active corner s=t=1/9, u2 <= 4.
s0 = Fraction(1, 9)
t0 = Fraction(1, 9)
u2_corner = (R - s0 - t0) / t0
assert u2_corner == 4

# Ratio inequality used in the derivative proof:
# 3 D2 - 4(D1-t) = t-s >= 0 when D1=(1-s)/2, D2=2/3-s-t.
# Check the exact identity on symbolic affine coefficients by comparing constants.
# 3*(2/3-s-t) - 4*((1-s)/2-t) = t-s.
assert 3*R - 2 == 0

# Rigorous minimum extra global saving needed to reach a=1.751.
a0 = Fraction(1751, 1000)
a_minus = Fraction(17510558011, 10_000_000_000)
# Delta <= 75 log(3)/19 < 165/38.
delta_upper = Fraction(165, 38)
slope_lower = (4*a0 - delta_upper) / (a_minus - 1)
needed_saving_lower = slope_lower * (a_minus - a0)
assert slope_lower == Fraction(17440000000, 4920710421)
assert needed_saving_lower == Fraction(6402442, 32373094875)

print(f"Taylor_5(exp(11/10)) = {taylor5} = {float(taylor5):.15f} > 3")
print(f"worst-corner u2 = {u2_corner}")
print(f"slope lower bound = {slope_lower} = {float(slope_lower):.15f}")
print(f"required extra saving > {needed_saving_lower} = {float(needed_saving_lower):.15e}")
