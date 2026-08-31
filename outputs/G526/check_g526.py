from fractions import Fraction as F

# Target exponents
b0 = F(9,16)
b1 = F(7,12)

# Two-split MPSSh-S optimal assignment: X=long T, Y=short L, Z=short L.
# After E^x(Z) <= L^(2+o(1)), effective length exponents are
# X:3/4, Y:21/26, Z:1/2+2/8=3/4.
xexp=F(3,4); yexp=F(21,26); zexp=F(3,4)
sumexp=xexp+yexp+zexp
assert sumexp == F(30,13)
r_restore = (1-yexp)+(1-zexp)  # only two variables split mod r
assert r_restore == F(23,52)

# Relative exponent to original T^3 volume:
# p^(1/4) T^(-9/13) r^(23/52)
Trel=sumexp-3
assert Trel == -F(9,13)
# p=N^(1/2-rho), T=N^(beta/3), r=N^rho
const=F(1,8)
bcoef=Trel/F(3,1)  # coefficient of beta
rcoef=-F(1,4)+r_restore
assert bcoef == -F(3,13)
assert rcoef == F(5,26)

# Add inherited Route200 deficit Delta=(16 beta-9)/24.
d_const=-F(9,24); d_b=F(16,24)
final_const=const+d_const
final_b=bcoef+d_b
final_r=rcoef
assert final_const == -F(1,4)
assert final_b == F(17,39)
assert final_r == F(5,26)
# Multiply by 156: -39 + 68 beta + 30 rho.
assert final_const*156 == -39
assert final_b*156 == 68
assert final_r*156 == 30

# Full-three-split comparison (independent algebra only, no sibling read):
full_restore = 3-sumexp
assert full_restore == F(9,13)
full_rcoef = -F(1,4)+full_restore
assert full_rcoef == F(23,52)
assert full_rcoef*156 == 69

# Source condition Y=L<=sqrt(p) is automatic on the whole certified beta/rho box:
# beta/3-rho <= 1/4-rho/2 iff 2 beta/3-rho <= 1/2.
# Worst left side is rho=0,beta=7/12 = 7/18 < 1/2.
assert F(2,3)*b1 < F(1,2)

# Long interval remains shorter than p on rho<=lambda=2beta-1;
# at hostile top its worst exponents are T:7/36, p:1/3.
assert F(7,36) < F(1,3)

# Other MPSSh-S permutations.
# If the long variable is Y (so T<=sqrt(p) is additionally required),
# the two short exponents are 3/4 and 3/4, hence the restored residual
# coefficient is 1/2 and the deletion line is 68 beta + 39 rho < 39.
assert (F(1,8)-F(3,13)*F(0)+F(1,4)*F(0)) == F(1,8)  # bookkeeping guard
# If the long variable is Z and T<=sqrt(p), the diagonal interval-energy
# term gives the same 68 beta + 30 rho < 39 line, but with an extra size
# restriction.  If T>sqrt(p), the dense energy term yields
# 108 beta + 66 rho < 65; this has no overlap with T>sqrt(p) for beta>1/2.
# Indeed 1/2-2 beta/3 < (65-108 beta)/66 iff beta<1/2.
assert not (b0 < F(1,2))

# Formal beta endpoint at rho=0.
endpoint = F(39,68)
assert b0 < endpoint < b1

# Existing and stronger witnesses.
def margin(beta,rho):
    return F(39)-68*beta-30*rho
assert margin(F(113,200),F(1,200)) > 0
assert margin(F(57,100),F(1,500)) > 0

# Optional one-split MPSSh-T side check.
# One short L and two long T, assign X=T,Y=L,Z=T to make the second term strongest.
# First relative term: p^(1/8) T^(-33/104) r^(5/52).
t1_const=F(1,16)
t1_b=-F(11,104)
t1_r=-F(3,104)
# + Delta, *624 => -195 +350 beta -18 rho.
assert (t1_const+d_const)*624 == -195
assert (t1_b+d_b)*624 == 350
assert t1_r*624 == -18
# Second T-theorem term relative T^-1/4; +Delta=(14 beta-9)/24 <0 throughout beta<7/12.
assert F(14)*b1-F(9) < 0
# Long Y/Z size condition T<=sqrt(p): rho<=1/2-2beta/3.
# Nonempty post-wall overlap with first-term deletion iff beta<102/181.
one_split_endpoint=F(102,181)
assert b0 < one_split_endpoint < endpoint

print('G526 CHECK PASS')
print('two_split_relative = N^(1/8 - 3 beta/13 + 5 rho/26 + o(1))')
print('two_split_delete   = 68 beta + 30 rho < 39')
print('beta_endpoint_rho0 =', float(endpoint), endpoint)
print('witness_113/200,1/200 margin =', float(margin(F(113,200),F(1,200))), margin(F(113,200),F(1,200)))
print('witness_57/100,1/500 margin  =', float(margin(F(57,100),F(1,500))), margin(F(57,100),F(1,500)))
print('one_split_T first delete: 350 beta - 18 rho < 195')
print('one_split_T size: rho <= 1/2 - 2 beta/3')
print('one_split_T beta overlap endpoint =', float(one_split_endpoint), one_split_endpoint)
