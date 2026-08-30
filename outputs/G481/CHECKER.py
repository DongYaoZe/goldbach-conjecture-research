from fractions import Fraction as F
from math import gcd

# G481 exact rational/algebraic checker.
# It verifies only algebraic/theorem-interface geometry, not the infinite analytic estimates.

def assert_eq(a,b,msg=''):
    assert a == b, (msg,a,b)

def inv(a,m):
    return pow(a,-1,m)

# ------------------------------------------------------------------
# 1. Full Irving Lemma 3.1 higher-moment barriers.
# Q=x^r, L=x^z, M=x^(1-z). Including the outer Q factor:
# A_k = r + 1/2 + z/2 + (r-z)/(2k)
# B_k = r + 1 - z/(2k).
# Check dense exact rational samples in 1 <= r < 7/6 and k <= 30.
# Central block z in {2/5,3/5}: minimum is r+9/10 for r<6/5.
# Edge block z in {2/3,1/3}: minimum is (7/6)r+13/18 for r<7/6.

def terms(r,z,k):
    A = r + F(1,2) + z/F(2) + (r-z)/F(2*k)
    B = r + 1 - z/F(2*k)
    return A,B,max(A,B)

for j in range(0,101):
    r = F(1) + F(j, 1000)  # up to 1.1, safely in both ranges
    vals=[]
    for z in [F(2,5),F(3,5)]:
        for k in range(1,31): vals.append((*terms(r,z,k),z,k))
    best=min(v[2] for v in vals)
    assert_eq(best,r+F(9,10),'central higher-moment barrier')

for j in range(0,161):
    r = F(1) + F(j,1000)  # < 7/6
    vals=[]
    for z in [F(2,3),F(1,3)]:
        for k in range(1,31): vals.append((*terms(r,z,k),z,k))
    best=min(v[2] for v in vals)
    assert_eq(best,F(7,6)*r+F(13,18),'edge higher-moment barrier')

# ------------------------------------------------------------------
# 2. Route196 and new joint-Fourier hybrid geometry.
old_corner_a=F(30,59); old_corner_n=F(2,59)
assert_eq(34*old_corner_a+21*old_corner_n,18)
assert_eq(19*old_corner_a+10*old_corner_n,10)

# New hybrid inequalities: 11a+21n<6 and 15a+20n<8.
hyb_cross_a=F(48,95)
hyb_cross_n=(F(6)-11*hyb_cross_a)/21
assert_eq(hyb_cross_n,(F(8)-15*hyb_cross_a)/20)

# Route196 right line meets the binding hybrid right line at (12/23,1/115).
bridge_a=F(12,23); bridge_n=F(1,115)
assert_eq(19*bridge_a+10*bridge_n,10)
assert_eq(15*bridge_a+20*bridge_n,8)
assert (11*bridge_a+21*bridge_n) < 6

# New zero-height closure endpoint and height at old endpoint.
assert_eq((F(8)-15*F(8,15))/20,0)
assert_eq((F(8)-15*F(10,19))/20,F(1,190))

# New envelope dominates old Route196 right only after 12/23.
for a in [F(121,230),F(53,100),F(8,15)-F(1,1000)]:
    old=(F(10)-19*a)/10
    new=(F(8)-15*a)/20
    assert new > old

# Binding hybrid term for a >= 12/23 is 15a+20n<8.
for a in [F(12,23),F(53,100),F(8,15)-F(1,1000)]:
    h1=(F(6)-11*a)/21
    h2=(F(8)-15*a)/20
    assert h2 <= h1

# ------------------------------------------------------------------
# 3. Hybrid restoration exponents.
# Per fixed (s1,s2,h): S^(5/2)P^(11/6) + S^(3/2)P^(15/8).
# After restoring S^2 and comparing to target N*S:
# exponents are 11a/6+7n/2 and 15a/8+5n/2.
# They are <1 iff the displayed integer inequalities hold.
for a,n in [(F(53,100),F(1,1000)),(F(12,23),F(1,200)),(F(1,2),F(1,100))]:
    eA=F(11,6)*a+F(7,2)*n
    eB=F(15,8)*a+F(5,2)*n
    assert (eA<1) == (11*a+21*n<6)
    assert (eB<1) == (15*a+20*n<8)

# The main right-wedge inequality implies the descended s1|h/N' hybrid inequalities.
# Descended requirements: 11a+9n<6 and 15a+8n<8.
for ia in range(501,534):
    a=F(ia,1000)
    maxn=(F(8)-15*a)/20
    if maxn<=0: continue
    n=maxn/F(2)
    assert 15*a+20*n<8
    assert 11*a+9*n<6
    assert 15*a+8*n<8
    assert a+n<1

# ------------------------------------------------------------------
# 4. Exact reciprocity identity on many finite coprime tuples.
# inv(cp) / q == inv(p)/(cq) - inv(q)inv(p)/c mod 1.
# Check by clearing denominator c*q.
count=0
for c in range(2,35):
  for q in range(2,45):
    if gcd(c,q)!=1: continue
    for p in range(2,40):
      if gcd(p,c*q)!=1: continue
      for A in range(1,8):
        lhs=(c*inv((c*p)%q,q)*A)%(c*q)
        rhs=(inv(p%(c*q),c*q)*A - q*((inv(q%c,c)*inv(p%c,c))%c)*A)%(c*q)
        assert lhs==rhs,(c,q,p,A,lhs,rhs)
        count+=1
assert count>10000

# ------------------------------------------------------------------
# 5. Subpower bridge threshold.
# With S,d,R=N^o(1), the new off-zero prime sum is
# P^(15/8+o(1)) + P^(11/6+o(1)); the first exponent is binding.
assert F(15,8) > F(11,6)
assert_eq(F(1,1)/F(15,8),F(8,15))

# Exact exterior witness: alpha=21/40, nu=1/250 lies outside Route196's right face but inside both JF inequalities.
a = F(21,40); n = F(1,250)
assert 19*a + 10*n > 10
assert 11*a + 21*n < 6
assert 15*a + 20*n < 8
print('PASS: G481 higher-moment no-go, joint-Fourier hybrid wedge, reciprocity, and nu->0 bridge algebra')
print('finite reciprocity checks:',count)
