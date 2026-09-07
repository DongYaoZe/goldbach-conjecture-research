from fractions import Fraction
from math import gcd
import cmath


def mobius_squarefree(n):
    m=n; p=2; cnt=0
    while p*p<=m:
        if m%p==0:
            m//=p; cnt+=1
            if m%p==0: return 0
            while m%p==0: m//=p
        p+=1
    if m>1: cnt+=1
    return -1 if cnt%2 else 1


def phi(n):
    out=n; m=n; p=2
    while p*p<=m:
        if m%p==0:
            out-=out//p
            while m%p==0: m//=p
        p+=1
    if m>1: out-=out//m
    return out


def ramanujan(s,k):
    return sum(cmath.exp(2j*cmath.pi*a*k/s) for a in range(s) if gcd(a,s)==1)

# 1. finite masked Fourier identity from G718
cases=0
for d in range(2,13):
  for s in range(1,10):
    if gcd(d,s)!=1: continue
    for A in range(d):
      for k in range(-5,6):
        lhs=0j
        for x in range(d*s):
          if gcd(x,s)==1:
            lhs += cmath.exp(2j*cmath.pi*A*x/d)*cmath.exp(-2j*cmath.pi*k*x/(d*s))
        rhs = d*ramanujan(s,k) if ((k-A*s)%d==0) else 0j
        assert abs(lhs-rhs)<1e-8, (d,s,A,k,lhs,rhs)
        cases+=1
print('masked_finite_FT_cases',cases,'PASS')

# 2. Ramanujan divisor opening c_s(k)=sum_{e|(s,k)} e mu(s/e)
cases=0
for s in range(1,60):
  if mobius_squarefree(s)==0: continue
  for k in range(-100,101):
    rhs=0
    for e in range(1,s+1):
      if s%e==0 and k%e==0:
        rhs += e*mobius_squarefree(s//e)
    assert abs(ramanujan(s,k).real-rhs)<1e-8
    assert abs(ramanujan(s,k).imag)<1e-8
    cases+=1
print('ramanujan_opening_cases',cases,'PASS')

# 3. exact rank-one centering energy identity on distinct residues
cases=0
for d in [11,13,17,19,23]:
    U=[r for r in range(d) if gcd(r,d)==1]
    ph=len(U)
    for K in range(1,min(7,ph)):
        ks=U[:K]
        # deterministic complex coefficients
        a={k: complex(k+1, 2*k-1)/7 for k in ks}
        S=sum(a.values())
        lhs=0.0
        for r in U:
            D=sum(a[k]*((1 if r==k else 0)-1/ph) for k in ks)
            lhs += abs(D)**2
        rhs=sum(abs(z)**2 for z in a.values())-abs(S)**2/ph
        assert abs(lhs-rhs)<1e-10, (d,K,lhs,rhs)
        cases+=1
print('centering_energy_cases',cases,'PASS')

# 4. centered semiprime residue pairing equals direct incidence pairing
# toy units rather than primes; tests algebraic residue rewrite only.
cases=0
for d in [11,13,17]:
    units=[x for x in range(1,d) if gcd(x,d)==1]
    N=2
    F={r:0 for r in units}
    pairs=[]
    for p1 in units[:5]:
      for p2 in units[-5:]:
        r=(p1*p2)%d
        F[r]+=1
        pairs.append((p1,p2))
    T=len(pairs); ph=phi(d)
    for ks in [units[:3],units[2:6]]:
      a={k:Fraction(k+1,7) for k in ks}
      left=Fraction(0,1)
      right=Fraction(0,1)
      for k in ks:
        invk=pow(k,-1,d)
        target=(N*invk)%d
        left += a[k]*(Fraction(F[target],1)-Fraction(T,ph))
        inc=sum(1 for p1,p2 in pairs if (N-k*p1*p2)%d==0)
        right += a[k]*(Fraction(inc,1)-Fraction(T,ph))
      assert left==right,(d,ks,left,right)
      cases+=1
print('centered_incidence_rewrite_cases',cases,'PASS')
print('G937 EXACT DIAGNOSTICS PASS')
print('finite checks are diagnostic only')
