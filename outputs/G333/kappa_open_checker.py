from math import gcd
from fractions import Fraction

def mu(n):
    if n==1: return 1
    x=n; p=2; s=0
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1
    if x>1: s+=1
    return -1 if s%2 else 1

def decomp(a,r,s):
    assert mu(a) and mu(r) and mu(s)
    d=gcd(r,s); r1=r//d; s1=s//d
    u=gcd(a,d)
    v=gcd(a//u,r1)
    w=gcd(a//(u*v),s1)
    d0=d//u; r0=r1//v; s0=s1//w; a0=a//(u*v*w)
    vals=[u,v,w,d0,r0,s0,a0]
    for i in range(len(vals)):
        for j in range(i): assert gcd(vals[i],vals[j])==1
    assert a==u*v*w*a0
    assert r==u*v*d0*r0
    assert s==u*w*d0*s0
    assert mu(a)*mu(r)*mu(s)==mu(u)*mu(a0)*mu(r0)*mu(s0)
    assert gcd(a,r*s)==u*v*w
    return vals

count=0
for a in range(1,70):
  if not mu(a): continue
  for r in range(1,70):
    if not mu(r): continue
    for s in range(1,70):
      if not mu(s): continue
      u,v,w,d0,r0,s0,a0=decomp(a,r,s)
      # Check factorization ab+rsf = uvw[a0 b + u d0^2 r0 s0 f].
      for b,f in ((1,1),(2,3),(5,2)):
        lhs=a*b+r*s*f
        rhs=u*v*w*(a0*b+u*d0*d0*r0*s0*f)
        assert lhs==rhs
      count += 1

# Exponent ledgers in generic gcd-free layer, R>=S, rho=beta-sigma.
a=Fraction(1,2); b=Fraction(10,19); sig=Fraction(0)
W1=a+Fraction(7,8)*b+Fraction(5,8)*sig
W2=Fraction(3,4)*a+Fraction(9,8)*b+Fraction(1,2)*sig
W3=Fraction(21,20)*a+Fraction(4,5)*b+Fraction(1,2)*sig+Fraction(1,20)
W4=Fraction(13,20)*a+b+Fraction(7,20)*sig+Fraction(3,20)
W5=Fraction(1,2)*a+Fraction(11,8)*b+Fraction(1,8)*sig
assert W4==Fraction(761,760)
assert W4>1
wright_beta_boundary=Fraction(21,40)
assert wright_beta_boundary < b
DFI_boundary=Fraction(27,53)
DFI3_boundary=Fraction(59,116)
assert DFI_boundary < b and DFI3_boundary < b and DFI3_boundary < DFI_boundary
# BC E1 at alpha=1/2 binds exactly at beta=10/19.
E1=Fraction(7,10)*(a+b)+Fraction(1,4)*b+Fraction(3,20)
E2=Fraction(7,8)*(a+b)+Fraction(1,8)*b
assert E1==1 and E2<1

# Gcd exponent powers after summing s0 in the favorable Wright orientation.
gcd_powers={
'T1':(Fraction(-23,8),Fraction(-15,8),Fraction(-5,2),Fraction(-11,8)),
'T2':(Fraction(-23,8),Fraction(-15,8),Fraction(-19,8),Fraction(-3,2)),
'T3':(Fraction(-29,10),Fraction(-19,10),Fraction(-12,5),Fraction(-3,2)),
'T4':(Fraction(-14,5),Fraction(-9,5),Fraction(-43,20),Fraction(-33,20)),
'T5':(Fraction(-23,8),Fraction(-15,8),Fraction(-2,1),Fraction(-15,8)),
}
assert all(x < -1 for tup in gcd_powers.values() for x in tup)

print(f'EXACT_GCD_TUPLES_CHECKED={count}')
print('SIGN_AND_FACTORISATION=PASS')
print('BC_WALL_E1=', E1, 'E2=', E2)
print('WRIGHT_TERMS_AT_alpha=1/2_beta=10/19_sigma=0=', W1,W2,W3,W4,W5)
print('WRIGHT_TERM4=',W4,'=',float(W4),' > 1')
print('WRIGHT_BEST_beta_boundary_from_T4=',wright_beta_boundary,'=',float(wright_beta_boundary))
print('BC_beta_wall=',b,'=',float(b))
print('DFI_Thm2_beta_boundary=',DFI_boundary,'=',float(DFI_boundary))
print('DFI_Thm3_beta_boundary=',DFI3_boundary,'=',float(DFI3_boundary))
print('ALL_GCD_POWERS_LT_MINUS_ONE=PASS')
print('ALL CHECKS PASS')


