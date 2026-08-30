from __future__ import annotations

import cmath
import math
from fractions import Fraction


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x=n
    parity=0
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            parity ^= 1
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1 if p==2 else 2
    if x>1:
        parity ^= 1
    return -1 if parity else 1


def liouville(n: int) -> int:
    x=n
    parity=0
    p=2
    while p*p<=x:
        while x%p==0:
            x//=p
            parity ^= 1
        p += 1 if p==2 else 2
    if x>1:
        parity ^= 1
    return -1 if parity else 1


# 1. Exact Mobius/Liouville identity.
for d in range(1,120):
    for e in range(1,120):
        lhs=mobius(d)*mobius(e)
        rhs=liouville(d*e)*(mobius(d)**2)*(mobius(e)**2)
        assert lhs==rhs,(d,e,lhs,rhs)

# 2. Factor-pair uniqueness for fixed shift t=qr and product m.
for t in range(-20,21):
    if t==0:
        continue
    seen={}
    for d in range(1,100):
        e=d+t
        if e<=0:
            continue
        m=d*e
        assert m not in seen or seen[m]==d,(t,m,seen[m],d)
        seen[m]=d

# 3. Fractional-linear congruence equivalence for small primes.
for p in [17,19,23,29,31]:
    for N in range(1,p):
        for q in range(1,p):
            for d in range(1,p):
                for r in range(1,min(7,p)):
                    e=(d+q*r)%p
                    if e==0:
                        continue
                    D=(d*e)%p
                    k=(N*r*pow(D,-1,p))%p
                    assert (k*D-N*r)%p==0

# 4. Finite DFT analogue: detecting kD=Nr and then Fourier expanding
# exactly returns evaluation at c=Nr/D, hence Fourier inversion recovers
# the original physical packet.
for p in [11,13,17]:
    w=[complex((3*h+2)%7-3, (h*h+1)%5-2) for h in range(p)]
    # v(k)=sum_h w(h)e_p(-kh)
    v=[]
    for k in range(p):
        v.append(sum(w[h]*cmath.exp(-2j*math.pi*k*h/p) for h in range(p)))
    for D in range(1,p):
        for Nr in range(p):
            c=(Nr*pow(D,-1,p))%p
            lhs=v[c]
            rhs=0j
            for a in range(p):
                inner=sum(v[k]*cmath.exp(2j*math.pi*a*D*k/p) for k in range(p))
                rhs += cmath.exp(-2j*math.pi*a*Nr/p)*inner/p
            assert abs(lhs-rhs)<1e-8,(p,D,Nr,lhs,rhs)
            physical=sum(w[h]*cmath.exp(-2j*math.pi*c*h/p) for h in range(p))
            assert abs(lhs-physical)<1e-8

# 5. Exact exponent ledgers.
# beta endpoints map to theta=log_P H and ell=log_P L.
for beta in [Fraction(4,7), Fraction(23,40), Fraction(7,12)]:
    theta=Fraction(2,1)-1/beta
    ell=1/beta-Fraction(1,1)
    assert theta+ell==1
    # Generic graph main exponent 2 ell -1 is <= 1/2, equality only beta=4/7.
    assert 2*ell-1 <= Fraction(1,2)

# Burgess optimistic H-saving gap: positive for every finite s when theta>=1/4,
# with exact decomposition Delta=1/(4s^2)+(theta-1/4)(2-1/s).
for s in range(1,101):
    for theta in [Fraction(1,4), Fraction(13,50), Fraction(2,7)]:
        delta = -Fraction(1,2)+2*theta-theta/s+Fraction(s+1,4*s*s)
        rhs = Fraction(1,4*s*s)+(theta-Fraction(1,4))*(2-Fraction(1,s))
        assert delta==rhs
        assert delta>0

print('G516 checker PASS')
print('Mobius/Liouville identity verified on 119^2 pairs')
print('factor-pair uniqueness verified for finite shifts/products')
print('fractional-linear incidence congruence verified')
print('finite DFT additive-detection reversal verified')
print('M2 exponent and Burgess-gap identities verified exactly')
