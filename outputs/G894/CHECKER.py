from fractions import Fraction as F

# Exact-rational hostile diagnostics for G894.
# These checks are diagnostic confirmations of symbolic arguments recorded in RESULT.md.

L0 = F(1,2)
Lwall = F(29,50)
scap = F(19,96)
balance = F(25,128)

# The repaired transfer wall rho>21/50 is exactly L<29/50.
assert 1 - F(21,50) == Lwall

# Corridor nonemptiness at the transfer wall.
assert 2*Lwall - 1 == F(4,25)
assert F(4,25) < scap

# Missing inherited Lemma-5.1 condition: sigma(L)<L/3.
# On [1/2,5/9], sigma=1/9 and the worst point is L=1/2.
assert F(1,9) < L0/3
# On [5/9,29/50), sigma=2L-1. Equality with L/3 occurs only at L=3/5.
assert F(3,5) > Lwall
assert 2*Lwall - 1 < Lwall/3

# theta(s)>L: first branch follows from s>2L-1; later branches have a fixed margin.
assert F(19,32) - Lwall == F(11,800) > 0

# theta(s)>3s throughout s<19/96.
# First branch threshold: s<1/5.
assert scap < F(1,5)
# Second branch threshold: s<32/151.
assert scap < F(32,151)
# Third branch threshold is exactly s<19/96.

# u0=L/s-1 <= 4. Switch at L=5/9.
assert 9*F(5,9)-1 == 4
def u0_second(L):
    return (1-L)/(2*L-1)
assert u0_second(F(5,9)) == 4
assert u0_second(Lwall) < 4

# u1=theta(s)/s-1 <= 4 branchwise.
assert (1-F(1,9))/(2*F(1,9)) == 4
s = balance
u1_b2 = F(32,39)/s - F(34,39) - 1
u1_b3 = F(57,64)/s - F(5,2)
assert u1_b2 == F(757,325) < 4
assert u1_b3 == F(103,50) < 4

# Maximal elementary walls are strictly above the repaired transfer wall.
# sigma<L/3 wall: L<3/5.
assert F(3,5) > Lwall
# Later-branch theta>L wall: L<19/32.
assert F(19,32) > Lwall
# corridor 2L-1<19/96 wall: L<115/192.
assert F(115,192) > Lwall

# G856 certified root neighborhood sits strictly inside the wall.
a_lo = F(17510558011, 10_000_000_000)
U_hi = 1/a_lo
assert U_hi < Lwall
margin = Lwall - U_hi

# A fixed theorem point a=1.752 is also safely inside.
a_1752 = F(219,125)
assert 1/a_1752 < Lwall

print('G894_EXACT_SUPPORT_AUDIT=PASS')
print('maximal_legal_support = 1/2 <= L < 29/50')
print('sigma_L_over_3_margin_at_wall =', Lwall/3 - (2*Lwall-1))
print('theta_L_margin =', F(19,32)-Lwall)
print('corridor_margin =', scap-(2*Lwall-1))
print('root_support_margin =', margin, '~', float(margin))
print('u0_case2_at_wall =', u0_second(Lwall))
print('u1_branch2 =', u1_b2)
print('u1_branch3 =', u1_b3)
print('finite checks are diagnostic only')
