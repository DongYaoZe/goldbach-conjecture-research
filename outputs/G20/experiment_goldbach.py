from math import log
from statistics import mean
from collections import defaultdict
import csv, json, time

X = 200_000
C2 = 0.660161815846869573927812110014555778432623360284

# Exact Eratosthenes sieve on [0,X].
isprime = bytearray(b'\x01') * (X + 1)
isprime[0:2] = b'\x00\x00'
for p in range(2, int(X**0.5) + 1):
    if isprime[p]:
        start = p*p
        isprime[start:X+1:p] = b'\x00' * (((X-start)//p) + 1)
primes = [i for i in range(2, X+1) if isprime[i]]

# Pack primality indicators into Python big integers. For fixed X,
# reverse_bits has a 1 at X-q iff q is prime. Then for N<=X,
# bit_count(prime_bits & (reverse_bits >> (X-N))) equals exactly
# #{p prime: N-p prime}. No floating point is involved in R(N).
def pack_positions(positions):
    b = bytearray((X + 8)//8)
    for k in positions:
        b[k >> 3] |= 1 << (k & 7)
    return int.from_bytes(b, 'little')

prime_bits = pack_positions(primes)
reverse_bits = pack_positions([X-p for p in primes])

# SPF for exact factorization of each even N (only distinct odd factors used).
spf = list(range(X+1))
for p in range(2, int(X**0.5)+1):
    if spf[p] == p:
        for m in range(p*p, X+1, p):
            if spf[m] == m:
                spf[m] = p

def odd_prime_factors(n):
    fs = []
    while n > 1:
        p = spf[n]
        fs.append(p)
        while n % p == 0:
            n //= p
    return [p for p in fs if p > 2]

def F(n):
    z = 1.0
    for p in odd_prime_factors(n):
        z *= (p-1)/(p-2)
    return z

def direct_R(n):
    return sum(1 for p in range(2, n+1) if isprime[p] and isprime[n-p])

start_t = time.time()
rows = []
for n in range(4, X+1, 2):
    r = (prime_bits & (reverse_bits >> (X-n))).bit_count()
    diag = 1 if (n % 2 == 0 and isprime[n//2]) else 0
    g = (r + diag)//2
    f = F(n)
    hR = 2*C2*n/(log(n)**2)*f
    ratio = r/hR
    raw_scaled = r*(log(n)**2)/(2*C2*n)
    rows.append((n,r,g,f,ratio,raw_scaled,len(odd_prime_factors(n))))
elapsed = time.time()-start_t

# Deterministic exact cross-checks of bitset identity vs direct enumeration.
checks = [4,6,8,10,12,20,42,100,1000,1234,9998,50000,99998,100000,199998,200000]
check_results = []
for n in checks:
    rb = rows[(n-4)//2][1]
    rd = direct_R(n)
    check_results.append((n, rb, rd, rb==rd))
assert all(ok for *_, ok in check_results)
# Exhaustive direct cross-check for small range.
for n in range(4, 5001, 2):
    assert rows[(n-4)//2][1] == direct_R(n)

# Minima by lower cutoff.
cutoffs = [4, 100, 1000, 5000, 10000, 50000, 100000, 150000]
minima = []
for c in cutoffs:
    cand = [row for row in rows if row[0] >= c]
    m = min(cand, key=lambda x: x[4])
    minima.append({'cutoff':c,'n':m[0],'R':m[1],'G':m[2],'F':m[3],'ratio':m[4],'omega_odd':m[6],'odd_factors':odd_prime_factors(m[0])})

# Record lows of normalized ratio across the scan, after n>=100.
record_lows=[]
best=float('inf')
for row in rows:
    n,r,g,f,ratio,raw,om=row
    if n>=100 and ratio < best:
        best=ratio
        record_lows.append({'n':n,'R':r,'G':g,'F':f,'ratio':ratio,'odd_factors':odd_prime_factors(n)})

# Lowest 30 ratios above 10k.
lowest30=[]
for row in sorted((r for r in rows if r[0]>=10_000), key=lambda x:x[4])[:30]:
    n,r,g,f,ratio,raw,om=row
    lowest30.append({'n':n,'R':r,'G':g,'F':f,'ratio':ratio,'raw_scaled':raw,'omega_odd':om,'odd_factors':odd_prime_factors(n)})

# Residue effects before/after singular-series normalization.
mods=[3,5,7,11,13]
residue_summary={}
for m in mods:
    groups=defaultdict(list)
    rawgroups=defaultdict(list)
    for n,r,g,f,ratio,raw,om in rows:
        if n>=10_000:
            groups[n % m].append(ratio)
            rawgroups[n % m].append(raw)
    residue_summary[str(m)]={str(a):{'count':len(groups[a]),'mean_ratio':mean(groups[a]),'mean_raw_scaled':mean(rawgroups[a])} for a in sorted(groups)}

# Factorization effects by number of distinct odd prime factors.
omega_summary={}
for om in range(0,6):
    vals=[row for row in rows if row[0]>=10_000 and row[6]==om]
    if vals:
        omega_summary[str(om)]={'count':len(vals),'mean_F':mean(v[3] for v in vals),'mean_ratio':mean(v[4] for v in vals),'mean_raw_scaled':mean(v[5] for v in vals),'min_ratio':min(v[4] for v in vals),'max_ratio':max(v[4] for v in vals)}

# Crude bin envelopes to test any monotone-lower-envelope idea.
bins=[]
for lo in range(10_000, X, 10_000):
    hi=min(X,lo+9_999)
    vals=[row for row in rows if lo<=row[0]<=hi]
    m=min(vals,key=lambda x:x[4]); M=max(vals,key=lambda x:x[4])
    bins.append({'lo':lo,'hi':hi,'min_n':m[0],'min_ratio':m[4],'max_n':M[0],'max_ratio':M[4],'mean_ratio':mean(v[4] for v in vals)})

summary={
    'X':X,
    'prime_count':len(primes),
    'elapsed_seconds_scan':elapsed,
    'count_method':'exact Python-bigint bitset correlation; direct cross-check all even N<=5000 plus listed large checks',
    'checks':check_results,
    'minima_by_cutoff':minima,
    'record_lows_from_100':record_lows,
    'lowest30_n_ge_10000':lowest30,
    'residue_summary_n_ge_10000':residue_summary,
    'omega_summary_n_ge_10000':omega_summary,
    'bins_10000':bins,
}
with open('summary.json','w',encoding='utf-8') as f:
    json.dump(summary,f,ensure_ascii=False,indent=2)
with open('lowest30.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['n','R','G','F','ratio','raw_scaled','omega_odd','odd_factors'])
    w.writeheader(); w.writerows(lowest30)
with open('bin_envelopes.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['lo','hi','min_n','min_ratio','max_n','max_ratio','mean_ratio'])
    w.writeheader(); w.writerows(bins)

print(json.dumps({'X':X,'prime_count':len(primes),'elapsed_seconds_scan':elapsed,'minima':minima,'lowest10':lowest30[:10],'omega_summary':omega_summary},indent=2))
