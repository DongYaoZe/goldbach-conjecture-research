from collections import defaultdict


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mobius(n):
    f = factor(n)
    if any(a > 1 for a in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * (p ** e) for d in ds for e in range(a + 1)]
    return ds


def pplus(n):
    return max(factor(n), default=1)


def logvec(n):
    return factor(n)


def lambdavec(n):
    f = factor(n)
    if len(f) != 1:
        return {}
    p = next(iter(f))
    return {p: 1}


def add_scaled(dst, src, scale):
    for p, a in src.items():
        dst[p] += scale * a
        if dst[p] == 0:
            del dst[p]


def c_R(q, R):
    if pplus(q) > R:
        return 0
    return sum(mobius(s) for s in divisors(q) if s <= R)


def D_direct(y, R):
    out = defaultdict(int)
    for q in divisors(y):
        add_scaled(out, logvec(q), c_R(q, R) * mobius(y // q))
    return dict(out)


def split_uv(y, R):
    u = v = S = 1
    for p, a in factor(y).items():
        if p <= R:
            u *= p ** a
            S *= p
        else:
            v *= p ** a
    return u, v, S


def D_prime_power_formula(y, R):
    u, v, _ = split_uv(y, R)
    out = defaultdict(int)
    mv = mobius(v)
    if mv == 0:
        return {}
    if u <= R:
        add_scaled(out, logvec(u), mv * mobius(u))
    for s in divisors(u):
        if s <= R:
            add_scaled(out, lambdavec(u // s), mv * mobius(s))
    return dict(out)


def D_classified(y, R):
    u, v, S = split_uv(y, R)
    mv = mobius(v)
    if mv == 0:
        return {}
    fu = factor(u)
    repeated = [p for p, a in fu.items() if a >= 2]
    out = defaultdict(int)
    if len(repeated) >= 2:
        return {}
    if not repeated:
        if S <= R:
            return {}
        ms = mobius(S)
        for p in fu:
            if S // p <= R:
                out[p] += -mv * ms
        return dict(out)
    p = repeated[0]
    W = S // p
    coeff = mv * mobius(W) * ((1 if W <= R else 0) - (1 if S <= R else 0))
    if coeff:
        out[p] = coeff
    return dict(out)


def run(limit=5000):
    for R in (2, 3, 5, 7, 10, 30):
        for y in range(1, limit + 1):
            a = D_direct(y, R)
            b = D_prime_power_formula(y, R)
            c = D_classified(y, R)
            assert a == b, (R, y, a, b)
            assert a == c, (R, y, a, c)
            _, _, S = split_uv(y, R)
            if S <= R:
                assert not a, ("low-support failure", R, y, S, a)
            if a:
                assert R < S <= R * R, ("band failure", R, y, S, a)
    print(f"PASS: exact identities/support verified for y<= {limit} and R in 2,3,5,7,10,30")


if __name__ == "__main__":
    run()
