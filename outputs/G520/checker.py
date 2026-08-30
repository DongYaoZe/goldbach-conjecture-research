from __future__ import annotations

from math import gcd, prod
from fractions import Fraction


def divisors(n: int):
    out=[]
    for d in range(1, int(n**0.5)+1):
        if n%d==0:
            out.append(d)
            if d*d!=n:
                out.append(n//d)
    return sorted(out)


def mobius(n: int) -> int:
    x=n
    p=2
    s=0
    while p*p<=x:
        if x%p==0:
            x//=p; s+=1
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1: s+=1
    return -1 if s%2 else 1


def prime_factors(n: int):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p += 1 if p==2 else 2
    if n>1: out.append(n)
    return out

# 1. C' = C/d divisor family has cardinality tau(C), with no useful lower bound.
for C in [2, 3, 5, 6, 12, 30, 210, 2310, 30030, 2**10, 3**8]:
    ds=divisors(C)
    targets={C//d for d in ds}
    assert len(targets)==len(ds)
print("DIVISOR_FAMILY_CHECK=PASS")

# 2. Exact pair-count upper bound for the d-layer.
#    If d | Bu and d | k, then d/gcd(B,d) | u.
checks=0
for B in range(1,13):
    for X in [20,37,64]:
        us=range(X,2*X)
        for K in [23,41,70]:
            ks=range(K,2*K)
            for d in range(1,25):
                r=d//gcd(B,d)
                exact=sum(1 for u in us for k in ks if gcd(B*u,k)==d)
                relaxed=sum(1 for u in us for k in ks if (B*u)%d==0 and k%d==0)
                assert exact<=relaxed
                nu=sum(1 for u in us if u%r==0)
                nk=sum(1 for k in ks if k%d==0)
                assert relaxed==nu*nk
                # elementary interval-count upper bound
                assert nu <= X//r + 2
                assert nk <= K//d + 2
                assert relaxed <= (X//r+2)*(K//d+2)
                checks += 1
print("PAIR_LAYER_CHECKS=", checks)

# 3. Main-term component proxy: pair density ~ (B,d)/d^2 and
#    t-length ~ d*Q/(B X), hence mass ratio to XY is ~(B,d)/d.
#    Check the algebra exactly as rational identities.
for B in range(1,20):
    for d in range(1,30):
        pair_density=Fraction(gcd(B,d), d*d)
        length_factor=Fraction(d,1)  # relative to Q/(BX)
        proxy=pair_density*length_factor
        assert proxy == Fraction(gcd(B,d),d)
print("COMPONENT_WEIGHT_IDENTITY=PASS")

# 4. d=1 exact density among a large dyadic box tends to the Euler product
#    prod_{p|B}(1-1/p) prod_{p\nmid B}(1-1/p^2).
#    Compare finite empirical density against truncated product; this is only a guardrail.
for B in [1,2,6,30]:
    X=1500; K=1700
    total=X*K
    good=sum(1 for u in range(X,2*X) for k in range(K,2*K) if gcd(B*u,k)==1)
    empirical=good/total
    primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
    pf=set(prime_factors(B))
    predicted=1.0
    for p in primes:
        predicted *= (1-1/p) if p in pf else (1-1/(p*p))
    # Tail and finite-interval effects are small enough for a coarse comparison.
    assert abs(empirical-predicted) < 0.04, (B, empirical, predicted)
    print("D1_DENSITY", B, round(empirical,6), round(predicted,6))

# 5. Guo one-conductor worst case: if q0 | C, then the selected target h=C
#    (the d=1 layer) satisfies q0/(q0,h)=1, hence is exceptional for any R>=1.
for q0 in [3,5,12,35,77]:
    for m in [1,2,7,13]:
        C=q0*m
        h=C
        quotient=q0//gcd(q0,h)
        assert quotient==1
print("ONE_CONDUCTOR_D1_WORST_CASE=PASS")

# 6. Cardinality-only exceptional-set bounds cannot force a good sparse family
#    unless selected cardinality exceeds bad cardinality.  Construct a legal bad
#    set containing the entire selected divisor family whenever the budget permits it.
for C in [2*3*5*7*11, 2**12, 3**9]:
    selected={C//d for d in divisors(C)}
    budget=len(selected)
    bad=set(selected)
    assert len(bad)<=budget and selected<=bad
print("CARDINALITY_NO_TRANSVERSALITY=PASS")

print("ALL_ASSERTIONS_PASSED")
