from fractions import Fraction
from math import gcd

# Exact exponent ledger on 4/7 < beta < 7/12.
count = 0
for den in range(50, 401):
    for num in range(1, den):
        b = Fraction(num, den)
        if not (Fraction(4,7) < b < Fraction(7,12)):
            continue
        count += 1
        Q = Fraction(1,2)
        P = b/2
        H = b-Fraction(1,2)
        L = Fraction(1-b,2)
        assert 2*P == Q+H
        assert L == Q-P == P-H
        assert L > H
        # h-Poisson off-diagonal energy excess relative to diagonal.
        # Eneq exponent = H+P+Q+2L; Ediag = 2P+H+Q.
        assert (H+P+Q+2*L) - (2*P+H+Q) == L-H
        # Global Cauchy produces final sqrt(H) excess over Q^2 H.
        Eneq = H+P+Q+2*L
        B = (3*P+H+Eneq)/2
        target = 2*Q+H
        assert B-target == H/2
        # After original H^{-1} Route125 prefactor, still sqrt(H) over N=Q^2.
        assert (B-H) - 2*Q == H/2

# Exact modular condition check: k == Nr/D mod p iff p | Nr-kD.
def inv(a,p):
    return pow(a,-1,p)

primes = [11,13,17,19,23,29,31,37,41,43]
mod_checks = 0
for p in primes:
    for N in range(40,80,2):
        if N % p == 0:
            continue
        for q in primes:
            if q == p:
                continue
            for d in range(7,20):
                for r in range(-3,4):
                    if r == 0:
                        continue
                    d2 = d+q*r
                    if d2 <= 0 or d%p==0 or d2%p==0:
                        continue
                    D=d*d2
                    c=(N*r*inv(D%p,p))%p
                    for k in range(-5,6):
                        lhs=(k-c)%p==0
                        rhs=(N*r-k*D)%p==0
                        assert lhs==rhs
                        mod_checks += 1

# F=0 resonance lemma: if Nr = k d(d+qr), then d/gcd(d,N) | r.
res_checks=0
for N in range(20,101,2):
    for q in range(2,20):
        for d in range(2,30):
            for r in range(-10,11):
                if r==0:
                    continue
                d2=d+q*r
                if d2<=0:
                    continue
                D=d*d2
                for k in range(-10,11):
                    if k==0:
                        continue
                    if N*r==k*D:
                        g=gcd(d,N)
                        assert r % (d//g)==0
                        assert g*abs(r) >= d
                        # Post-blind comparison parametrization: k=g1*k0, r=g1*r0.
                        g1=gcd(abs(k),abs(r))
                        k0=k//g1
                        r0=r//g1
                        assert N % abs(k0) == 0
                        assert (d*d) % abs(r0) == 0
                        res_checks += 1

print(f"beta cells checked: {count}")
print(f"modular dual-condition checks: {mod_checks}")
print(f"F=0 resonance checks: {res_checks}")
print("ALL ASSERTIONS PASSED")
