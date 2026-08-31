from fractions import Fraction as F

# Symbols are checked by coefficient arithmetic.
# g = (9/13)(beta/3-rho) - (1/4)(1/2-rho)
# Delta = (16 beta - 9)/24

g_beta = F(3,13)
g_rho = -F(23,52)
g_const = -F(1,8)
D_beta = F(2,3)
D_const = -F(3,8)

sur_beta = g_beta-D_beta
sur_rho = g_rho
sur_const = g_const-D_const
assert (sur_const, sur_beta, sur_rho) == (F(1,4), -F(17,39), -F(23,52))
# Multiply surplus >0 by 156: 39 - 68 beta - 69 rho >0.
assert sur_const*156 == 39
assert sur_beta*156 == -68
assert sur_rho*156 == -69

beta = F(113,200)
rho = F(1,200)
assert beta > F(9,16)
assert beta < F(7,12)
assert rho <= 2*beta-1
K_exp = beta/3-rho
p_exp = F(1,2)-rho
assert K_exp == F(11,60)
assert p_exp == F(99,200)
assert 2*K_exp < p_exp
assert K_exp < p_exp/2
lhs = 68*beta+69*rho
assert lhs == F(7753,200) < 39

g = F(9,13)*K_exp-F(1,4)*p_exp
Delta = (16*beta-9)/24
surplus = g-Delta
assert g == F(33,10400)
assert Delta == F(1,600)
assert surplus == F(47,31200) > 0

# rho=0 boundary and wall rho-height.
assert F(39,68)-F(9,16) == F(3,272)
assert (39-68*F(9,16))/69 == F(1,92)

print('G524 EXACT CHECKS PASS')
print('K exponent =', K_exp)
print('p exponent =', p_exp)
print('polygon lhs =', lhs)
print('g =', g, 'Delta200 =', Delta, 'surplus =', surplus)
