from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
from math import isqrt


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


@lru_cache(None)
def mu(n: int) -> int:
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n: int) -> list[int]:
    ds = [1]
    for p, e in factor(n).items():
        old = ds[:]
        mul = 1
        new = []
        for _ in range(e):
            mul *= p
            new += [d * mul for d in old]
        ds += new
    return sorted(ds)


def pplus(n: int) -> int:
    if n == 1:
        return 1
    return max(factor(n))


def s_R(y: int, R: int) -> int:
    s = 1
    for p in factor(y):
        if p <= R:
            s *= p
    return s


@lru_cache(None)
def c_R(q: int, R: int) -> int:
    if pplus(q) > R:
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def nu_R(y: int, R: int) -> int:
    return mu(y) if s_R(y, R) <= R else 0


def log_vector(n: int) -> dict[int, int]:
    return factor(n)


def add_scaled(dst: dict[int, int], src: dict[int, int], a: int) -> None:
    for p, e in src.items():
        dst[p] = dst.get(p, 0) + a * e
        if dst[p] == 0:
            del dst[p]


def D_vec(y: int, R: int) -> dict[int, int]:
    out: dict[int, int] = {}
    for q in divisors(y):
        m = y // q
        a = c_R(q, R) * mu(m)
        if a:
            add_scaled(out, log_vector(q), a)
    return out


def Dt_vec(y: int, R: int) -> dict[int, int]:
    out: dict[int, int] = {}
    for q in divisors(y):
        m = y // q
        a = c_R(q, R) * mu(m)
        if a:
            add_scaled(out, log_vector(m), a)
    return out


def rhs_vec(y: int, R: int) -> dict[int, int]:
    v = log_vector(y)
    n = nu_R(y, R)
    return {p: n * e for p, e in v.items() if n * e}


def pow_frac(n: int, t: int) -> Fraction:
    return Fraction(n ** t, 1) if t >= 0 else Fraction(1, n ** (-t))


def A(y: int, R: int, t: int) -> Fraction:
    return sum((Fraction(c_R(q, R) * mu(y // q), 1) * pow_frac(q, t)
                for q in divisors(y)), Fraction(0, 1))


def B(y: int, R: int, t: int) -> Fraction:
    return sum((Fraction(c_R(q, R) * mu(y // q), 1) * pow_frac(y // q, t)
                for q in divisors(y)), Fraction(0, 1))


def T(y: int, R: int, t: int) -> Fraction:
    return sum((Fraction(c_R(q, R) * mu(y // q), 1)
                * pow_frac(q, t) * pow_frac(y // q, -t)
                for q in divisors(y)), Fraction(0, 1))


def run() -> None:
    checked = 0
    boundary_nonzero = 0
    for R in (3, 5, 7, 10, 13):
        for q in range(2, R + 1):
            assert c_R(q, R) == 0, ("support gap", R, q, c_R(q, R))
        for y in range(1, 1501):
            checked += 1
            conv = sum(c_R(q, R) * mu(y // q) for q in divisors(y))
            assert conv == nu_R(y, R), ("c*mu", R, y, conv, nu_R(y, R))

            dv = D_vec(y, R)
            tv = Dt_vec(y, R)
            total = dv.copy()
            for p, e in tv.items():
                total[p] = total.get(p, 0) + e
                if total[p] == 0:
                    del total[p]
            assert total == rhs_vec(y, R), ("D+Dt", R, y, total, rhs_vec(y, R))

            s = s_R(y, R)
            if dv:
                boundary_nonzero += 1
                assert R < s <= R * R, ("D support", R, y, s, dv)

            if s <= R:
                active_q = [q for q in divisors(y) if c_R(q, R) != 0]
                assert active_q == [1], ("pinned q atom", R, y, active_q)
                assert A(y, R, 1) == Fraction(mu(y), 1)
                assert A(y, R, -1) == Fraction(mu(y), 1)
                assert B(y, R, 1) == Fraction(mu(y) * y, 1)
                assert T(y, R, 1) == Fraction(mu(y), y)

            for t in (-2, -1, 0, 1, 2):
                assert B(y, R, t) == pow_frac(y, t) * A(y, R, -t), (
                    "complement", R, y, t)
                assert T(y, R, t) == pow_frac(y, -t) * A(y, R, 2 * t), (
                    "relative transport", R, y, t)

    print(f"exact checks passed: fibers={checked}, D-nonzero fibers={boundary_nonzero}")


if __name__ == "__main__":
    run()
