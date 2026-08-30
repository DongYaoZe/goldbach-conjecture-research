from collections import defaultdict

MAX_N = 700
MAX_R = 55


def sieve(n):
    spf = list(range(n + 1))
    primes = []
    for i in range(2, n + 1):
        if spf[i] == i:
            primes.append(i)
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf, primes


SPF, PRIMES = sieve(MAX_N)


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


def rad(n):
    r = 1
    for p, _ in factor(n):
        r *= p
    return r


def divisors_squarefree(r):
    ps = [p for p, _ in factor(r)]
    ds = [1]
    for p in ps:
        ds += [d * p for d in list(ds)]
    return ds


def mu_squarefree(d):
    if d == 1:
        return 1
    return -1 if len(factor(d)) % 2 else 1


def logvec(n):
    v = defaultdict(int)
    for p, e in factor(n):
        v[p] += e
    return v


def add(dst, src, k=1):
    for p, a in src.items():
        dst[p] += k * a
        if dst[p] == 0:
            del dst[p]


def q_direct(y, R):
    D = rad(y)
    out = defaultdict(int)
    for c in divisors_squarefree(D):
        if c > R:
            add(out, logvec(y // c), mu_squarefree(c))
    return dict(out)


def q_twotoggle(y, R):
    ps = [p for p, _ in factor(y)]
    if len(ps) < 2:
        return q_direct(y, R)
    # canonical least-prime orientation
    p, q = ps[0], ps[1]
    D = rad(y)
    out = defaultdict(int)
    for m in divisors_squarefree(D // p):
        if m <= R < p * m:
            add(out, logvec(y // (p * m)), -mu_squarefree(m))
    residual = 0
    for n in divisors_squarefree(D // (p * q)):
        if n <= R < q * n:
            residual += mu_squarefree(n)
    if residual:
        out[p] -= residual
        if out[p] == 0:
            del out[p]
    return dict(out)


def check_crossing_multiplicity():
    for y in range(2, MAX_N + 1):
        D = rad(y)
        for R in range(1, MAX_R + 1):
            for c in divisors_squarefree(D):
                if c <= R:
                    continue
                kappa = sum(1 for p, _ in factor(c) if c // p <= R)
                if kappa >= 2:
                    assert c <= R * R, (y, R, c, kappa)


def main():
    checked = 0
    for y in range(2, MAX_N + 1):
        for R in range(1, MAX_R + 1):
            a = q_direct(y, R)
            b = q_twotoggle(y, R)
            assert a == b, (y, R, a, b)
            checked += 1
    check_crossing_multiplicity()
    print(f'route106 exact two-toggle formal-log checks: PASS ({checked} pairs)')


if __name__ == '__main__':
    main()
