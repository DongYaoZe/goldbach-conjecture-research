from fractions import Fraction
from math import gcd


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * (p ** j) for d in ds for j in range(e + 1)]
    return sorted(ds)


def kappa(n):
    return sum(mu(d) * mu(n // d) for d in divisors(n))


def log_vector(n):
    return factor(n)


def add_vec(dst, src, scale=1):
    for p, e in src.items():
        dst[p] = dst.get(p, 0) + scale * e
        if dst[p] == 0:
            del dst[p]


def check_log_lift(limit=300):
    for y in range(2, limit + 1):
        lhs = {}
        add_vec(lhs, log_vector(y), mu(y))
        rhs = {}
        for m in divisors(y):
            f = y // m
            add_vec(rhs, log_vector(f), -kappa(m))
        assert lhs == rhs, (y, lhs, rhs)


def check_kappa(limit=1000):
    for n in range(1, limit + 1):
        w = len(factor(n))
        assert abs(kappa(n)) <= 2 ** w, (n, kappa(n), w)
        rhs = sum(mu(d) ** 2 for d in divisors(n))
        assert rhs == 2 ** w, (n, rhs, 2 ** w)


def check_coprime_expansion(limit=80):
    for a in range(1, limit + 1):
        for m in range(1, limit + 1):
            rhs = sum(mu(d) for d in divisors(gcd(a, m)))
            lhs = int(gcd(a, m) == 1)
            assert lhs == rhs, (a, m, lhs, rhs)


def check_zero_mode_change(limit=120):
    checked = 0
    for N in range(4, limit + 1, 2):
        for a in range(1, N):
            for m in range(1, N):
                g = gcd(a, m)
                if N % g:
                    continue
                a0, m0, N0 = a // g, m // g, N // g
                assert gcd(a0, m0) == 1
                assert Fraction(N0, a0 * m0) == Fraction(N * g, a * m)
                # Check the exact u=mf/N substitution on actual positive solutions.
                for f in range(1, min(N // m, 8) + 1):
                    rem = N - m * f
                    if rem <= 0 or rem % a:
                        continue
                    b = rem // a
                    u = Fraction(m * f, N)
                    assert Fraction(N, a) * (1 - u) == b
                    assert Fraction(N, m) * u == f
                    assert Fraction(N0, a0) * (1 - u) == b
                    assert Fraction(N0, m0) * u == f
                    checked += 1
    assert checked > 0
    return checked


if __name__ == '__main__':
    check_log_lift()
    check_kappa()
    check_coprime_expansion()
    checked = check_zero_mode_change()
    print('PASS')
    print('exact log-lift checked through y=300')
    print('kappa/2^omega identities checked through n=1000')
    print('coprime Mobius expansion checked on 80x80 grid')
    print('zero-mode u-substitution solution tuples checked:', checked)
