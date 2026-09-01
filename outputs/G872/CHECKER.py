from __future__ import annotations
import cmath, math, random
from fractions import Fraction

def primes_of(n):
    ps=[]; p=2
    while p*p<=n:
        if n%p==0:
            ps.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:ps.append(n)
    return ps

def mu(n):
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; k+=1
            if x%p==0:return 0
            while x%p==0:x//=p
        p+=1
    if x>1:k+=1
    return -1 if k%2 else 1

def phi(n):
    ans=n
    for p in primes_of(n): ans=ans//p*(p-1)
    return ans

def units(n): return [a for a in range(n) if math.gcd(a,n)==1]
def ein(n,a): return cmath.exp(2j*math.pi*(a%n)/n)
def inv(a,n): return pow(a,-1,n)
def S(m,n,c): return sum(ein(c,m*inv(x,c)+n*x) for x in units(c))

# 1. Kloosterman completion and exact uncompletion: the cross-level geometric packet
# returns the original reciprocal phase if the auxiliary additive b-vector is summed exactly.
cases=0; err=0.0
for d in [3,5,7,15,21,35]:
    for h in range(1,min(d,7)):
        for u in units(d)[:min(8,len(units(d)))]:
            lhs=ein(d,h*inv(u,d))
            rhs=sum(S(h,b,d)*ein(d,-b*u) for b in range(d))/d
            err=max(err,abs(lhs-rhs)); cases+=1
assert err<1e-9
print(f'PASS completion-uncompletion cases={cases} maxerr={err:.3e}')

# 2. Direct-sum sign blindness. Multiplication by squarefree Mobius level signs is unitary,
# and positive Cauchy norms are exactly unchanged.
rng=random.Random(872)
for trial in range(200):
    ds=[d for d in range(3,70) if mu(d)!=0]
    xs={d: complex(rng.uniform(-2,2),rng.uniform(-2,2)) for d in ds}
    ys={d: complex(rng.uniform(-2,2),rng.uniform(-2,2)) for d in ds}
    nx=sum(abs(z)**2 for z in xs.values())
    nmx=sum(abs(mu(d)*xs[d])**2 for d in ds)
    ny=sum(abs(z)**2 for z in ys.values())
    assert abs(nx-nmx)<1e-10
    # Cauchy majorant ignores level signs identically.
    maj=(nx*ny)**0.5
    signed=abs(sum(mu(d)*xs[d]*ys[d].conjugate() for d in ds))
    assert signed<=maj+1e-9
print('PASS direct-sum Mobius-unitary invariance trials=200')

# 3. G790/G795 squarefree shell coefficient factorization mu(vd)/phi(v)
# = mu(v)mu(d)/phi(v) on coprime squarefree states.
cases=0
for v in range(1,40):
  if mu(v)==0: continue
  for d in range(1,50):
    if mu(d)==0 or math.gcd(v,d)!=1: continue
    a=Fraction(mu(v*d),phi(v))
    b=Fraction(mu(v)*mu(d),phi(v))
    assert a==b; cases+=1
print(f'PASS shell sign factorization cases={cases}')

# 4. Centering has zero mass exactly on the reduced residue group.
cases=0; err=0.0
for d in [5,7,15,21,35]:
    U=units(d)
    vals={r: (3*r*r+2*r+1)%11 - 5 for r in U}
    mean=sum(vals.values())/len(U)
    total=sum(vals[r]-mean for r in U)
    err=max(err,abs(total)); cases+=1
assert err<1e-9
print(f'PASS reduced-residue centering cases={cases} maxerr={err:.3e}')

print('G872 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)')
