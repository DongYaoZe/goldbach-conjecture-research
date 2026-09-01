from fractions import Fraction as F

assert F(19,32) - F(29,50) == F(11,800) > 0
assert F(19,96) - (2*F(29,50)-1) == F(91,2400) > 0
assert F(5,9)/(2*F(5,9)-1)-1 == 4
assert ((1-F(5,9))/(2*F(5,9)-1)) == 4
assert ((1-F(1,9))/(2*F(1,9))) == 4

a=F(219,125)
tau=(a-1)/a
assert tau == F(94,219)
assert tau-F(21,50) == F(101,10950)>0
assert F(29,50)-1/a == F(101,10950)>0

alo=F(175105580,100000000)
ahi=F(175105581,100000000)
assert alo > F(50,29)
assert ahi > alo
assert F(221,125)-a == F(2,125)>0

print('G856_SUPPORT_CHECK=PASS')
print('second_branch_theta_margin=', F(11,800))
print('favorable_range_margin_at_L29/50=', F(91,2400))
print('a=219/125_tau_margin=', F(101,10950))
print('advertised_minus_1.752=', F(2,125))
