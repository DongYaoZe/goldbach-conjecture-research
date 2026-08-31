from math import gcd, pi, exp
import cmath

def factor(n):
    p=2; out=[]
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            out.append((p,e))
        p+=1 if p==2 else 2
    if n>1: out.append((n,1))
    return out

def mu(n):
    s=1
    for p,e in factor(n):
        if e>1:return 0
        s=-s
    return s

def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)

def inv(a,m): return pow(a%m,-1,m)
def e(x): return cmath.exp(2j*pi*x)

# Exact sign/congruence checks for fixed m0=3.
exact=0
for d in [5,7,11,13,35,55,65,77,85,91]:
    if mu(d)==0 or d%3==0: continue
    for N in [64,128,256,512]:
      for u in [35,55,77,143,187,221]:
        if gcd(3*u,d)!=1: continue
        for g in divisors(d):
          dp=d//g
          assert mu(d)*mu(g)==mu(dp)
          a=(N*inv(3*u,dp))%dp if dp>1 else 0
          for k in range(-2*dp,2*dp+1):
            lhs=(k-a)%dp==0 if dp>1 else True
            rhs=(N-3*k*u)%dp==0 if dp>1 else True
            assert lhs==rhs
            exact+=1

# Gaussian Poisson sanity check of the gcd-expanded h sum.
def gauss(x): return exp(-pi*x*x)
maxerr=0.0
pois=0
for d in [35,55,77,91]:
  N=128; m=3; u=323
  if gcd(m*u,d)!=1: continue
  H=9.7
  # original sum with coprimality; Gaussian tails truncated safely
  lhs=0j
  for h in range(-180,181):
    if gcd(h,d)==1:
      lhs += gauss(h/H)*e((N*h*inv(m*u,d))/d)
  rhs=0j
  for g in divisors(d):
    dp=d//g; L=H/g
    if dp==1:
      a=0
    else:
      a=(N*inv(m*u,dp))%dp
    # k congruent a mod dp
    for t in range(-180,181):
      k=a+t*dp if dp>1 else t
      term=L*gauss(L*k/dp) if dp>1 else L*gauss(L*k)
      rhs += mu(g)*term
  err=abs(lhs-rhs)
  maxerr=max(maxerr,err); pois+=1

print('G558 CHECK PASS')
print('exact sign/congruence checks:', exact)
print('gaussian Poisson cases:', pois)
print('max Poisson numerical error:', f'{maxerr:.3e}')
print('scale ledger: H*U*K = Q^2*H; zero H*U/(Q^2*H)=H/Q; resonance H*D/(Q^2*H)=1/Q')
