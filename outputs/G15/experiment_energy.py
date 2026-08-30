"""Finite sanity check for G15; evidence only, not a proof.

Computes von-Mangoldt L2 energy and an individual ordered binary Goldbach
convolution for N=10^4,10^5,10^6, plus the unweighted prime analogue.
No external packages are required.
"""
import math
MAXN = 1_000_000
isprime = bytearray(b"\x01") * (MAXN + 1)
isprime[0] = isprime[1] = 0
for p in range(2, int(MAXN**0.5) + 1):
    if isprime[p]:
        for k in range(p*p, MAXN + 1, p):
            isprime[k] = 0
primes = [p for p in range(2, MAXN + 1) if isprime[p]]
lam = [0.0] * (MAXN + 1)
for p in primes:
    lp = math.log(p)
    v = p
    while v <= MAXN:
        lam[v] = lp
        if v > MAXN // p:
            break
        v *= p
print("N\tLambda_L2_energy\tweighted_R2\tenergy_over_R2\tprime_L2_energy\tunweighted_R2_ordered\tenergy_over_R2_unweighted\tlogN")
for N in (10_000, 100_000, 1_000_000):
    weighted_energy = sum(x*x for x in lam[:N+1])
    weighted_r2 = sum(lam[n] * lam[N-n] for n in range(1, N))
    prime_energy = sum(1 for p in primes if p <= N)
    unweighted_r2 = sum(1 for p in primes if p < N and N-p >= 2 and isprime[N-p])
    print(N, weighted_energy, weighted_r2, weighted_energy/weighted_r2,
          prime_energy, unweighted_r2, prime_energy/unweighted_r2, math.log(N), sep="\t")
