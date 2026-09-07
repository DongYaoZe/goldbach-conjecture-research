from fractions import Fraction as F

beta_front = F(4,7)
assert F(9,16) < beta_front < F(7,12)

# Direct Irving theorem thresholds.
assert F(6,11) < F(9,16)
assert F(5,9) < F(9,16)

# Reciprocal Vaughan cutoff compatibility.
low = 4*beta_front - 2
high = F(1,4)
assert low == F(2,7)
assert low - high == F(1,28)
assert F(9,16) == (F(2) + F(1,4))/4

# k=2 first Type-II upper edge at beta=4/7.
upper = F(3,2) - 2*beta_front
assert upper == F(5,14)
assert low < upper

# Bettin--Chandee joint-h powers.
E1 = F(1,2) + F(19,20)*beta_front
E2 = F(7,16) + beta_front
assert E1 == F(73,70)
assert E2 == F(113,112)
assert E1 > 1 and E2 > 1
assert F(10,19) < F(9,16)

# Shen giant-factor exponent q^(3-4 beta).
assert 3 - 4*F(4,7) == F(5,7)
assert 3 - 4*F(7,12) == F(2,3)

# Pointwise reciprocal-prime recovery requirement at beta=4/7.
assert 2*beta_front - 1 == F(1,7)

print('beta_front=', beta_front)
print('Irving direct thresholds:', F(6,11), F(5,9))
print('reciprocal Vaughan Type-II lower at 4/7=', low)
print('reciprocal Vaughan Type-I upper=', high)
print('cutoff gap=', low-high)
print('reciprocal Vaughan compatibility frontier=', F(9,16))
print('BC powers at 4/7:', E1, E2)
print('Shen giant factor endpoint exponents:', F(5,7), F(2,3))
print('pointwise q-saving required at 4/7:', F(1,7))
print('Certified post-4/7 interval from audited interfaces: EMPTY')
print('G923 rational diagnostics: PASS')
