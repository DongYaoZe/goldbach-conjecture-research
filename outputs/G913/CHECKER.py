from fractions import Fraction as F
from math import gcd

# G913 finite/exponent diagnostics only.  They are not proofs of the asymptotic theorem.
lo, hi = F(9,16), F(7,12)

def exponents(beta):
    H = beta - F(1,2)
    R = 2*beta - 1
    G = F(3,2) - 2*beta
    D = 3*beta - F(3,2)
    P = beta
    return H,R,G,D,P

# Exact strict-strip margins used by G861/G724.
for beta in [lo + F(1,10000), F(17,30), F(4,7), hi - F(1,10000)]:
    H,R,G,D,P = exponents(beta)
    assert min(H,R,G,D) > 0
    assert 2*R-D == beta-F(1,2) > 0       # R^2>D, one-count per slope
    assert P-D == G > 0                    # D<P
    assert P-R == 1-beta > 0               # R<P
    assert P-G == D > 0                    # G<P
    assert P-H == F(1,2) > 0               # H<P
    assert G-D == 3-5*beta > 0             # D<G on beta<3/5
    assert P > F(1,2)                       # hard prime > sqrt(target)
    assert F(1,3) < D/P < F(3,7)            # G724 slope window
    assert 2*D-P < 0                        # D^2/P is power-small

# Endpoint value: 2D-P = 5 beta - 3, hence <= -1/12 as beta -> 7/12.
assert 5*hi-3 == -F(1,12)

# Globally valid off-shell Mobius projector, checked finitely.
def mobius(n):
    if n == 1:
        return 1
    m=n; p=2; parity=0
    while p*p <= m:
        if m%p==0:
            m//=p; parity ^= 1
            if m%p==0:
                return 0
            while m%p==0: m//=p
        p += 1
    if m>1: parity ^= 1
    return -1 if parity else 1

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

for A in range(1,70):
    for B in range(1,70):
        s=sum(mobius(d) for d in divisors(gcd(A,B)))
        assert s == (1 if gcd(A,B)==1 else 0)

# Incidence-only sharpening: if n prime, gcd(A,B)<n and gcd(A,B)|c*n, then gcd(A,B)|c.
primes=[5,7,11,13,17,19,23,29,31]
for n in primes:
    for A in range(1,n):
        for B in range(1,n):
            g=gcd(A,B)
            for c in range(1,5):
                if (c*n)%g==0:
                    assert c%g==0

# Prime diagonal obstruction on exact physical shell in the scale-separated regime:
# p(A-B)=c*n, n prime, p<n, p>|c| implies impossible because p cannot divide c*n.
for n in primes[3:]:
    for p in [q for q in primes if q<n]:
        for c in range(1,min(p,4)):
            assert (c*n)%p != 0

# Projective gcd restoration is harmonic, not polynomial.
for D in [10,100,1000,10000]:
    harmonic=sum(abs(mobius(d))/d for d in range(1,D+1))
    # Coarse deterministic bound sufficient for the diagnostic: <= 1+log D < 1+D^0.1 is not needed.
    import math
    assert harmonic <= 1+math.log(D)+1e-12

print('G913 diagnostics PASS')
print('strict beta strip:', lo, hi)
print('endpoint 2D-P exponent:', 5*hi-3)
print('global Mobius projector: PASS')
print('incidence gcd sharpening: PASS')
print('prime diagonal obstruction: PASS')
print('finite checks are diagnostic only')
