from fractions import Fraction as F

# Symbolic coefficient checks represented manually with Fractions.
# g = (9/13)(beta/3-rho) - (1/4)(1/2-rho)
# Delta = (16 beta - 9)/24
# g-Delta = 1/4 - 17 beta/39 - 23 rho/52.
assert F(9,13)*F(1,3) - F(16,24) == -F(17,39)
assert -F(9,13) + F(1,4) == -F(23,52)
assert -F(1,4)*F(1,2) + F(9,24) == F(1,4)
# Multiply g-Delta>0 by lcm 156 -> 39 - 68 beta - 69 rho > 0.
assert 156*F(1,4) == 39
assert 156*F(17,39) == 68
assert 156*F(23,52) == 69

beta = F(113,200)
rho = F(1,200)
kexp = beta/F(3) - rho
pexp = F(1,2) - rho
g = F(9,13)*kexp - F(1,4)*pexp
delta = (16*beta-9)/24
surplus = g-delta
print('witness beta,rho=', beta, rho)
print('68 beta + 69 rho =', 68*beta+69*rho)
print('K exponent=', kexp, 'p exponent=', pexp)
print('g=', g, 'Delta=', delta, 'surplus=', surplus)
assert 68*beta + 69*rho < 39
assert g == F(33,10400)
assert delta == F(1,600)
assert surplus == F(47,31200)

# Boundary data.
print('beta ceiling at rho=0 =', F(39,68))
print('post-wall width =', F(39,68)-F(9,16))
print('rho ceiling on beta=9/16 =', (F(39)-68*F(9,16))/69)
assert F(39,68)-F(9,16) == F(3,272)
assert (F(39)-68*F(9,16))/69 == F(1,92)

# Redundancy of inherited constraints throughout the new polygon.
# The MPSSh rho ceiling is <= 2 beta -1 once beta >=54/103,
# and 9/16 > 54/103.
assert F(9,16) > F(54,103)
assert F(39,68) < F(7,12)

# K <= sqrt(p) and K^2 < p require rho >= 2 beta/3 - 1/2.
# For beta <39/68<3/4, RHS is strictly negative, so rho>=0 suffices.
assert F(39,68) < F(3,4)
print('K<=sqrt(p) condition is automatic for beta<3/4 and rho>=0')

# K remains a fixed positive power even at the MPSSh line:
# beta/3 - (39-68 beta)/69 = (91 beta -39)/69.
min_k_at_wall = (91*F(9,16)-39)/69
print('limiting K exponent at beta=9/16, MPSSh line =', min_k_at_wall)
assert min_k_at_wall > 0

print('PASS')
