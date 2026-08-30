from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import isqrt

LIMIT = 400


def mobius_sieve(n: int) -> list[int]:
    mu = [1] * (n + 1)
    prime = [True] * (n + 1)
    mu[0] = 0
    primes = []
    lp = [0] * (n + 1)
    mu[1] = 1
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if p * i > n:
                break
            lp[p * i] = p
            if i % p == 0:
                mu[p * i] = 0
                break
            mu[p * i] = -mu[i]
    return mu


def divisors(n: int):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return out


def conv(a: list[int], b: list[int], nmax: int) -> list[int]:
    c = [0] * (nmax + 1)
    for n in range(1, nmax + 1):
        c[n] = sum(a[d] * b[n // d] for d in divisors(n))
    return c


def factor_exponents(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def log_form(n: int) -> dict[int, int]:
    return factor_exponents(n)


def lambda_form(n: int) -> dict[int, int]:
    if n <= 1:
        return {}
    fac = factor_exponents(n)
    if len(fac) == 1:
        p = next(iter(fac))
        return {p: 1}
    return {}


def add_lin(dst: dict[int, int], src: dict[int, int], scale: int = 1):
    for p, v in src.items():
        dst[p] = dst.get(p, 0) + scale * v
        if dst[p] == 0:
            del dst[p]


def mul_lin(a: dict[int, int], b: dict[int, int]) -> dict[tuple[int, int], int]:
    out: dict[tuple[int, int], int] = defaultdict(int)
    for p, ap in a.items():
        for q, bq in b.items():
            out[tuple(sorted((p, q)))] += ap * bq
    return {k: v for k, v in out.items() if v}


def add_quad(dst: dict[tuple[int, int], int], src: dict[tuple[int, int], int], scale: int = 1):
    for mon, v in src.items():
        dst[mon] = dst.get(mon, 0) + scale * v
        if dst[mon] == 0:
            del dst[mon]


mu = mobius_sieve(LIMIT)
cpow = {1: mu}
for r in range(2, 6):
    cpow[r] = conv(cpow[r - 1], mu, LIMIT)

# Exact formal-log checks.  Treat log p for distinct primes as algebraically
# independent symbols, so these are integer polynomial identities, not
# floating-point tests.
for r in range(1, 4):
    for n in range(2, LIMIT + 1):
        # D c_r = -r c_{r+1} * log = -r c_r * Lambda.
        lhs = {p: cpow[r][n] * e for p, e in log_form(n).items() if cpow[r][n] * e}

        rhs_log: dict[int, int] = {}
        rhs_lam: dict[int, int] = {}
        for d in divisors(n):
            add_lin(rhs_log, log_form(n // d), -r * cpow[r + 1][d])
            add_lin(rhs_lam, lambda_form(n // d), -r * cpow[r][d])
        assert lhs == rhs_log, ("first-log", r, n, lhs, rhs_log)
        assert lhs == rhs_lam, ("first-Lambda", r, n, lhs, rhs_lam)

        # D^2 c_r = r(r+1)c_{r+2}*(log*log) - r c_{r+1}*log^2.
        lhs2 = {k: cpow[r][n] * v for k, v in mul_lin(log_form(n), log_form(n)).items() if cpow[r][n] * v}
        rhs2: dict[tuple[int, int], int] = {}
        for a in divisors(n):
            q = n // a
            for b in divisors(q):
                c = q // b
                add_quad(rhs2, mul_lin(log_form(b), log_form(c)), r * (r + 1) * cpow[r + 2][a])
            add_quad(rhs2, mul_lin(log_form(q), log_form(q)), -r * cpow[r + 1][a])
        assert lhs2 == rhs2, ("second-log", r, n, lhs2, rhs2)

# Explicit Route125 second-lift recombination for kappa=c_2:
#   sum_{rs=m} c_3(r) log s = -(1/2)c_2(m)log m.
for m in range(2, LIMIT + 1):
    lhs: dict[int, int] = {}
    for r in divisors(m):
        add_lin(lhs, log_form(m // r), 2 * cpow[3][r])
    rhs = {p: -cpow[2][m] * e for p, e in log_form(m).items() if -cpow[2][m] * e}
    assert lhs == rhs, ("kappa-recombine", m, lhs, rhs)

# Exact exponent witness beyond both the Route125 BC wall beta=10/19 and
# Route138's first-lift Maynard upper endpoint beta=3/5.
alpha = Fraction(1, 2)
beta = Fraction(2, 3)
eta = Fraction(1, 2)       # residual r exponent
sigma = beta - eta          # new smooth s exponent = 1/6
gamma = 1 - eta             # grouped t=sf exponent = 1/2
q1 = Fraction(9, 20)
q2 = alpha - q1
eps = Fraction(1, 100)
assert sigma == Fraction(1, 6)
assert gamma == Fraction(1, 2)
assert q2 == Fraction(1, 20)
assert 7 * q1 + 12 * q2 < 4 - 10 * eps
assert q1 + eps < gamma
assert gamma < 1 - eps - q1
assert beta > Fraction(3, 5) > Fraction(10, 19)

print(f"PASS exact formal convolution/log identities for n<= {LIMIT}")
print("PASS second-lift exponent witness:",
      f"alpha={alpha}, beta={beta}, eta={eta}, sigma={sigma}, gamma={gamma},",
      f"q1={q1}, q2={q2}, eps={eps}")
