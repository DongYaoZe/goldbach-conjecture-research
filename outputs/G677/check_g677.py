from math import gcd, isqrt

def factor(n):
    d={};p=2
    while p*p<=n:
        while n%p==0:
            d[p]=d.get(p,0)+1;n//=p
        p+=1
    if n>1:d[n]=d.get(n,0)+1
    return d

def mu(n):
    f=factor(n)
    if any(e>1 for e in f.values()):return 0
    return -1 if len(f)%2 else 1

def rad(n):
    r=1
    for p in factor(n):r*=p
    return r

# Exact target-sharing compression.
count=0
for B in range(1,45):
  for C in range(1,90):
    R=rad(C)
    for h in range(1,R+1):
      if R%h or mu(h)==0:continue
      for v in range(1,24):
        if gcd(v,C)!=1 or mu(v)==0 or gcd(h,v)!=1:continue
        if gcd(h*v,R)!=h:continue
        g=gcd(B*h*v,C)
        if mu(g)==0:continue
        assert g%h==0
        t=g//h
        assert t==gcd(B,C//h)
        assert gcd(h,t)==1
        assert B%t==0
        assert B*h//g==B//t
        assert mu(h*v)*mu(g)==mu(v)*mu(t)
        count+=1
print('compression PASS',count)

# Natural even-conductor r=1/r=2 factor-transfer geometry.
rows=0
for nu in (2,3):
  for B in range(1,30,2):
    for Codd in range(1,30,2):
      C=(2**nu)*Codd
      for v in range(1,22,2):
        if gcd(v,C)!=1 or mu(v)==0:continue
        g1=gcd(B*v,C);g2=gcd(B*2*v,C)
        if mu(g1)==0 or mu(g2)==0:continue
        a1=B*v//g1;a2=B*2*v//g2
        c1=C//g1;c2=C//g2
        assert g2==2*g1 and a1==a2 and c1==2*c2
        for n2 in range(1,14,2):
          n1=2*n2
          assert c1-a1*n1==2*(c2-a2*n2)
          assert n2%2==1 and n1%2==0
        rows+=1
print('2-adic transfer PASS',rows)

# Diagnostic verification of the elementary affine divisor bound
# sum_n tau(c-a n) <= 2 Y tau(a)(1+log c)+2 sqrt(c), using a generous integer RHS.
def tau(n):
    ans=1
    for e in factor(n).values():ans*=e+1
    return ans
import math
cases=0
for a in range(1,35):
  for c in range(a+1,180):
    Y=min(40,(c-1)//a)
    lhs=sum(tau(c-a*n) for n in range(1,Y+1) if c-a*n>0)
    rhs=2*Y*tau(a)*(1+math.log(max(c,2)))+2*math.sqrt(c)
    assert lhs<=rhs+1e-9,(a,c,Y,lhs,rhs)
    cases+=1
print('divisor bound diagnostics PASS',cases)
