from fractions import Fraction as F

# N-exponent margins for the two asymmetric FS averaged branches.
def d3(beta, tau):
    return min((tau - (3*beta - F(3,2)))/4,
               ((2 - 3*beta) - tau)/4)

def d2(beta, tau):
    return min((tau - (4*beta - 2))/4,
               ((F(3,2) - 2*beta) - tau)/4)

def ddiag(beta, tau):
    return F(1,2) - beta + tau

# Exact endpoint checkpoints from Route149/G377.
b = F(10,19)
assert 3*b-F(3,2) == F(3,38)
assert F(3,2)-2*b == F(17,38)
assert 2-3*b == F(8,19)
assert 4*b-2 == F(2,19)

b = F(13,24)
assert 3*b-F(3,2) == F(1,8)
assert F(3,2)-2*b == F(5,12)

# Each branch is nonempty exactly below beta=7/12.
b = F(7,12)
assert 3*b-F(3,2) == 2-3*b
assert 4*b-2 == F(3,2)-2*b

# Overlap transition at beta=4/7.
b = F(4,7)
assert 2-3*b == 4*b-2 == F(2,7)

# The first/symmetric FS branch only gives the overlap of the two asymmetric branches:
# beta<9/16 and 4beta-2 < tau < 2-3beta.
b = F(11,20)
t = F(1,4)
assert b < F(9,16)
assert 4*b-2 < t < 2-3*b
assert d3(b,t) > 0 and d2(b,t) > 0

# Legal-source length implications in either claimed branch for beta>1/2:
# lower endpoint > beta-1/2 (hence R<Q), upper endpoint < 1/2 (hence P<Q).
for b in [F(101,200), F(10,19), F(13,24), F(23,40)]:
    if b >= F(7,12):
        continue
    assert 3*b-F(3,2) > b-F(1,2)
    assert 4*b-2 > b-F(1,2)
    assert 2-3*b < F(1,2)
    assert F(3,2)-2*b < F(1,2)

# Diagonal p|r has positive target margin throughout each open branch.
# Check rational interior points in both branches.
for b in [F(10,19), F(13,24), F(23,40)]:
    I3_lo, I3_hi = 3*b-F(3,2), 2-3*b
    if I3_lo < I3_hi:
        t=(I3_lo+I3_hi)/2
        assert d3(b,t)>0 and ddiag(b,t)>0
    I2_lo, I2_hi = 4*b-2, F(3,2)-2*b
    if I2_lo < I2_hi:
        t=(I2_lo+I2_hi)/2
        assert d2(b,t)>0 and ddiag(b,t)>0

# Verify branch exponent formulas at beta=10/19, tau=1/4.
b,t=F(10,19),F(1,4)
E31=F(5,8)+F(3,4)*b-F(1,4)*t
E32=F(1,2)+F(3,4)*b+F(1,4)*t
E21=F(5,8)+F(1,2)*b+F(1,4)*t
E22=F(1,2)+b-F(1,4)*t
assert 1-E31 == (t-(3*b-F(3,2)))/4
assert 1-E32 == ((2-3*b)-t)/4
assert 1-E21 == ((F(3,2)-2*b)-t)/4
assert 1-E22 == (t-(4*b-2))/4
assert max(d3(b,t),d2(b,t)) > 0

print('OK: G381 exact FS windows, margins, source-length implications, overlap, and p|r diagonal margins verified')
