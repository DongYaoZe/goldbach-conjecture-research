from collections import defaultdict
from math import log

MAXN = 1400


def sieve(n):
    spf = list(range(n + 1))
    primes = []
    mu = [0] * (n + 1)
    mu[1] = 1
    for i in range(2, n + 1):
        if spf[i] == i:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            spf[i * p] = p
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return spf, primes, mu


SPF, PRIMES, MU = sieve(MAXN)


def factor(n):
    out = []
    while n > 1:
        p = SPF[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out.append((p, e))
    return out


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        old = list(ds)
        mul = 1
        ext = []
        for _ in range(e):
            mul *= p
            ext.extend(d * mul for d in old)
        ds += ext
    return ds


def small_radical(n, R):
    s = 1
    for p, _ in factor(n):
        if p <= R:
            s *= p
    return s


def direct_Q(n, R):
    return sum(MU[d] * log(n / d) for d in divisors(n) if d > R)


def predicted_Q(n, R):
    fs = factor(n)
    small = [(p, e) for p, e in fs if p <= R]
    rough = [(p, e) for p, e in fs if p > R]
    s = 1
    for p, _ in small:
        s *= p
    if s > R:
        return None
    if not small:
        if len(fs) == 1:
            p, e = fs[0]
            return -(e - 1) * log(p)
        return -log(n)
    if len(small) == 1:
        p, _ = small[0]
        return -log(p) if rough else 0.0
    return 0.0


def main():
    exact = 0
    positive_nonboundary = []
    bad_pair = []
    for R in [2, 3, 5, 7, 10, 17, 30, 50, 80, 120]:
        for n in range(2, MAXN + 1):
            s = small_radical(n, R)
            q = direct_Q(n, R)
            if s <= R:
                pred = predicted_Q(n, R)
                assert pred is not None
                assert abs(q - pred) < 1e-9, (R, n, s, q, pred, factor(n))
                assert q <= 1e-9, (R, n, s, q)
                if q > 1e-10:
                    positive_nonboundary.append((R, n, q))
                exact += 1
        # direct check of ordinary negative-support implication for modest N
        for N in range(8, 400, 2):
            for x in range(2, N - 1):
                y = N - x
                qx = direct_Q(x, R)
                qy = direct_Q(y, R)
                if qx * qy < -1e-9:
                    if small_radical(x, R) <= R and small_radical(y, R) <= R:
                        bad_pair.append((R, N, x, y, qx, qy))
                        raise AssertionError(bad_pair[-1])
    assert not positive_nonboundary
    assert not bad_pair
    print(f'route108 nonboundary trichotomy/sign checks: PASS ({exact} coefficients)')


if __name__ == '__main__':
    main()
