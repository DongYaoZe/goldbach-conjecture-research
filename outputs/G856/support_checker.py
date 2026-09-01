from fractions import Fraction as F

# Exact-rational diagnostics for the G856 support-extension lemma.
assert F(19,32) > F(29,50)
assert F(19,96) < F(1,5)
assert F(19,96) < F(32,151)
assert 2*F(29,50)-1 < F(19,96)

# u0=L/s-1: switch at L=5/9.
# For L<=5/9 and s>=1/9: u0<=9L-1<=4.
assert 9*F(5,9)-1 == 4
# For L>=5/9 and s>=2L-1: u0<=(1-L)/(2L-1), decreasing from 4.
def second_u0(L):
    return (1-L)/(2*L-1)
assert second_u0(F(5,9)) == 4
assert second_u0(F(29,50)) < 4

# u1=theta(s)/s-1 is <=4 on every theta branch.
assert (1-F(1,9))/(2*F(1,9)) == 4
# branch 2 at its left endpoint s=25/128
s=F(25,128)
u1_b2 = F(32,39)/s - F(34,39) - 1
assert u1_b2 == F(757,325) < 4
# branch 3 at the same left endpoint (an upper diagnostic; branch value decreases in s)
u1_b3 = F(57,64)/s - F(5,2)
assert u1_b3 == F(103,50) < 4

# Full K(a) root neighborhood remains strictly inside transfer support L<29/50.
a_lo=F(17510558011,10_000_000_000)
U_hi=1/a_lo
assert U_hi < F(29,50)

print('G856_SUPPORT_CHECK=PASS')
print('19/32-29/50 =', F(19,32)-F(29,50))
print('19/96-(2*29/50-1) =', F(19,96)-(2*F(29,50)-1))
print('u0_case2_at_29/50 =', second_u0(F(29,50)))
print('u1_branch2_at_25/128 =', u1_b2)
print('u1_branch3_at_25/128 =', u1_b3)
print('29/50-1/a_lo =', F(29,50)-U_hi)
