from fractions import Fraction as F
from itertools import product
import cmath, math

# ---------- exponent ledger ----------
lo=F(4,7); hi=F(7,12)
for beta in [lo, F(23,40), hi]:
    h=beta-F(1,2)
    kmax=7*beta-4
    # choose legal kappa examples including 0 and interior when positive
    vals=[F(0)]
    if kmax>0: vals += [kmax/2, kmax]
    for kap in vals:
        L=F(1)-beta              # Q/H
        T2=h-kap                 # H/K
        X=F(1,2)+kap             # P*T1 = QK
        A=L+T2                   # ell*t2
        B=X                      # p*t1
        M=beta
        critical=beta+F(1,2)     # Q^2 H
        count=h+L+M              # H * (Q/H) * M
        assert A == F(1,2)-kap
        assert B == F(1,2)+kap
        assert A+B == 1
        assert count == critical
        # fixed-order primitive character raw exponent
        fixed_order=2*beta-F(1,4) # Q^(3/2) H^2
        assert fixed_order-critical == beta-F(3,4)
        assert beta-F(3,4) <= -F(1,6)
print('exponent ledger: PASS')

# Projector quotient block E=N^gamma gives critical-gamma by h-Poisson counting.
for beta in [F(4,7),F(23,40),F(7,12)]:
    h=beta-F(1,2)
    for gamma in [F(0),F(1,100),F(1,20)]:
        # #e E * 1/e coefficient cancel; ell length d/H = Q/(E H)
        block = (gamma-gamma)+(F(1,2)-gamma-h)+beta+h
        assert block == beta+F(1,2)-gamma
print('projector quotient block ledger: PASS')

# ---------- elementary arithmetic ----------
def mobius(n):
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: mu=-mu
    return mu

def phi(n):
    out=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: out=out//x*(x-1)
    return out

def pf(n):
    ps=[]; x=n; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; ps.append(p)
            assert x%p
        p += 1 if p==2 else 2
    if x>1: ps.append(x)
    return ps

def proot(p):
    fac=[]; x=p-1; z=2
    while z*z<=x:
        if x%z==0:
            fac.append(z)
            while x%z==0: x//=z
        z+=1
    if x>1: fac.append(x)
    for g in range(2,p):
        if all(pow(g,(p-1)//z,p)!=1 for z in fac): return g
    raise RuntimeError

def logtab(p):
    g=proot(p); tab={}; y=1
    for j in range(p-1): tab[y]=j; y=y*g%p
    return tab

def primitive_chars_sf(q):
    ps=pf(q); tabs={p:logtab(p) for p in ps}
    # local nonprincipal characters at every prime factor => full conductor q
    for ks in product(*[range(1,p-1) for p in ps]):
        def chi(a,ks=ks):
            z=1+0j
            for p,k in zip(ps,ks):
                aa=a%p
                if aa==0: return 0j
                z*=cmath.exp(2j*math.pi*k*tabs[p][aa]/(p-1))
            return z
        yield chi

def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def e(n,a): return cmath.exp(2j*math.pi*(a%n)/n)
def inv(a,n): return pow(a,-1,n)

# Exact primitive Gauss projector including physical mu(q).
maxerr=0.0; checks=0
for q in [15,21,35,55,65,77]:
    chars=list(primitive_chars_sf(q))
    units=[a for a in range(1,q) if math.gcd(a,q)==1]
    for A in units[:5]:
      for B in units[-5:]:
        lhs=0j
        for chi in chars:
            tau=sum(chi(x)*e(q,x) for x in units)
            lhs += tau*chi(B)*chi(A).conjugate()
        lhs *= mobius(q)/phi(q)
        rhs=0j
        for d in divisors(q):
            m=q//d
            phase=1+0j if d==1 else e(d,A*inv((m*B)%d,d))
            rhs += mobius(d)*mobius(m)/phi(m)*phase
        err=abs(lhs-rhs); maxerr=max(maxerr,err)
        assert err<2e-9,(q,A,B,lhs,rhs,err)
        checks+=1
print('primitive signed Gauss projector checks:',checks,'maxerr',maxerr)

# Determinant equivalence: q | ell*p*t1*t2 - N  iff  a*b-q*r=N with a=ell*t2, b=p*t1.
det_checks=0
for N in [1000,1012,1030]:
  for q in [29,31,37,41]:
    for p,t1,t2 in [(11,13,17),(13,17,19),(17,19,23)]:
      m=p*t1*t2
      if math.gcd(m,q)!=1: continue
      ell0=(N*inv(m,q))%q
      for ell in [ell0,ell0-q,ell0+q]:
        D=ell*m-N
        assert D%q==0
        r=D//q; a=ell*t2; b=p*t1
        assert a*b-q*r==N
        det_checks+=1
print('determinant reassembly checks:',det_checks)
print('ALL G514 CHECKS PASSED')
