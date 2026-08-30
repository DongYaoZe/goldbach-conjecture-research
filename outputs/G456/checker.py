from math import gcd, isqrt, log
from fractions import Fraction


def mobius(n):
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; k+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: k+=1
    return -1 if k%2 else 1

def phi(n):
    x=n; out=n; p=2
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: out=out//x*(x-1)
    return out

# Exact squarefree conductor-lift weight factorization guardrail.
checks=0
for E in range(1,1000):
    if mobius(E)==0: continue
    for r in range(1,E+1):
        if E%r: continue
        s=E//r
        if gcd(r,s)!=1: continue
        lhs=Fraction(mobius(E),phi(E))
        rhs=Fraction(mobius(r),phi(r))*Fraction(mobius(s),phi(s))
        assert lhs==rhs
        checks+=1
print('WEIGHT_FACTORIZATION_CHECKS=',checks)

# Dyadic absolute lift mass sum 1/phi(s) is numerically O(1), consistent with theorem use.
for S in [10,100,1000,10000,100000]:
    val=sum(1/phi(s) for s in range(S,2*S+1))
    print('DYADIC_INVPHI',S,round(val,6))
    assert val < 10

# Power-scale corridor nonempty iff 0<x<y.
pts=0
for den in range(2,31):
    for ix in range(0,den+1):
        for iy in range(0,den+1):
            x=Fraction(ix,den); y=Fraction(iy,den)
            lo=max(x,y/2); hi=(x+y)/2
            assert (hi>lo) == (x>0 and x<y)
            pts+=1
print('POWER_CORRIDOR_CHECKS=',pts)

# Algebraic relative large-sieve majorant: exact expansion upper bound.
# sqrt((X+R^2)(Y+R^2))/(R sqrt(XY)) <= 1/R+1/sqrtX+1/sqrtY+R/sqrtXY.
# Verify numerically on a broad grid.
import math
for X in [2,5,10,100,1e4]:
    for Y in [2,7,30,1000,1e5]:
        for R in [1,2,5,20,100,1000]:
            lhs=math.sqrt((X+R*R)*(Y+R*R))/(R*math.sqrt(X*Y))
            rhs=1/R+1/math.sqrt(X)+1/math.sqrt(Y)+R/math.sqrt(X*Y)
            assert lhs <= rhs + 1e-12
print('LS_NORMALIZATION_GRID=PASS')

# Exact log-gate nonemptiness implications in symbolic exponent form are recorded in RESULT.
print('ALL_ASSERTIONS_PASSED')
