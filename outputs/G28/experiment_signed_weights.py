import math

MAXN = 200_000

# Small deterministic sieve for primes and smallest prime factors.
spf = list(range(MAXN + 1))
for i in range(2, int(MAXN**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, MAXN + 1, i):
            if spf[j] == j:
                spf[j] = i
is_prime = bytearray(b'\x01') * (MAXN + 1)
is_prime[0:2] = b'\x00\x00'
for n in range(2, MAXN + 1):
    if spf[n] != n:
        is_prime[n] = 0

# Mobius and Liouville using the factorization from spf.
mu = [0] * (MAXN + 1)
liouville = [1] * (MAXN + 1)
mu[1] = 1
for n in range(2, MAXN + 1):
    x = n
    parity = 0
    squarefree = True
    mval = 1
    while x > 1:
        p = spf[x]
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        parity ^= (e & 1)
        if e >= 2:
            squarefree = False
        else:
            mval = -mval
    liouville[n] = -1 if parity else 1
    mu[n] = mval if squarefree else 0


def divisors(n):
    ds = [1]
    x = n
    while x > 1:
        p = spf[x]
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        old = list(ds)
        mul = 1
        for _ in range(e):
            mul *= p
            ds += [d * mul for d in old]
    return ds


def lambda_trunc(n, D):
    return -sum(mu[d] * math.log(d) for d in divisors(n) if d <= D)


def von_mangoldt(n):
    if n < 2:
        return 0.0
    p = spf[n]
    x = n
    while x % p == 0:
        x //= p
    return math.log(p) if x == 1 else 0.0

lines = []
lines.append('Finite experiment only; not evidence for the infinite conjecture.')
lines.append('')

for N in [1_000, 10_000, 100_000]:
    ps = [p for p in range(2, N-1) if is_prime[p]]
    goldbach = sum(1 for p in ps if is_prime[N-p])
    exact = sum(von_mangoldt(N-p) for p in ps)
    lines.append(f'N={N}: ordered prime choices p with prime complement = {goldbach}; sum_p Lambda(N-p)={exact:.6f}')
    for D in [10, max(10, int(N**0.25)), max(10, int(N**0.5)//2), int(N**0.5), N]:
        trunc = sum(lambda_trunc(N-p, D) for p in ps)
        # Count pointwise false-positive composites where truncated Lambda is positive.
        false_pos = sum(1 for p in ps if (N-p) > 1 and not is_prime[N-p] and lambda_trunc(N-p, D) > 1e-12)
        lines.append(f'  D={D:6d}: truncated signed sum={trunc:12.6f}; composite complements with Lambda_D>0={false_pos}')
    lines.append('')

# Parity twin model a^+=1+lambda, a^-=1-lambda.
x = 100_000
lines.append(f'Parity twin model x={x}: a_plus(prime)=0, a_minus(prime)=2 exactly.')
for D in [10, 100, 1000, 5000]:
    worst = 0.0
    worst_d = None
    for d in range(1, D+1):
        cnt = x // d
        plus = sum(1 + liouville[d*m] for m in range(1, cnt+1))
        minus = sum(1 - liouville[d*m] for m in range(1, cnt+1))
        main = cnt
        rel = abs(plus-minus) / (2*main) if main else 0.0
        if rel > worst:
            worst = rel
            worst_d = d
    lines.append(f'  d<= {D:4d}: max |A_d^+-A_d^-|/(2 floor(x/d)) = {worst:.6f} at d={worst_d}')

print('\n'.join(lines))
