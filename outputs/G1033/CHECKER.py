from math import gcd, isclose
from cmath import exp, pi
from random import Random

# G1033 finite diagnostics only.  No finite computation proves the asymptotic theorem.

def is_prime(n):
    if n < 2: return False
    d = 2
    while d*d <= n:
        if n % d == 0: return False
        d += 1
    return True

# 1. Toy strict-scale zero-shift rigidity: q_i=r_i p_i with h smaller than r and
#    disjoint residual/giant prime boxes.  Equality h2*q1=h1*q2 should be diagonal.
res_primes = [p for p in range(11, 24) if is_prime(p)]
giant_primes = [p for p in range(31, 48) if is_prime(p)]
hs = list(range(1, 10))  # h < every residual prime
zero_checks = 0
for r1 in res_primes:
    for p1 in giant_primes:
        q1 = r1*p1
        for r2 in res_primes:
            for p2 in giant_primes:
                q2 = r2*p2
                for h1 in hs:
                    for h2 in hs:
                        if h2*q1 == h1*q2:
                            assert (h1,r1,p1) == (h2,r2,p2)
                            zero_checks += 1

# 2. Exact gcd descent: if h2*q1-h1*q2=k*n and e=gcd(h1,h2), then e|k
# whenever gcd(e,n)=1.  In the project strict packet n exceeds h_i, hence gcd(e,n)=1.
nonzero_checks = 0
for n in [101,103,107,109]:
    for h1 in range(1,13):
        for h2 in range(1,13):
            e = gcd(h1,h2)
            assert gcd(e,n) == 1
            for q1 in [11*31, 13*37, 17*41]:
                for q2 in [19*43, 23*47, 11*37]:
                    delta = h2*q1-h1*q2
                    if delta and delta % n == 0:
                        k = delta//n
                        assert k % e == 0
                        c = k//e
                        a1,a2 = h1//e,h2//e
                        assert gcd(a1,a2)==1
                        assert a2*q1-a1*q2 == c*n
                        nonzero_checks += 1

# 3. One-side principalization. For a unit frequency b mod D, restricting a to
# multiples of m makes exp(2*pi*i*b*a/D) identically 1 iff D|m.
principal_checks = 0
for D in range(2,18):
    for b in range(1,D):
        if gcd(b,D)!=1: continue
        for m in range(1,30):
            vals = [exp(2j*pi*b*(m*t)/D) for t in range(1,D+1)]
            constant_one = all(abs(z-1)<1e-9 for z in vals)
            assert constant_one == (m % D == 0)
            principal_checks += 1

# 4. Simultaneous principal condition for both material sides.
simul_checks = 0
for s in range(2,20):
    for m1 in range(1,30):
        for m2 in range(1,30):
            simultaneous = (m1 % s == 0 and m2 % s == 0)
            # unit frequencies 1 mod s suffice to test principality
            v1 = [exp(2j*pi*(m1*t)/s) for t in range(1,s+1)]
            v2 = [exp(2j*pi*(m2*t)/s) for t in range(1,s+1)]
            test = all(abs(z-1)<1e-9 for z in v1) and all(abs(z-1)<1e-9 for z in v2)
            assert test == simultaneous
            simul_checks += 1

# 5. Hermitian orientation adds twice the real part; it does not cancel.
rng=Random(1033)
herm_checks=0
for _ in range(5000):
    x=complex(rng.uniform(-3,3),rng.uniform(-3,3))
    kappa=rng.uniform(-2,4)
    pair=kappa*x+kappa*x.conjugate()
    assert abs(pair-2*kappa*x.real)<1e-10
    herm_checks += 1

# 6. Closed-piece algebra: U=A0+A1+B; after independent small A1,B, survivor is A0.
algebra_checks=0
for _ in range(5000):
    A0=complex(rng.random(),rng.random())
    A1=complex(rng.random(),rng.random())
    B=complex(rng.random(),rng.random())
    U=A0+A1+B
    assert abs((U-A1-B)-A0)<1e-12
    algebra_checks += 1

print('G1033 STRICT-BLIND PRINCIPAL-RESONANCE DIAGNOSTICS PASS')
print('zero_shift_diagonal_checks', zero_checks)
print('nonzero_gcd_descent_checks', nonzero_checks)
print('one_side_principalization_checks', principal_checks)
print('simultaneous_principal_checks', simul_checks)
print('hermitian_orientation_checks', herm_checks)
print('closed_piece_algebra_checks', algebra_checks)
print('finite checks are diagnostic only')
