from math import gcd, log
from cmath import exp
from random import randint, random

def mu(n):
    if n == 1:
        return 1
    x=n; s=0; p=2
    while p*p <= x:
        if x%p == 0:
            x//=p; s+=1
            if x%p == 0:
                return 0
            while x%p == 0:
                x//=p
        p+=1
    if x>1: s+=1
    return -1 if s&1 else 1

def rad(n):
    x=n; r=1; p=2
    while p*p<=x:
        if x%p==0:
            r*=p
            while x%p==0: x//=p
        p+=1
    if x>1:r*=x
    return r

# t_h compression and sign identity.
count=0
for B in range(1,45):
  for C in range(2,70):
    R=rad(C)
    for h in range(1,R+1):
      if R%h or mu(h)==0: continue
      for v in range(1,18):
        if gcd(v,C)!=1 or mu(h*v)==0: continue
        g=gcd(B*h*v,C)
        if mu(g)==0 or g%h: continue
        t=g//h
        assert t==gcd(B,C//h)
        assert gcd(h,t)==1 and B%t==0
        assert (B*h)//g==B//t
        assert mu(h*v)*mu(g)==mu(v)*mu(t)
        count+=1
assert count==68951

# Fixed-w Mobius split sign.
def eps_w(w):
    x=w; m=1; p=2
    while p*p<=x:
        e=0
        while x%p==0:
            x//=p; e+=1
        if e>2:return None
        if e==1:m*=p
        p+=1
    if x>1:m*=x
    return mu(m)

valid=0
for w in range(1,5000):
    signs=set()
    for v in range(1,w+1):
        if w%v: continue
        n=w//v
        if mu(v)!=0 and mu(n)!=0:
            signs.add(mu(v)*mu(n))
    if signs:
        assert len(signs)==1
        assert next(iter(signs))==eps_w(w)
        valid+=1
assert valid==4160

# Exact phase collapse numerical diagnostic.
for _ in range(5000):
    h=randint(1,20); t=randint(1,15); B=randint(1,12); w=randint(1,20)
    g=h*t; M=randint(1,20); C=B*h*w+g*M
    beta=0.8+0.19*random(); tau=-5+10*random()
    lhs=(g**(-1j*tau))*(M**(beta-1j*tau-1))
    R=C-B*h*w
    rhs=(g**(1-beta))*(R**(beta-1j*tau-1))
    assert abs(lhs-rhs)<1e-9*max(1,abs(lhs),abs(rhs))

# Shared-prime toggle arithmetic alignment.
for chip in (-1,1):
  for mut in (-1,1):
    for eps in (-1,1):
      lhs=mut*eps
      rhs=(-mut)*(-eps)*chip*chip
      assert lhs==rhs

# Bare factor-2 nonvanishing diagnostic.
for _ in range(1000):
    beta=0.5+0.49*random(); tau=-100+200*random()
    val=1-(2**(-beta))*exp(-1j*tau*log(2))
    assert abs(val)>=1-2**(-beta)-1e-12

print('G693 exact diagnostics PASS')
print('t_h/sign states:', count)
print('fixed-w split-sign values:', valid)
print('phase-collapse random states: 5000')
print('shared-prime toggle alignment: PASS')
print('factor-2 nonvanishing: PASS')
