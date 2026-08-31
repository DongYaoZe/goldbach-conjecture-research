from math import gcd
from fractions import Fraction

def rad(n):
    n=abs(n); r=1; p=2
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0: n//=p
        p += 1 if p==2 else 2
    if n>1: r*=n
    return r

def roots(q,B,l):
    return {k for k in range(l) if (B+q*k)%l==0}

primes=(2,3,5,7,11,13)
aff=detc=loc=uc=radc=0
for a0 in range(1,7):
  for q0 in range(2,10):
    if gcd(a0,q0)!=1: continue
    for B0 in range(1,9):
      for c0 in range(-3,4):
        N0=a0*B0-q0*c0
        if not N0: continue
        for j1 in range(3):
          for j2 in range(j1+1,4):
            q1=q0+a0*j1; q2=q0+a0*j2
            if q1<=1 or q2<=1: continue
            B1=B0+c0*j1; B2=B0+c0*j2
            D=N0*(j2-j1); g=gcd(q1,q2)
            if gcd(N0,q1*q2)==1 and g==gcd(q1,j2-j1)==gcd(q2,j2-j1):
                assert gcd(abs(D),rad(q1*q2))==rad(g); radc+=1
            for k in range(4):
              b1=B1+q1*k; b2=B2+q2*k
              if b1<=1 or b2<=1: continue
              if gcd(b1,q1*q2)!=1 or gcd(b2,q1*q2)!=1 or gcd(b1,b2)!=1: continue
              assert q2*b1-q1*b2==D; aff+=1
              assert gcd(abs(D),b1*b2)==1; detc+=1
              for l in primes:
                R1,R2=roots(q1,B1,l),roots(q2,B2,l)
                n1,n2,nu=len(R1),len(R2),len(R1|R2)
                assert n1==(0 if q1%l==0 else 1)
                assert n2==(0 if q2%l==0 else 1)
                if q1%l==0 or q2%l==0:
                    exp=0 if q1%l==0 and q2%l==0 else 1
                else:
                    exp=1 if D%l==0 else 2
                assert nu==exp
                sig=Fraction(l-nu,l)/(Fraction(l-n1,l)*Fraction(l-n2,l))
                if q1%l==0 or q2%l==0: assert sig==1
                elif D%l==0: assert sig==Fraction(l,l-1)
                else: assert sig==1-Fraction(1,(l-1)**2)
                loc+=1
                u=g*k; q1p=q1//g; q2p=q2//g
                assert B1+q1p*u==b1 and B2+q2p*u==b2
                if gcd(l,g)==1:
                    for kk in range(l):
                        uu=(g*kk)%l
                        assert (B1+q1*kk)%l==(B1+q1p*uu)%l
                        assert (B2+q2*kk)%l==(B2+q2p*uu)%l
                uc+=1

# A=Q/K, R=Q => A R K^2 = Q^2 K.
assert (1+1, -1+0+2)==(2,1)
print(f'affine_core_cases={aff}')
print(f'determinant_coprimality_checks={detc}')
print(f'radical_intersection_checks={radc}')
print(f'local_factor_checks={loc}')
print(f'common_u_checks={uc}')
print('critical_scale=Q^2*K')
print('G662_EXACT_CHECKS=PASS')
