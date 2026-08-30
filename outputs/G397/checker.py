from fractions import Fraction as F

B13=F(13,24); B11=F(11,20); B4=F(4,7); B7=F(7,12)
B6=F(6,11); B9=F(9,16)

def vals(beta):
    a=3*beta-F(3,2)
    b=F(3,2)-2*beta
    c=6*beta-F(11,4)
    d=2-3*beta
    e=4*beta-2
    return a,b,c,d,e

# Region D: 13/24 < beta < 11/20
beta=(B13+B11)/2
a,b,c,d,e=vals(beta)
assert 0<a<b<c<beta
assert 2*b>beta
assert beta-b==a
assert beta-c==F(11,4)-5*beta

# Region E: 11/20 < beta < 4/7
beta=(B11+B4)/2
a,b,c,d,e=vals(beta)
assert 0<a<b<beta
assert 2*b>beta
assert beta-b==a

# Region F: 4/7 < beta < 7/12
beta=(B4+B7)/2
a,b,c,d,e=vals(beta)
assert 0<a<d<e<b<beta
assert d+e==beta
assert beta-b==a
assert 2*b>beta                 # at most one upper prime
assert b+d>beta                 # upper + middle impossible
assert 3*d>beta                 # at most two middle primes
assert beta-2*d==7*beta-4       # max residual after two middles
assert 7*beta-4<a               # that residual is smaller than the tiny cap
assert d>a                      # one-middle residual needs >=2 tiny factors
assert d<2*a                    # two tiny factors are not ruled out by size

# Exact theorem/arithmetic crossings.
a,b,c,d,e=vals(B13)
assert (a,b,c)==(F(1,8),F(5,12),F(1,2))
a,b,c,d,e=vals(B11)
assert c==B11 and (a,b)==(F(3,20),F(2,5))
a,b,c,d,e=vals(B4)
assert (a,d,e,b)==(F(3,14),F(2,7),F(2,7),F(5,14))
a,b,c,d,e=vals(B7)
assert (a,d,e,b)==(F(1,4),F(1,4),F(1,3),F(1,3))
assert b+d==B7

# Ultra-smooth minimum-prime-count crossings beta = k a(beta).
assert 4*(3*B6-F(3,2))==B6
assert 3*(3*B9-F(3,2))==B9

# Check the claimed factor-count ranges at representative points.
for lo,hi,k in [(B13,B6,5),(B6,B9,4),(B9,B7,3)]:
    beta=(lo+hi)/2
    a=3*beta-F(3,2)
    assert (k-1)*a < beta <= k*a

print('G397_EXACT_CHECKS=PASS')
