from fractions import Fraction
from math import prod


def primes_upto(z):
    return [n for n in range(2, z + 1)
            if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def factor(n):
    out = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if x > 1:
        out.append((x, 1))
    return out


def mobius(n):
    if n == 1:
        return 1
    ff = factor(n)
    if any(e > 1 for _, e in ff):
        return 0
    return -1 if len(ff) % 2 else 1


def pminus(n):
    return 10 ** 30 if n == 1 else factor(n)[0][0]


def small_radical(n, R):
    ans = 1
    for p, _ in factor(n):
        if p <= R:
            ans *= p
    return ans


def nu_R(n, R):
    m = mobius(n)
    return m if m and small_radical(n, R) <= R else 0


def a_R(n, R):
    return mobius(n) if pminus(n) > R else 0


def local_pair(m, h, z):
    ans = Fraction(1, 1)
    for p in primes_upto(z):
        if m % p == 0 or (m - h) % p == 0:
            return Fraction(0, 1)
        ans *= Fraction(p * p, (p - 1) * (p - 1))
    return ans


def S_trunc(h, z):
    ans = Fraction(1, 1)
    for p in primes_upto(z):
        rho = 1 if h % p == 0 else 2
        ans *= Fraction(p * (p - rho), (p - 1) * (p - 1))
    return ans


def check_singular_mean():
    for z in (5, 7, 11):
        ps = primes_upto(z)
        period = prod(ps)
        for g in (1, 3, 5, 15):
            got = sum((S_trunc(g * ell, z) for ell in range(1, period + 1)),
                      Fraction(0, 1)) / period
            expected = Fraction(1, 1)
            for p in ps:
                if g % p == 0:
                    expected *= Fraction(p, p - 1)
            assert got == expected, (z, g, got, expected)


def cell_direct_average(g, a, b, ell, N, z):
    period = prod(primes_upto(z))
    u0 = (-ell * pow(a, -1, b)) % b if b > 1 else 0
    total = Fraction(0, 1)
    for n in range(period):
        u = u0 + b * n
        L1 = N - g * a * u
        total += local_pair(L1, g * ell, z)
    return total / period


def cell_formula(g, a, b, ell, N, z):
    # Finite-prime version of (G343.13), with explicit inadmissibility.
    ps = primes_upto(z)
    ans = S_trunc(g * ell, z)
    for p in ps:
        if g % p == 0:
            if N % p == 0:
                return Fraction(0, 1)
            ans *= Fraction(p, p - 1)
        elif a % p == 0:
            if N % p == 0 or (N - g * ell) % p == 0:
                return Fraction(0, 1)
            if p == 2:
                return Fraction(0, 1)
            ans *= Fraction(p, p - 2)
        elif b % p == 0:
            if N % p == 0 or (N + g * ell) % p == 0:
                return Fraction(0, 1)
            if p == 2:
                return Fraction(0, 1)
            ans *= Fraction(p, p - 2)
    return ans


def check_cell_formula():
    tests = [
        (1, 1, 3, 2, 104, 11),
        (1, 3, 5, 2, 104, 11),
        (3, 1, 5, 2, 104, 11),
        (1, 1, 1, 2, 102, 11),
    ]
    for args in tests:
        direct = cell_direct_average(*args)
        formula = cell_formula(*args)
        assert direct == formula, (args, direct, formula)
    assert cell_direct_average(1, 1, 3, 2, 104, 11) == Fraction(2079, 512)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def check_selector_noncancellation():
    N, R, h, z = 102, 5, 2, 11
    full = Fraction(0, 1)
    hard = Fraction(0, 1)
    opened = Fraction(0, 1)
    for y in range(1, N - h):
        lp = local_pair(N - y, h, z)
        full += nu_R(y, R) * nu_R(y + h, R) * lp
        hard += a_R(y, R) * a_R(y + h, R) * lp

        # Open nu_R=b_R*a_R independently on both shares, but keep the
        # prime local multiplier tied to the physical y. This checks the
        # exact selector reassembly used in (G343.18).
        left = 0
        for s in divisors(y):
            if s <= R:
                left += mobius(s) * a_R(y // s, R)
        right = 0
        for t in divisors(y + h):
            if t <= R:
                right += mobius(t) * a_R((y + h) // t, R)
        opened += left * right * lp

    assert opened == full, (opened, full)
    assert full == Fraction(17787, 256), full
    assert hard == Fraction(5929, 64), hard
    print('opened_selector_reassembly =', opened)
    print('full_selector_local_main =', full)
    print('hard_atom_local_main =', hard)


if __name__ == '__main__':
    check_singular_mean()
    check_cell_formula()
    check_selector_noncancellation()
    print('all G343 exact local checks passed')
