"""Finite exact checks for G232. No external packages."""

def factor_distinct(n):
    ps = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        ps.append(x)
    return ps


def mu(n):
    x = n
    cnt = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            cnt += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def divisors(n):
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
        d += 1
    return out


def small_radical(n, R):
    z = 1
    for p in factor_distinct(n):
        if p <= R:
            z *= p
    return z


def rough_mu(n, R):
    if n == 1:
        return 1
    ps = factor_distinct(n)
    return mu(n) if ps and min(ps) > R else 0


def giant_branch_convolution(n, R):
    return sum(mu(d) * rough_mu(n // d, R) for d in divisors(n) if d <= R)


def first_crossing(n, R):
    z = 1
    for j, p in enumerate(factor_distinct(n), 1):
        z *= p
        if z > R:
            return z, p, j
    return None


def check():
    for R in (3, 5, 10, 17, 30):
        for n in range(1, 1200):
            lhs = mu(n) if small_radical(n, R) <= R else 0
            rhs = giant_branch_convolution(n, R)
            assert lhs == rhs, ("convolution", R, n, lhs, rhs)

    # Exact global unique-stopping divisor identity.
    for R in (5, 10, 20):
        for n in range(2, 800):
            lhs = mu(n) if n > R else 0
            rhs = 0
            for c in divisors(n):
                if c <= R or mu(c) == 0:
                    continue
                ps = factor_distinct(c)
                if not ps:
                    continue
                p = max(ps)
                if c // p > R:
                    continue
                h = n // c
                ph = min(factor_distinct(h)) if h > 1 and factor_distinct(h) else 10**18
                if ph <= p:
                    continue
                rhs += mu(c) * mu(h)
            assert lhs == rhs, ("stopping", R, n, lhs, rhs)

    # Counterexample to G221's implication p_j>R => j=1.
    assert first_crossing(22, 10) == (22, 11, 2)
    assert small_radical(22, 10) == 2
    assert mu(22) == 1

    print("G232 finite exact stopping checks: PASS")
    print("Counterexample: R=10, y=22 has c*=22, p_j=11>R, j=2.")


if __name__ == "__main__":
    check()
