from math import sqrt

# G868 finite diagnostics only.  No finite check is used as proof.

# 1. M2 small-divisor exponent.
for beta in (4/7, 7/12):
    e = 5*beta - 3
    assert e <= -1/12 + 1e-12
print('PASS small-divisor exponent: 5 beta - 3 <= -1/12 on the closed M2 endpoint interval')

# 2. Physical Route125 log versus prime-density log.
# Q=N^(1/2), P=Q^beta => log N / log P = 2/beta, bounded on the M2 strip.
for beta in (4/7, 0.575, 7/12):
    ratio = 2/beta
    assert 3.4 < ratio < 3.6
print('PASS clean log ledger: (log N)/(log P)=2/beta is a bounded constant on M2')

# 3. Partial products supporting the convergent divisor-shell Euler product.
# Proof in RESULT uses comparison sum_p p^(-3/2), not this computation.
def primes_upto(n):
    sieve = bytearray(b'\x01')*(n+1)
    sieve[0:2] = b'\x00\x00'
    p=2
    while p*p <= n:
        if sieve[p]:
            sieve[p*p:n+1:p] = b'\x00'*(((n-p*p)//p)+1)
        p += 1
    return [i for i in range(2,n+1) if sieve[i]]

prod = 1.0
for p in primes_upto(200000):
    prod *= 1.0 + 1.0/(sqrt(p)*(p-1))
assert prod < 3.2
print(f'PASS divisor Euler partial product <=3.2 through 200000: {prod:.12f}')

# 4. Partial lift series; proof uses absolute comparison with sum s^(-3/2)/phi(s).
n=100000
phi=list(range(n+1))
for p in range(2,n+1):
    if phi[p] == p:
        for k in range(p,n+1,p):
            phi[k] -= phi[k]//p
S=sum(1.0/(k**1.5*phi[k]) for k in range(1,n+1))
assert S < 1.7
print(f'PASS lift-series partial sum through 100000: {S:.12f}')

print('ALL_G868_DIAGNOSTICS_PASSED')
