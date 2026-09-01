from fractions import Fraction
from math import gcd, prod
import cmath


def primes_of(n):
    out=[]
    d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0:n//=d
        d+=1
    if n>1: out.append(n)
    return out

def is_squarefree(n):
    for p in primes_of(n):
        if n%(p*p)==0:return False
    return True

def mu(n):
    if not is_squarefree(n): return 0
    return -1 if len(primes_of(n))%2 else 1

def phi(n):
    z=n
    for p in primes_of(n): z=z//p*(p-1)
    return z

def divisors(n):
    ds=[]
    for d in range(1,n+1):
        if n%d==0: ds.append(d)
    return ds

def ramanujan(s,k):
    # exact squarefree formula, but computed directly for diagnostic independence
    return sum(cmath.exp(2j*cmath.pi*k*a/s) for a in range(s) if gcd(a,s)==1)

# 1. Mask-aware finite Fourier identity used before Poisson.
fft_cases=0
maxerr=0.0
for s in [1,3,5]:
  for D in [1,7,11]:
    if gcd(s,D)!=1: continue
    M=s*D
    for A in range(D):
      if D>1 and gcd(A,D)!=1: continue
      for k in range(M):
        lhs=sum(cmath.exp(2j*cmath.pi*A*x/D)*cmath.exp(-2j*cmath.pi*k*x/M)
                for x in range(M) if gcd(x,s)==1)
        rhs=(D*ramanujan(s,k)) if ((k-A*s)%D==0) else 0
        err=abs(lhs-rhs)
        maxerr=max(maxerr,err)
        assert err<1e-8,(s,D,A,k,lhs,rhs)
        fft_cases+=1

# 2. G790 post-h-Poisson coefficient = G718 omega_{v,w}.
coef_cases=0
for v in [1,3,5,15]:
  for D in [1,7,11,77]:
    if gcd(v,D)!=1: continue
    r=v*D
    if not is_squarefree(r): continue
    for g in [1,13]:
      for w in [1,17,19]:
        s=g*w
        if not is_squarefree(s) or gcd(s,r)!=1 or gcd(g,w)!=1: continue
        # choose ell coprime to wD and k=g ell
        for ell in [1,2,23]:
          if gcd(ell,w*D)!=1: continue
          k=g*ell
          # direct G790+mask coefficient after external 1/phi(s), common H removed
          csk=round(ramanujan(s,k).real)
          left=Fraction(mu(r)*csk, s*phi(s)*phi(v))
          G=v*g
          R0=w*D
          right=Fraction(mu(R0),G)*Fraction(mu(v)*v, w*phi(v)*phi(w))
          assert left==right,(v,D,g,w,ell,left,right)
          q=s*r
          j=v*k
          assert gcd(q,j)==G,(q,j,gcd(q,j),G)
          assert q//gcd(q,j)==R0
          assert D==(q//gcd(q,j))//w
          coef_cases+=1

# 3. Active-subset identity on true incidence modulus D.
active_cases=0
for D in [3,5,7,15,21,35,105]:
  if not is_squarefree(D): continue
  for M in range(-2*D,2*D+1):
    if gcd(M,D)!=1 and False:
      pass
    lhs=Fraction(mu(D),1)*(Fraction(1,1) if M%D==0 else Fraction(0,1)-Fraction(0,1))
    lhs=Fraction(mu(D),1)*((Fraction(1,1) if M%D==0 else Fraction(0,1))-Fraction(1,phi(D)))
    rhs=Fraction(0,1)
    for x in divisors(D):
      if x==1: continue
      y=D//x
      delta=Fraction(1,1)
      for p in primes_of(x):
        delta*= (Fraction(1,1) if M%p==0 else Fraction(0,1))-Fraction(1,p-1)
      rhs += Fraction(mu(x),1)*delta*Fraction(mu(y),phi(y))
    assert lhs==rhs,(D,M,lhs,rhs)
    active_cases+=1

# 4. Clean/full descendant collar algebra: q/(Gamma*x)=tcwy.
collar_cases=0
for A in [1,3]:
  for t in [1,5]:
    for c in [1,7]:
      for v in [1,11]:
        for g in [1,13]:
          for w in [1,17]:
            for x in [3,19]:
              for y in [1,23]:
                vals=[z for z in [A,t,c,v,g,w,x,y] if z>1]
                # only pairwise coprime squarefree sample states
                ok=True
                for i,z in enumerate(vals):
                  if not is_squarefree(z):ok=False
                  for zz in vals[:i]:
                    if gcd(z,zz)!=1:ok=False
                if not ok: continue
                Gamma=A*v*g
                q=Gamma*t*c*w*x*y
                assert Fraction(q,Gamma*x)==t*c*w*y
                collar_cases+=1

print(f'PASS masked finite Fourier cases={fft_cases} maxerr={maxerr:.3e}')
print(f'PASS G790-to-G718 coefficient/gcd cases={coef_cases}')
print(f'PASS active-subset identities={active_cases}')
print(f'PASS collar algebra cases={collar_cases}')
print('G822 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)')
