from math import gcd
from fractions import Fraction

def mobius(n):
    if n <= 0: return 0
    m=n; s=1; p=2
    while p*p<=m:
        if m%p==0:
            m//=p; s=-s
            if m%p==0: return 0
            while m%p==0: m//=p
        p += 1 if p==2 else 2
    if m>1: s=-s
    return s

def liouville(n):
    assert n>0
    m=n; om=0; p=2
    while p*p<=m:
        while m%p==0:
            om+=1; m//=p
        p += 1 if p==2 else 2
    if m>1: om+=1
    return -1 if om%2 else 1

def sqfree(n): return mobius(n)!=0

cases=0
crt_cases=0
reverse_cases=0
for a in range(1,8):
  for c2 in range(3,120):
    if gcd(a,c2)!=1: continue
    for E in range(2,45):
      if not sqfree(E) or gcd(a,E)!=1 or gcd(E,c2)!=1: continue
      for k in range(1,25):
        z=c2-k*E
        if z<=0 or z%a: continue
        n=z//a
        if not sqfree(n) or gcd(n,c2)!=1 or gcd(k,n)!=1: continue
        for r in range(1,15):
          Ep=E+a*r
          np=n-k*r
          if np<=0 or not sqfree(Ep) or not sqfree(np): continue
          # Exact endpoint/determinant identities.
          assert k*E+a*n==c2
          assert k*Ep+a*np==c2
          assert E*np-Ep*n==-c2*r
          M=E*np
          assert Ep*n==M+c2*r
          # Independent cross-Liouville compression.
          mu4=mobius(E)*mobius(Ep)*mobius(n)*mobius(np)
          assert mu4==liouville(M)*liouville(M+c2*r)
          # Alternative fixed-target reflection coordinate in the r-variable.
          mref=a*np
          assert c2-mref==k*Ep
          assert liouville(Ep)*liouville(np)==liouville(a*k)*liouville(mref)*liouville(c2-mref)
          assert mu4==liouville(E*n*a*k)*liouville(mref)*liouville(c2-mref)
          # Reverse kappa+j parameterization (handle a=1 separately).
          if a==1:
            kap=0
          else:
            kap=(c2*pow(E,-1,a))%a
          assert (k-kap)%a==0
          j=(k-kap)//a
          qE=(c2-kap*E)//a
          qEp=(c2-kap*Ep)//a
          assert n==qE-E*j
          assert np==qEp-Ep*j
          assert Ep*qE-E*qEp==c2*r
          assert M==E*qEp-E*Ep*j
          # One j-step changes M by exactly EE'.
          Mnext=E*qEp-E*Ep*(j+1)
          assert Mnext-M==-E*Ep
          # Small-gcd CRT/divisor-pair decomposition.
          g=gcd(E,Ep)
          assert gcd(E,r)==gcd(Ep,r)==g
          assert (M%E)==0 and ((M+c2*r)%Ep)==0
          assert ((a*(M//E)-c2)%g)==0
          # Converse: all M in a short toy window satisfying divisor pair + small-g residue
          # must lie in the same physical class mod EE'.
          residue=M%(E*Ep)
          for Mt in range(residue, residue+3*E*Ep+1):
            if Mt<=0: continue
            if Mt%E==0 and (Mt+c2*r)%Ep==0 and (a*(Mt//E)-c2)%g==0:
              assert Mt%(E*Ep)==residue
              crt_cases+=1
          cases+=1
          reverse_cases+=1

assert cases>100
print('cross-Liouville exact cases',cases)
print('reverse progression cases',reverse_cases)
print('CRT/divisor-pair converse hits',crt_cases)

# Scale guardrail: a full-shift theorem over 1<=h<=c2*T loses c2 when used only
# on the sparse family h=c2*r.  This is a counting identity, not an analytic claim.
for c2 in [1,3,17,101]:
    T=200
    physical=T
    ambient=c2*T
    assert Fraction(ambient,physical)==c2
print('sparse-shift embedding loss identity PASS')
# A full-interval correlation estimate at span X=q*J has a q-loss when used
# coefficient-blind on one residue class of cardinality J.
for q in [2,11,101]:
    J=137
    X=q*J
    assert Fraction(X,J)==q
print('single-residue full-interval embedding loss identity PASS')
print('CHECK=PASS')
