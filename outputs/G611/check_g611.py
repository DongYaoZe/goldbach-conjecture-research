from math import gcd
from fractions import Fraction


def legendre(x,p):
    x%=p
    if x==0:return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1

# Odd local formula: normalized J/(p-1).
for p in (3,5,7,11,13,17,19):
    for a in range(p):
        for c in range(p):
            if gcd(a,c)!=1: continue
            s=sum(legendre(r,p)*legendre(c-a*r,p) for r in range(1,p))
            if c%p==0:
                exp=(p-1)*legendre(-a,p)
            elif a%p==0:
                exp=0
            else:
                exp=-legendre(-a,p)
            assert s==exp,(p,a,c,s,exp)


def chi4(x):
    x%=4
    return 0 if x%2==0 else (1 if x==1 else -1)

def chi8(x):
    x%=8
    return 0 if x%2==0 else (1 if x in (1,7) else -1)

def chim8(x):
    x%=8
    return 0 if x%2==0 else (1 if x in (1,3) else -1)

def kap(q,chi,a,c):
    units=[r for r in range(q) if gcd(r,q)==1]
    return Fraction(sum(chi(r)*chi(c-a*r) for r in units),len(units))

# Exact 2-adic tables under gcd(a,c)=1.
for a in range(4):
  for c in range(4):
    if gcd(a,c)!=1: continue
    k=kap(4,chi4,a,c)
    expected=Fraction(0)
    if a%2==1 and c%4==0: expected=Fraction(chi4(-a))
    elif a%2==1 and c%4==2: expected=Fraction(chi4(a))
    assert k==expected,(4,a,c,k,expected)

for chi,name in ((chi8,'chi8'),(chim8,'chi-8')):
  for a in range(8):
    for c in range(8):
      if gcd(a,c)!=1: continue
      k=kap(8,chi,a,c)
      expected=Fraction(0)
      if a%2==1 and c%8==0:
          expected=Fraction(chi(-a))
      elif a%2==1 and c%8==4:
          expected=Fraction(-chi(a) if name=='chi8' else chi(a))
      assert k==expected,(name,a,c,k,expected)

# Full alignment identity for every primitive 2-adic type.
for q,chi in ((4,chi4),(8,chi8),(8,chim8)):
  for a in range(q):
    if gcd(a,q)!=1: continue
    assert kap(q,chi,a,0)==chi(-a)

# p-adic alignment q0|C/gcd(Bu,C) iff v(C)>=v(Bu)+e.
def vp(n,p):
    z=0
    while n and n%p==0:
        n//=p; z+=1
    return z
for p in (2,3,5,7):
  for e in (1,2,3):
    pe=p**e
    for C in range(1,250):
      for Q in range(1,120):
        g=gcd(C,Q)
        lhs=(C//g)%pe==0
        rhs=vp(C,p)>=vp(Q,p)+e
        assert lhs==rhs,(p,e,C,Q,lhs,rhs)

# Symbolic rational ledger for pole product signs.
# projector residue = -L'(beta-2itau)/L'(beta)
# outer residue = 1/L'(beta): product has one leading minus and squared denominator.
print('G611 CHECK PASS')
print('odd local: aligned chi_p(-a); slope-kill 0; misaligned -chi_p(-a)/(p-1)')
print('mod4: nonzero iff a odd,c even; c=0 -> chi4(-a), c=2 -> chi4(a)')
print('mod8: nonzero iff a odd,4|c; exact chi8/chi-8 tables verified')
print('p-adic full-alignment equivalence verified')
print('double residue sign/denominator: - Lprime(beta-2itau)/Lprime(beta)^2')
