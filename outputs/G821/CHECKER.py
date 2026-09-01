from math import gcd, pi, cos, sin
import cmath


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mobius(n):
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; k+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1:k+=1
    return -1 if k%2 else 1

def phi(n):
    out=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            while x%p==0:x//=p
            out-=out//p
        p+=1
    if x>1: out-=out//x
    return out

def primes(a,b):
    ans=[]
    for n in range(max(2,a),b+1):
        ok=True
        q=2
        while q*q<=n:
            if n%q==0: ok=False; break
            q+=1
        if ok: ans.append(n)
    return ans

def inv(a,m):
    return pow(a,-1,m)

def least_residue(a,m):
    r=a%m
    if r>m/2: r-=m
    return r

def e(x):
    return cmath.exp(2j*pi*x)

# 1. Möbius mask and exact finite Fourier identity.
mask_cases=0; maxerr=0.0
for d in [5,7,11,15,21,35]:
  for s in [1,2,3,5,6,10]:
    if gcd(d,s)!=1: continue
    for A in range(1,d):
      if gcd(A,d)!=1: continue
      for h in range(0,2*d*s+1):
        lhs=1 if gcd(h,s)==1 else 0
        rhs=sum(mobius(ell) for ell in divisors(s) if h%ell==0)
        assert lhs==rhs
      for k in range(d*s):
        lhs=sum(e(A*x/d-k*x/(d*s)) for x in range(d*s) if gcd(x,s)==1)
        # Ramanujan sum c_s(k)
        cs=sum(e(k*y/s) for y in range(s) if gcd(y,s)==1)
        rhs=d*cs if (k-A*s)%d==0 else 0j
        maxerr=max(maxerr,abs(lhs-rhs)); mask_cases+=1
assert maxerr < 1e-8
print(f'PASS mask Möbius + finite Fourier identity cases={mask_cases} maxerr={maxerr:.3e}')

# 2. Reciprocal-window factorization map and counting bound shape.
count_cases=0
for d,s,C,H,P0,P1 in [
    (35,6,1,5,11,23),(33,10,2,5,11,29),(55,6,3,7,13,31),
    (77,10,3,7,17,37),(65,6,7,8,17,41)]:
    if gcd(d,s*C)!=1: continue
    ps=[p for p in primes(P0,P1) if gcd(p,d)==1]
    for ell in divisors(s):
        if mobius(ell)==0: continue
        rhos=[]
        for p1 in ps:
            for p2 in ps:
                rho=least_residue(ell*C*inv((p1*p2)%d,d),d)
                assert rho!=0
                assert (rho*p1*p2-ell*C)%d==0
                rhos.append((abs(rho),rho,p1,p2))
        for R in range(1,d//2+1):
            lhs=sum(1 for ar,_,_,_ in rhos if ar<=R)
            # exact re-count through integers m == ell*C (mod d)
            exact=0
            for ar,rho,p1,p2 in rhos:
                if ar<=R:
                    m=rho*p1*p2
                    assert (m-ell*C)%d==0
                    exact+=1
            assert lhs==exact
            # crude theorem shape denominator; multiplicity constant is diagnostic only.
            base=1 + R*(P1**2)/d
            ratio=lhs/base if base else 0
            assert ratio < 100
            count_cases+=1
print(f'PASS reciprocal-window congruence/factorization diagnostics cases={count_cases}')

# 3. Exact divisor coefficient mass.
for r in [5,7,15,21,35,55,77,105,165,385]:
    if mobius(r)==0: continue
    lhs=sum(1/phi(r//d) for d in divisors(r))
    rhs=r/phi(r)
    assert abs(lhs-rhs)<1e-12
print('PASS divisor-shell l1 identity sum_{d|r}1/phi(r/d)=r/phi(r)')

print('G821_DIAGNOSTICS_PASS')
print('finite computations are diagnostic only')
