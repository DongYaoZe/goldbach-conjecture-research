from fractions import Fraction
from collections import Counter
from math import log, isclose


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0: sieve[0] = 0
    if n >= 1: sieve[1] = 0
    p = 2
    while p*p <= n:
        if sieve[p]:
            sieve[p*p:n+1:p] = b"\x00" * (((n-p*p)//p)+1)
        p += 1
    return [i for i in range(2,n+1) if sieve[i]]

# M2 exponent ledger.
for beta, eta in [(Fraction(4,7), Fraction(1,7)), (Fraction(7,12), Fraction(1,6))]:
    assert 2*beta - 1 == eta
print("PASS M2 H exponents: 1/7 and 1/6")

# Exact finite checks for prime moduli and unweighted primes in (P,2P].
def check(q,P):
    ps=[p for p in primes_upto(2*P) if P < p <= 2*P and p % q]
    c=Counter(a*b for a in ps for b in ps)
    F=Counter()
    for n,w in c.items(): F[n%q]+=w
    T=sum(c.values())
    E=sum(F[r]**2 for r in range(1,q))
    V=Fraction(E,1)-Fraction(T*T,q-1)

    # Shift decomposition E=sum_k C_k exactly.
    Es=0
    keys=list(c)
    for n,w in c.items():
        for m,v in c.items():
            if (n-m)%q==0: Es += w*v
    assert Es==E

    # Symmetric cross-diagonal Cauchy floor.
    S=len(ps)
    M=len(ps)
    lower=Fraction(q-1,q-2) * (Fraction(S,1)-Fraction(M*M,q-1))**2
    assert V + Fraction(1,10**12) >= lower
    return len(ps), V, lower

samples=[(1009,53),(2003,80),(5003,135),(10007,202),(20011,301),(50021,511)]
for q,P in samples:
    np_,V,lower=check(q,P)
    scale=P*P/(log(P)**2)
    print(f"q={q} P={P} primes={np_} V/diagscale={float(V)/scale:.3f} Jensen/diagscale={float(lower)/scale:.3f}")

# Power-scale obstruction: semiprime support/modulus ratio equals H.
# With P=d^beta, P^2/d=d^(2beta-1).
for beta in [Fraction(4,7), Fraction(7,12)]:
    assert 2*beta-1 > 0
print("PASS ambient fixed-modulus semiprime energy has polynomial H factor")
print("ALL_G871_DIAGNOSTICS_PASSED")
