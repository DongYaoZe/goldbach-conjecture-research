#!/usr/bin/env python3
"""Exact finite checker for the G293 pivotal-prime identity.

No floating-point logarithms are used.  A logarithmic arithmetic function is
represented by its coefficient vector in the formal basis {log p : p prime}.
"""
from collections import defaultdict


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mobius(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return ds


def smooth_R(n, R):
    return all(p <= R for p in factor(n))


def rough_R(n, R):
    return all(p > R for p in factor(n))


def c_R(q, R):
    if not smooth_R(q, R):
        return 0
    return sum(mobius(s) for s in divisors(q) if s <= R)


def add_log_integer(vec, n, mult):
    for p, e in factor(n).items():
        vec[p] += mult * e


def D_definition_vector(y, R):
    """Formal coefficients of D_R(y)=sum_{q|y} c_R(q) mu(y/q) log q."""
    out = defaultdict(int)
    for q in divisors(y):
        coeff = c_R(q, R) * mobius(y // q)
        if coeff:
            add_log_integer(out, q, coeff)
    return {p: a for p, a in out.items() if a}


def pivotal_vector(y, R):
    """Formal coefficients from the G293 pivotal-prime expansion.

    A contribution is y=p^e*t*v with p<=R prime, e>=1, t squarefree and
    R-smooth, (p,t)=1, t<=R < p*t <= R^2, and v R-rough.  Its coefficient is
    mu(t)mu(v) log p.
    """
    fy = factor(y)
    u = 1
    v = 1
    for p, e in fy.items():
        if p <= R:
            u *= p**e
        else:
            v *= p**e
    muv = mobius(v)
    if muv == 0:
        return {}
    out = defaultdict(int)
    fu = factor(u)
    for p, e in fu.items():
        t = u // (p**e)
        if not smooth_R(t, R):
            continue
        mut = mobius(t)
        if mut == 0:
            continue
        if not (t <= R < p * t <= R * R):
            continue
        out[p] += mut * muv
    return {p: a for p, a in out.items() if a}


def lambda_vector(n):
    """Formal coefficient vector of von Mangoldt Lambda(n)."""
    f = factor(n)
    if len(f) == 1:
        p = next(iter(f))
        return {p: 1}
    return {}


def mu_log_convolution_vector(n):
    """Formal coefficients of sum_{d|n} mu(d) log(n/d)."""
    out = defaultdict(int)
    for d in divisors(n):
        add_log_integer(out, n // d, mobius(d))
    return {p: a for p, a in out.items() if a}



def add_product(out, left_vec, right_vec, mult=1):
    """Accumulate formal products (log p)(log ell)."""
    for p, a in left_vec.items():
        for ell, b in right_vec.items():
            key = tuple(sorted((p, ell)))
            out[key] += mult * a * b


def B1_direct_formal(N, R):
    out = defaultdict(int)
    for y in range(1, N):
        add_product(out, D_definition_vector(y, R), lambda_vector(N - y))
    return {k: a for k, a in out.items() if a}


def B1_grouped_formal(N, R):
    """Check T7: endpoint minus boundary-modulus / rough-quotient family."""
    out = defaultdict(int)
    # Endpoint v=1: y itself is R-smooth.
    for a in range(1, N):
        if smooth_R(a, R):
            add_product(out, D_definition_vector(a, R), lambda_vector(N - a))
    # Proper-divisor part.
    for q in range(1, N):
        dvec = D_definition_vector(q, R)
        if not dvec:
            continue
        for ss in range(2, N // q + 1):
            if q * ss >= N or not rough_R(ss, R):
                continue
            add_product(out, dvec, lambda_vector(N - q * ss), mult=-1)
    return {k: a for k, a in out.items() if a}

def main():
    checked = 0
    for R in range(2, 14):
        for y in range(1, 3001):
            lhs = D_definition_vector(y, R)
            rhs = pivotal_vector(y, R)
            assert lhs == rhs, ("pivotal identity", R, y, lhs, rhs)
            checked += 1
    for n in range(1, 5001):
        lhs = mu_log_convolution_vector(n)
        rhs = lambda_vector(n)
        assert lhs == rhs, ("mu*log=Lambda", n, lhs, rhs)
    grouped_checked = 0
    for R in range(2, 9):
        for N in range(4, 121):
            lhs = B1_direct_formal(N, R)
            rhs = B1_grouped_formal(N, R)
            assert lhs == rhs, ("T7 grouped identity", R, N, lhs, rhs)
            grouped_checked += 1
    print(
        f"OK: pivotal identity checked on {checked} (R,y) pairs; "
        f"mu*log=Lambda checked through 5000; "
        f"T7 grouped identity checked on {grouped_checked} (R,N) pairs."
    )


if __name__ == "__main__":
    main()
