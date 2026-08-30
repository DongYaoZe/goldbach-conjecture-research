from math import prod


def factor(n):
    f = {}
    x = n
    p = 2
    while p * p <= x:
        while x % p == 0:
            f[p] = f.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        f[x] = f.get(x, 0) + 1
    return f


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return (-1) ** len(f)


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** j for d in ds for j in range(e + 1)]
    return ds


def pplus(n):
    return max(factor(n), default=1)


def s_R(n, R):
    return prod(p for p in factor(n) if p <= R)


def c_R(q, R):
    if pplus(q) > R:
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def nu_R(n, R):
    return mu(n) if s_R(n, R) <= R else 0


def check(R, ymax=100, pairmax=30):
    # Linear selector compression and retained-share q=1 atom.
    for y in range(1, ymax + 1):
        lhs = sum(c_R(q, R) * mu(y // q) for q in divisors(y))
        rhs = nu_R(y, R)
        assert lhs == rhs, ("linear", R, y, lhs, rhs)
        if s_R(y, R) <= R:
            for q in divisors(y):
                if q > 1:
                    assert c_R(q, R) == 0, ("retained", R, y, q, c_R(q, R))

    # Quadratic cross-q pushforward for the kernel K(y,z)=1_{given y,z}.
    for y in range(1, pairmax + 1):
        for z in range(1, pairmax + 1):
            lhs = sum(
                c_R(q, R) * mu(y // q) * c_R(r, R) * mu(z // r)
                for q in divisors(y)
                for r in divisors(z)
            )
            rhs = nu_R(y, R) * nu_R(z, R)
            assert lhs == rhs, ("quadratic", R, y, z, lhs, rhs)


if __name__ == "__main__":
    for R in (3, 5, 7, 10):
        check(R)
    print("PASS: linear selector, retained atom, and quadratic pushforward checks")
