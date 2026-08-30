from fractions import Fraction as F
from math import gcd

def inv(a,m):
    return pow(a,-1,m)

def crt_pair(a1,m1,a2,m2):
    g=gcd(m1,m2)
    assert (a2-a1)%g==0
    t=((a2-a1)//g * inv((m1//g)%(m2//g),m2//g))%(m2//g)
    x=a1+m1*t
    return x%(m1*(m2//g)), m1*(m2//g)

count=0
for m in [1,2,3,5,7]:
  for p1 in [11,13,17,19,23]:
    for p2 in [29,31,37,41]:
      if gcd(m,p1*p2)>1: continue
      for s1 in [43,47,53,59,61]:
        for s2 in [43,47,53,59,61]:
          if s1==s2 or gcd(s1*s2,m*p1*p2)>1 or (s1-s2)%m: continue
          for N in [101,137,211,389]:
            if gcd(N,m*p1*p2*s1*s2)>1: continue
            r1=N*inv(s1,m*p1)%(m*p1)
            r2=N*inv(s2,m*p2)%(m*p2)
            rho,mod=crt_pair(r1,m*p1,r2,m*p2)
            assert mod==m*p1*p2
            C=N*(s1-s2)//m
            lhs=F(rho,m*p1*p2)
            rhs=F(N,m*p1*p2*s1)+F(C*inv((p1*s2)%(s1*p2),s1*p2),s1*p2)
            assert (lhs-rhs).denominator==1
            count+=1
assert count==4160

a=F(30,59); n=F(2,59)
assert (F(10)-19*a)/10==n
assert (F(18)-34*a)/21==n
assert F(10,19)-F(17,33)==F(7,627)
assert (F(10)-19*F(17,33))/10==F(7,330)
A=F(13,25); v=F(1,100)
assert (F(15,8)*A+F(5,4)*v, F(19,10)*A+v, F(17,9)*A+F(7,6)*v)==(F(79,80),F(499,500),F(1789,1800))
for ai in range(501,527):
    aa=F(ai,1000)
    if not (F(1,2)<aa<F(10,19)): continue
    vmax=min((F(8)-15*aa)/10,(F(10)-19*aa)/10,(F(18)-34*aa)/21)
    if vmax>0:
        assert aa>2*vmax
        assert aa+vmax<1
print('G459_EXACT_CHECKS=PASS')
