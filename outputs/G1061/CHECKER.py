from math import gcd, log


def factor(n):
    out = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mobius(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p,e in factor(n).items():
        ds = [d*(p**j) for d in ds for j in range(e+1)]
    return ds


def Lambda(n):
    f = factor(n)
    if len(f) != 1:
        return 0.0
    p = next(iter(f))
    return log(p)

cases = 0
prime_q_support = 0
composite_q_zero = 0
maxerr = 0.0
for c in range(12, 360):
    for a in range(1, 18):
        if gcd(a,c) != 1:
            continue
        for n in range(1, c//a + 1):
            if mobius(n) == 0:
                continue
            m = c-a*n
            if m <= 0:
                continue
            q = gcd(m,c)
            assert q == gcd(n,c)
            assert mobius(q) != 0  # q is a divisor of squarefree n
            total = 0.0
            states = set()
            for E in divisors(m):
                muE = mobius(E)
                if muE == 0:
                    continue
                k = m//E
                d = gcd(E,c)
                assert E % d == 0 and c % d == 0
                e = gcd(k,c//d)
                assert gcd(d,e) == 1
                assert d*e == q
                states.add((d,e))
                total += muE*log(k)
            err = abs(total-Lambda(m))
            maxerr = max(maxerr,err)
            assert err < 1e-10
            if q > 1 and len(factor(q)) >= 2:
                assert Lambda(m) == 0.0
                composite_q_zero += 1
            if q > 1 and Lambda(m) != 0.0:
                fq = factor(q)
                assert len(fq) == 1 and next(iter(fq.values())) == 1
                p = next(iter(fq))
                fm = factor(m)
                assert len(fm) == 1 and p in fm
                prime_q_support += 1
            cases += 1
print(f'PASS cases={cases}')
print(f'PASS divisor-recombination maxerr={maxerr:.3e}')
print(f'PASS composite-q completed zeros={composite_q_zero}')
print(f'PASS nonzero q>1 completed support is matching prime powers cases={prime_q_support}')
