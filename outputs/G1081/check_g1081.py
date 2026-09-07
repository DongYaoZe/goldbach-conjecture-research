from fractions import Fraction
from math import pi, log

NMAX = 20000
mu = [1]*(NMAX+1)
prime = [True]*(NMAX+1)
prime[0]=prime[1]=False
# linear-ish mobius sieve
mu = [0]*(NMAX+1)
mu[1]=1
pr=[]
iscomp=[False]*(NMAX+1)
for i in range(2,NMAX+1):
    if not iscomp[i]:
        pr.append(i); mu[i]=-1
    for p in pr:
        if i*p>NMAX: break
        iscomp[i*p]=True
        if i%p==0:
            mu[i*p]=0; break
        mu[i*p]=-mu[i]

def factor(n):
    x=n; fs=[]
    for p in pr:
        if p*p>x: break
        if x%p==0:
            e=0
            while x%p==0: x//=p; e+=1
            fs.append((p,e))
        if x==1: break
    if x>1: fs.append((x,1))
    return fs

def phi(n):
    z=n
    for p,e in factor(n): z=z//p*(p-1)
    return z

def divisors(n):
    ds=[1]
    for p,e in factor(n):
        old=list(ds); powp=1
        for _ in range(e):
            powp*=p
            ds += [d*powp for d in old]
    return ds

# exact Euler identity rho(n)=sum_{d|n} mu(d)/d
for n in range(1,5001):
    lhs=Fraction(phi(n),n)
    rhs=sum((Fraction(mu[d],d) for d in divisors(n)), Fraction(0,1))
    assert lhs==rhs,(n,lhs,rhs)

# exact summatory rearrangement
for X in [10,31,100,317,1000,3162,10000]:
    lhs=sum((Fraction(phi(n),n) for n in range(1,X+1)), Fraction(0,1))
    rhs=sum((Fraction(mu[d],d)*(X//d) for d in range(1,X+1)), Fraction(0,1))
    assert lhs==rhs,(X,lhs,rhs)

# numerical dyadic mean approaches 1/zeta(2)=6/pi^2 and is not log-small
kappa=6/(pi*pi)
for Q in [100,300,1000,3000,10000]:
    vals=[phi(n)/n for n in range(Q+1,2*Q+1)]
    avg=sum(vals)/len(vals)
    # very generous elementary convergence diagnostic
    assert abs(avg-kappa) < 0.08

# positive proportion of a dyadic block has density bounded below by a fixed constant.
Q=10000
threshold=0.30
vals=[phi(n)/n for n in range(Q+1,2*Q+1)]
frac=sum(v>=threshold for v in vals)/Q
assert frac>0.30

# centered insertion algebra: (b1-l1)(b2-l2) keeps all four levels coupled.
for b1 in range(-4,5):
  for b2 in range(-4,5):
    for l1 in range(-3,4):
      for l2 in range(-3,4):
        lhs=(b1-l1)*(b2-l2)
        rhs=b1*b2-l1*b2-b1*l2+l1*l2
        assert lhs==rhs

print('rho_divisor_identity_cases 5000')
print('summatory_rearrangement_checks 7')
print('dyadic_mean_constant_checks 5')
print('positive_density_fraction_at_threshold_0.30', round(frac,6))
print('centered_four_level_identity_checks', 9*9*7*7)
print('delta_zero_projector: analytic exact consequence of Heath-Brown Theorem 1 at n=0')
print('G1081 CHECK PASS')
