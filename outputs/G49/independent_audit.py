"""G49 independent finite audit for Route018.

No external dependencies.  This checks:
1. direct (d,k) coefficient == reindexed m coefficient == complementary-divisor formula
   on many squarefree examples and strict endpoints;
2. the three parent finite examples, primality, coprimality, shell uniqueness, sign;
3. additional independently constructed prime-reflected examples over eta labels 0.34..0.49.

Finite computations are diagnostics only, not proof of the asymptotic construction.
"""
from __future__ import annotations

import itertools
import math
import random


def isprime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 2^64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def nextprime(x: float | int) -> int:
    n = max(2, int(math.ceil(x)))
    if n == 2:
        return 2
    if n % 2 == 0:
        n += 1
    while not isprime(n):
        n += 2
    return n


def subset_divisors(primes: tuple[int, ...]):
    for r in range(len(primes) + 1):
        for sub in itertools.combinations(primes, r):
            value = math.prod(sub)
            mu = -1 if r % 2 else 1
            yield value, mu


def mu_squarefree_product(primes: tuple[int, ...]) -> int:
    return -1 if len(primes) % 2 else 1


def coeff_direct(primes: tuple[int, ...], N: int, alpha: float, H: int) -> float:
    m = math.prod(primes)
    if not m < N:
        return 0.0
    total = 0.0
    for d, mu_d in subset_divisors(primes):
        k = m // d
        if alpha < d < N / H and H <= k < 2 * H and d * k < N:
            total -= mu_d * math.log(d)
    return total  # mu^2(m)=1 on these squarefree tests


def coeff_reindexed(primes: tuple[int, ...], N: int, alpha: float, H: int) -> float:
    m = math.prod(primes)
    if not m < N:
        return 0.0
    total = 0.0
    for d, mu_d in subset_divisors(primes):
        k = m // d
        if d > alpha and H <= k < 2 * H:
            # d < N/H is supposed to be automatic here.
            assert d < N / H
            total -= mu_d * math.log(d)
    return total


def coeff_complement(primes: tuple[int, ...], N: int, alpha: float, H: int) -> float:
    m = math.prod(primes)
    if not m < N:
        return 0.0
    mu_m = mu_squarefree_product(primes)
    total = 0.0
    for k, mu_k in subset_divisors(primes):
        if H <= k < 2 * H and m / k > alpha:
            total += mu_k * (math.log(m) - math.log(k))
    return -mu_m * total


def dyadic_below(x: int) -> int:
    return 1 << (x.bit_length() - 1)


def assert_close(a: float, b: float, tol: float = 1e-11):
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


def coefficient_stress_test() -> int:
    rng = random.Random(490018)
    pool = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    checked = 0
    for _ in range(2500):
        r = rng.randint(2, 5)
        primes = tuple(sorted(rng.sample(pool, r)))
        m = math.prod(primes)
        N = m + rng.randint(1, max(2, m // 3))
        H = 1 << rng.randint(1, max(1, min(12, m.bit_length() - 1)))
        # Include integral and nonintegral alpha values to pressure strict d>alpha.
        alpha = rng.choice([rng.uniform(0.5, max(1.0, m / 2)), float(rng.randint(1, max(1, m // 2)))])
        a = coeff_direct(primes, N, alpha, H)
        b = coeff_reindexed(primes, N, alpha, H)
        c = coeff_complement(primes, N, alpha, H)
        assert_close(a, b)
        assert_close(b, c)
        checked += 1
    return checked


def check_unique_shell(N: int, ell: int, p: int, q: int):
    m = ell * p * q
    H = dyadic_below(ell)
    divisors = sorted(v for v, _ in subset_divisors((ell, p, q)))
    shell = [v for v in divisors if H <= v < 2 * H]
    assert shell == [ell], (N, H, shell)
    assert math.gcd(N, m) == 1
    assert math.gcd(N, ell) == math.gcd(N, p * q) == 1
    A = coeff_reindexed((ell, p, q), N, 0.0, H)
    # With alpha=0, other shell divisors would matter; uniqueness makes ell's complement pq unique.
    assert_close(A, -math.log(p * q))
    return H, m, shell, A


def parent_examples():
    data = [
        (0.40, 100_000_000, 1637, 167, 227),
        (0.45, 100_000_000, 4127, 107, 131),
        (0.38, 10_000_000_000, 6521, 821, 1091),
    ]
    rows = []
    for eta, N, ell, p, q in data:
        m = ell * p * q
        n = N - m
        assert all(isprime(x) for x in (ell, p, q, n))
        H, _, shell, A = check_unique_shell(N, ell, p, q)
        assert p * q > math.sqrt(N)  # stronger than d>sqrt(N)/log^L in these examples
        rows.append((eta, N, H, ell, p, q, n, shell, A))
    return rows


def endpoint_examples():
    """Explicit diagnostics showing the same 3-prime model also works at eta=1/3 and eta=1/2."""
    H = 4096
    rows = []

    # eta = 1/3: choose p,q as fixed fractions of H and ell inside [H,2H); then N ~ H^3.
    ell = nextprime(1.5 * H)
    p = nextprime(0.25 * H)
    q = nextprime(H / 3)
    n = nextprime(H**3)
    m = ell * p * q
    N = m + n
    assert dyadic_below(ell) == H
    assert p < H and q < H and p * q >= 2 * H
    assert p * q > math.sqrt(N)
    H2, _, shell, A = check_unique_shell(N, ell, p, q)
    rows.append((1/3, N, H2, ell, p, q, n, shell, A, H / (N ** (1/3))))

    # eta = 1/2: choose p,q ~ sqrt(H) with a large fixed constant so pq > 2H; then N ~ H^2.
    ell = nextprime(1.1 * H)
    p = nextprime(4 * math.sqrt(H))
    q = nextprime(5 * math.sqrt(H))
    n = nextprime(H**2)
    m = ell * p * q
    N = m + n
    assert dyadic_below(ell) == H
    assert p < H and q < H and p * q >= 2 * H
    assert p * q > math.sqrt(N)
    H2, _, shell, A = check_unique_shell(N, ell, p, q)
    rows.append((1/2, N, H2, ell, p, q, n, shell, A, H / math.sqrt(N)))
    return rows


def extra_constructed_examples():
    # X=1e16 remains below 2^64 after forming N in these examples.
    X = 10**16
    rows = []
    for eta in (0.10, 0.20, 0.30, 0.34, 0.35, 0.36, 0.38, 0.40, 0.45, 0.48, 0.49):
        s = (1.0 - eta) / 2.0
        ell = nextprime(X**eta)
        p = nextprime(X**s)
        q = nextprime(1.05 * X**s)
        n = nextprime(0.8 * X)
        assert len({ell, p, q, n}) == 4
        m = ell * p * q
        N = m + n
        assert N % 2 == 0 and N < 2**64
        H = dyadic_below(ell)
        # Below eta=1/3 the same symmetric scaling puts p,q above the shell;
        # above eta=1/3 it puts them below.  Either side is valid for uniqueness.
        assert (p < H or p >= 2 * H) and (q < H or q >= 2 * H)
        assert p * q >= 2 * H
        H2, _, shell, A = check_unique_shell(N, ell, p, q)
        assert H == H2
        assert n == N - m and isprime(n)
        # For any fixed L >= 0 these finite examples at least satisfy d>sqrt(N) already.
        assert p * q > math.sqrt(N)
        rows.append((eta, N, H, ell, p, q, n, shell, A, p * q / (2 * H)))
    return rows


if __name__ == "__main__":
    print("coefficient stress cases:", coefficient_stress_test())
    print("parent examples:")
    for row in parent_examples():
        print(row)
    print("endpoint examples:")
    for row in endpoint_examples():
        print(row)
    print("extra constructed examples:")
    for row in extra_constructed_examples():
        print(row)
    print("PASS: direct/reindexed/complementary coefficients agree; finite shell/coprimality/sign checks passed")
