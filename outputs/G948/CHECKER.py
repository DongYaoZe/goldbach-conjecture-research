#!/usr/bin/env python3
import itertools
import math
import random
from fractions import Fraction


def prime_factors(n):
    n=abs(n)
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p += 1 if p==2 else 2
    if n>1:
        out.append(n)
    return out


def mobius_squarefree_from_primes(ps):
    return -1 if len(ps)%2 else 1


def legal_assignments(primes):
    # state 0: neither, 1: d, 2: e
    for states in itertools.product((0,1,2), repeat=len(primes)):
        d=e=1
        for p,s in zip(primes,states):
            if s==1:
                d*=p
            elif s==2:
                e*=p
        yield d,e


def mu(n):
    ps=prime_factors(n)
    prod=1
    x=n
    for p in ps:
        if x%(p*p)==0:
            return 0
        prod*=-1
    return prod


def von_mangoldt_squarefree(q):
    if q<=1:
        return 0.0
    ps=prime_factors(q)
    return math.log(ps[0]) if len(ps)==1 and q==ps[0] else 0.0


def divisors_squarefree(q):
    ps=prime_factors(q)
    for mask in range(1<<len(ps)):
        d=1
        for i,p in enumerate(ps):
            if mask>>i & 1:
                d*=p
        yield d

# 1. Exact Euler product at exponent 1.
for primes in ([2],[2,3],[2,3,5],[3,5,7,11]):
    s=sum(Fraction(1,d*e) for d,e in legal_assignments(primes))
    rhs=Fraction(1,1)
    for p in primes:
        rhs *= Fraction(p+2,p)
    assert s==rhs, (primes,s,rhs)
print('PASS exact three-way target-state Euler product')

# 2. Rankin tail inequality on finite squarefree targets.
rng=random.Random(948)
checks=0
for primes in ([2,3,5],[2,5,11],[3,7,13],[2,3,5,7],[5,7,11,13]):
    pairs=list(legal_assignments(primes))
    for theta in (0.1,0.2,0.4):
        prod=1.0
        for p in primes:
            prod *= 1.0 + 2.0*p**(-1.0+theta)
        maxq=max(d*e for d,e in pairs)
        for H in range(1,maxq+2):
            lhs=sum(1.0/(d*e) for d,e in pairs if d*e>=H)
            rhs=(H**(-theta))*prod
            assert lhs <= rhs + 1e-12, (primes,theta,H,lhs,rhs)
            checks += 1
print('PASS Rankin target-gcd tail checks=',checks)

# 3. Threshold identity H=exp(D ell^2) => H^(-1/ell)=L^(-D).
for L in (1e3,1e6,1e12,1e30):
    ell=math.log(L)
    for D in (2.0,7.0,19.0):
        logH=D*ell*ell
        # Compare in logarithms to avoid overflow.
        lhs_log=-logH/ell
        rhs_log=-D*math.log(L)
        assert abs(lhs_log-rhs_log) < 1e-10*max(1.0,abs(rhs_log))
print('PASS subpower threshold logarithmic identity')

# 4. Exact squarefree center Walsh identity.
for q in (1,2,3,5,6,10,15,30,42,66):
    ps=prime_factors(q)
    if q>1 and math.prod(ps)!=q:
        continue
    for k2 in (1,2,7,19):
        lhs=0.0
        for e in divisors_squarefree(q):
            lhs += mu(e)*math.log(e*k2)
        rhs=(math.log(k2) if q==1 else 0.0)-von_mangoldt_squarefree(q)
        assert abs(lhs-rhs) < 1e-11, (q,k2,lhs,rhs)
print('PASS squarefree Walsh-center identity')

print('G948_CHECKER=PASS')
