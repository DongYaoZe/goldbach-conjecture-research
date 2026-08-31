import math
from collections import Counter

MAXN = 200_000
PMAX = 2_000_000

def primes_upto(n):
    s = bytearray(b'\x01') * (n + 1)
    s[:2] = b'\x00\x00'
    for p in range(2, int(n**0.5) + 1):
        if s[p]:
            s[p*p:n+1:p] = b'\x00' * (((n - p*p)//p) + 1)
    return [i for i in range(2, n + 1) if s[i]]

primes = primes_upto(PMAX)
odd_primes = [p for p in primes if p > 2]

# Truncated versions; the same truncation is used in F and L, so the finite
# inequality F_trunc >= L_trunc is still algebraically meaningful.
C2 = 1.0
Aall = 1.0
for p in odd_primes:
    C2 *= 1.0 - 1.0 / (p - 1)**2
    Aall *= 1.0 - 1.0 / (p * (p - 1))

# SPF for N-factorization.
spf = list(range(MAXN + 1))
for p in range(2, int(MAXN**0.5) + 1):
    if spf[p] == p:
        for m in range(p*p, MAXN + 1, p):
            if spf[m] == m:
                spf[m] = p

def distinct_prime_factors(n):
    out = []
    while n > 1:
        p = spf[n]
        out.append(p)
        while n % p == 0:
            n //= p
    return out

# prefix A-product for the exact L(q) truncation.
prefix_a = {}
prod_a = 1.0
for p in odd_primes:
    prefix_a[p] = prod_a
    prod_a *= (p - 1) / (p - 2)

worst_ratio = (float('inf'), None)
max_enhance = (0.0, None)
q_counts = Counter()
selected = []

egamma = math.exp(0.5772156649015328606)

for N in range(4, MAXN + 1, 2):
    facs = distinct_prime_factors(N)
    fset = set(facs)
    q = next(p for p in odd_primes if p not in fset)
    q_counts[q] += 1

    S = 2.0 * C2
    A = Aall
    for p in facs:
        if p == 2:
            continue
        S *= (p - 1) / (p - 2)
        A /= 1.0 - 1.0 / (p * (p - 1))
    F = S * (1.0 - A)

    Lq = 2.0 * C2 * prefix_a[q] / (q * (q - 1))
    ratio = F / Lq
    if ratio < worst_ratio[0]:
        worst_ratio = (ratio, (N, q, F, Lq, facs))

    global_asym = egamma / math.log(N)
    enhance = Lq / global_asym
    if enhance > max_enhance[0]:
        max_enhance = (enhance, (N, q, F, Lq, global_asym, facs))

    if N in (30, 210, 2310, 30030, 510510, 60, 420, 4620) and N <= MAXN:
        selected.append((N, q, F, Lq, global_asym, ratio, enhance))

print('PMAX', PMAX, 'MAXN', MAXN)
print('C2_trunc', C2, 'Aall_trunc', Aall)
print('worst F_trunc/L_trunc', worst_ratio)
print('largest L(q)/(e^gamma/log N)', max_enhance)
print('q frequencies top', q_counts.most_common(12))
print('selected rows: N,q,F,Lq,e^gamma/logN,F/Lq,Lq/global')
for row in selected:
    print(row)

# Exact support checks: if q is least missing odd prime, every k>1 coprime to N
# must be >=q. Exhaustively falsify this for moderate N,k.
violations = []
for N in range(4, 5000, 2):
    fset = set(distinct_prime_factors(N))
    q = next(p for p in odd_primes if p not in fset)
    for k in range(2, min(q, 200)):
        if math.gcd(k, N) == 1:
            violations.append((N, q, k))
            break
print('support violations', violations[:10], 'count', len(violations))
