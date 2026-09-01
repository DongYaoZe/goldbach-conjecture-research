from fractions import Fraction
from math import prod, gcd, exp, pi
from cmath import exp as cexp


def primes_upto(n):
    ps=[]
    for x in range(2,n+1):
        if all(x%p for p in ps if p*p<=x): ps.append(x)
    return ps


def factor(n):
    d={}
    x=abs(n)
    p=2
    while p*p<=x:
        while x%p==0:
            d[p]=d.get(p,0)+1; x//=p
        p+=1
    if x>1:d[x]=d.get(x,0)+1
    return d


def F_frac(n):
    z=Fraction(1,1)
    for p in factor(n):
        if p>2:
            z*=Fraction(p-1,p-2)
    return z


def lambda_frac(d):
    fs=factor(d)
    if any(e>1 for e in fs.values()) or 2 in fs: return Fraction(0,1)
    z=Fraction(1,1)
    for p in fs: z*=Fraction(1,p-2)
    return z


def divisors(n):
    ds=[1]
    for p,e in factor(n).items():
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)

# 1. Exact F divisor expansion.
for n in range(1,300):
    rhs=sum((lambda_frac(d) for d in divisors(n)), Fraction(0,1))
    assert rhs==F_frac(n),(n,rhs,F_frac(n))
print('PASS exact F divisor expansion for n<300')

# 2. Primitive Ramanujan covariance and local constant projection.
for ell in [3,5,7,11,13,17,19]:
    vals=[]
    fvals=[]
    t=Fraction(ell-1,ell-2)
    for a in range(ell):
        for b in range(ell):
            if a==0 and b==0: continue
            ca=(ell-1 if a==0 else -1)
            cb=(ell-1 if b==0 else -1)
            vals.append(ca*cb)
            fa=(t if a==0 else Fraction(1,1))
            fb=(t if b==0 else Fraction(1,1))
            fvals.append(fa*fb)
    cov=Fraction(sum(vals),len(vals))
    assert cov==Fraction(-(ell-1),ell+1),(ell,cov)
    Ef=sum(fvals,Fraction(0,1))/len(fvals)
    generic=Fraction(ell*(ell-2),(ell-1)**2)
    assert generic*Ef==Fraction(ell*ell,ell*ell-1),(ell,Ef,generic*Ef)
print('PASS primitive Ramanujan covariance and local mean for sample odd primes')

# 3. Abel residue-sampling inequality on deterministic smooth complex sequences.
for H in [40,80,160]:
    seq=[]
    for a in range(1,H+1):
        x=a/H
        # smooth complex test, deliberately non-zero mean
        z=(1+x+x*x)*cexp(2j*pi*(0.17*x+0.03*x*x))
        seq.append(z)
    sup=max(abs(z) for z in seq)
    var=sum(abs(seq[i+1]-seq[i]) for i in range(len(seq)-1))
    BV=sup+var
    for m in range(1,16):
        sm=sum(seq[a-1] for a in range(1,H+1) if a%m==0)
        tot=sum(seq)/m
        disc=abs(sm-tot)
        assert disc <= BV+1e-10,(H,m,disc,BV)
print('PASS finite Abel residue-sampling diagnostics')

# 4. Toy strict-window product compression is injective.
As=list(range(2,10))
Rs=[53,59,61,67,71,73,79]
Ps=[211,223,227,229,233,239,241]
seen={}
for a in As:
    for r in Rs:
        for p in Ps:
            m=a*r*p
            tup=(a,r,p)
            assert m not in seen or seen[m]==tup,(m,seen[m],tup)
            seen[m]=tup
print('PASS toy product-compression injectivity on separated windows')

# 5. Exact compressed determinant identity is tautological on many tuples.
cases=0
for a1 in As[:4]:
  for a2 in As[1:5]:
    for r1 in Rs[:3]:
      for r2 in Rs[3:6]:
        for p1 in Ps[:3]:
          for p2 in Ps[3:6]:
            lhs=a2*r1*p1-a1*r2*p2
            m1=a2*r1*p1; m2=a1*r2*p2
            assert lhs==m1-m2
            cases+=1
print(f'PASS compressed determinant identity: {cases} exact tuples')

print('ALL G866 DIAGNOSTICS PASS')
