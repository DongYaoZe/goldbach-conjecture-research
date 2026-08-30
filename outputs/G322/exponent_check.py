from fractions import Fraction as F

# Dong--Robles--Zeindler Theorem 1.6 attached to Route124.
# After fixing a dyadic h-block U and summing it absolutely, the worst U=A/d block is
# N^(1/4) (A Y)^(5/6) d^(-23/12), up to N^eps log^O(1)N.
E124_A = -F(1,2) + F(5,4) + F(1,6) - F(1,12)
E124_Y = F(1,2) + F(1,3)
E124_d = -F(1,4) - F(5,4) - F(1,6) - F(1,3) + F(1,12)
assert E124_A == F(5,6)
assert E124_Y == F(5,6)
assert E124_d == -F(23,12)

# At A=N^(1/2), the new boundary is gamma=2/5.
assert F(1,4) + F(5,6)*(F(1,2)+F(2,5)) == 1
# Old Route124 BC boundary gamma=3-(11/2)alpha is strictly inside
# new gamma=9/10-alpha throughout alpha>=1/2 where the old region exists.
# Difference new-old = (9/2)alpha-21/10, positive at alpha=1/2 and increasing.
assert F(9,2)*F(1,2)-F(21,10) == F(3,20) > 0
# At the old root boundary gamma=1/4, the new exponent has power room 1/8.
assert F(1,4) + F(5,6)*(F(1,2)+F(1,4)) == F(7,8)

# Dong--Robles--Zeindler Theorem 1.6 attached to Route125 log-lift.
# Poisson prefactor (gF/A) times number of frequencies H=AM/(gN) equals 1
# when MF=N.  Fixed-h DRZ then gives exponent
# 13/12*min(alpha,beta) + 5/6*max(alpha,beta).
assert F(1,2)+F(1,4)+F(1,3) == F(13,12)  # coefficient of the shorter variable
assert F(1,2)+F(1,4)+F(1,6)-F(1,12) == F(5,6)  # longer variable
assert -1-F(1,2)-F(1,6)-F(1,3)+F(1,12) == -F(23,12)  # gcd exponent

# Central square-root box improves from BC's 39/40 to 23/24.
assert F(13,12)*F(1,2)+F(5,6)*F(1,2) == F(23,24)
assert F(23,24) < F(39,40)

# At alpha=1/2 on the large-M side, new critical beta is 11/20.
assert F(13,12)*F(1,2)+F(5,6)*F(11,20) == 1
assert F(11,20) > F(10,19)

print('Route124: E = 1/4 + (5/6)(alpha+gamma); boundary alpha+gamma=9/10')
print('Route124 at alpha=1/2: gamma<2/5; old gamma<1/4 lies inside; old-bound exponent=7/8')
print('Route125: E = (13/12)min(alpha,beta)+(5/6)max(alpha,beta)')
print('Route125 root: 23/24; at alpha=1/2 large-M boundary beta=11/20 > 10/19')
print('gcd/divisor factor exponent in both worst-case ledgers: -23/12, so d=g=1 is worst')
