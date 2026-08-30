#!/usr/bin/env python3
"""Exact finite checker for G295 pivotal-prime identities.

The checker treats logarithms formally: a coefficient such as
  a_2 log 2 + a_3 log 3 + ...
is represented by the integer dictionary {2:a_2, 3:a_3, ...}.
Thus no floating-point comparison is involved.
"""
from collections import defaultdict
from math import isqrt


def factor(n: int):
    out = {}
    x = n
    p = 2
    while p * p <= x:
        while x % p == 0:
            out[p] = out.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def mobius(n: int) -> int:
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n: int):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return ds


def is_smooth(n: int, R: int) -> bool:
    return all(p <= R for p in factor(n))


def is_rough(n: int, R: int) -> bool:
    return all(p > R for p in factor(n))


def add_scaled(dst, src, scale=1):
    for p, a in src.items():
        dst[p] += scale * a


def clean(d):
    return {p: a for p, a in sorted(d.items()) if a}


def c_R(q: int, R: int) -> int:
    if not is_smooth(q, R):
        return 0
    return sum(mobius(s) for s in divisors(q) if s <= R)


def beta_definition(n: int, R: int):
    """Formal log coefficients of beta=(b log)+b*Lambda_{<=R}."""
    out = defaultdict(int)
    mu_n = mobius(n)
    if n <= R and mu_n:
        for p, e in factor(n).items():
            out[p] += mu_n * e
    for s in divisors(n):
        if s > R:
            continue
        ms = mobius(s)
        if not ms:
            continue
        t = n // s
        ft = factor(t)
        if len(ft) == 1:
            (p, _e), = ft.items()
            if p <= R:
                out[p] += ms
    return clean(out)


def beta_pivotal(n: int, R: int):
    """Formal log coefficients from the pivotal-prime formula."""
    out = defaultdict(int)
    for p, e in factor(n).items():
        if p > R:
            continue
        v = n // (p**e)
        if v % p == 0:
            raise AssertionError("valuation split failed")
        mv = mobius(v)
        if mv and (R / p) < v <= R:
            out[p] += mv
    return clean(out)


def c_log_definition(q: int, R: int):
    c = c_R(q, R)
    out = defaultdict(int)
    if c:
        for p, e in factor(q).items():
            out[p] += c * e
    return clean(out)


def beta_convolved_h(q: int, R: int):
    out = defaultdict(int)
    for u in divisors(q):
        h = q // u
        if is_smooth(h, R):
            add_scaled(out, beta_pivotal(u, R), 1)
    return clean(out)


def D_definition(y: int, R: int):
    """D=((c log)*mu)(y), formalized prime-by-prime in log p."""
    out = defaultdict(int)
    for q in divisors(y):
        c = c_R(q, R)
        m = mobius(y // q)
        if not c or not m:
            continue
        for p, e in factor(q).items():
            out[p] += c * m * e
    return clean(out)


def D_pivotal(y: int, R: int):
    """D from y=p^e v z, R/p<v<=R, z R-rough."""
    out = defaultdict(int)
    fy = factor(y)
    for p, e in fy.items():
        if p > R:
            continue
        rest = y // (p**e)
        v = 1
        z = 1
        for r, er in factor(rest).items():
            if r <= R:
                v *= r**er
            else:
                z *= r**er
        if not is_rough(z, R):
            raise AssertionError("rough split failed")
        mv, mz = mobius(v), mobius(z)
        if mv and mz and v % p and (R / p) < v <= R:
            out[p] += mv * mz
    return clean(out)


def run(R_values=(3, 5, 7, 10, 17), max_n=2000):
    for R in R_values:
        for n in range(1, max_n + 1):
            a = beta_definition(n, R)
            b = beta_pivotal(n, R)
            if a != b:
                raise AssertionError(("beta", R, n, a, b))

            a = c_log_definition(n, R)
            b = beta_convolved_h(n, R)
            if a != b:
                raise AssertionError(("c_log", R, n, a, b))

            a = D_definition(n, R)
            b = D_pivotal(n, R)
            if a != b:
                raise AssertionError(("D", R, n, a, b))
        print(f"PASS R={R}, n<= {max_n}")
    print("all exact formal-log coefficient checks passed")


if __name__ == "__main__":
    run()