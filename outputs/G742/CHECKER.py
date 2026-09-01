#!/usr/bin/env python3
"""G742 finite diagnostics only.

Checks:
1. exact primitive-character epsilon^2 -> signed Kloosterman divisor-shell identity
   for small odd squarefree conductors;
2. the blockwise Pascadi-Theorem-7.1 exponent optimization and the fact that
   even the ideal per-block saving is smaller than Cauchy restoration across
   the full additive-Fourier width.

This is diagnostic evidence, not a proof of any asymptotic estimate.
"""

import cmath
import itertools
import math


def prime_factors(n):
    out = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            out.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        out.append(x)
    return out


def divisors_squarefree(n):
    ds = [1]
    for p in prime_factors(n):
        ds += [d * p for d in list(ds)]
    return sorted(ds)


def mu_squarefree(n):
    return -1 if len(prime_factors(n)) % 2 else 1


def phi(n):
    z = n
    for p in prime_factors(n):
        z = z // p * (p - 1)
    return z


def primitive_root_prime(p):
    fs = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fs):
            return g
    raise RuntimeError(p)


def dlog_table(p):
    g = primitive_root_prime(p)
    tab = {}
    x = 1
    for j in range(p - 1):
        tab[x] = j
        x = x * g % p
    return tab


def local_char(p, k, x, tables):
    if x % p == 0:
        return 0j
    j = tables[p][x % p]
    return cmath.exp(2j * math.pi * k * j / (p - 1))


def char_tuple(ps, ks, x, tables):
    z = 1 + 0j
    for p, k in zip(ps, ks):
        z *= local_char(p, k, x, tables)
    return z


def kloosterman(a, b, d):
    if d == 1:
        return 1 + 0j
    z = 0j
    for x in range(1, d + 1):
        if math.gcd(x, d) == 1:
            z += cmath.exp(2j * math.pi * (a * x + b * pow(x, -1, d)) / d)
    return z


def check_eps2_shell():
    cases = 0
    maxerr = 0.0
    for r in [15, 21, 33, 35, 39, 55, 65, 77, 105]:
        ps = prime_factors(r)
        tables = {p: dlog_table(p) for p in ps}
        # A character modulo squarefree r is primitive iff every local
        # character is nonprincipal, i.e. k != 0 at every p|r.
        ksets = [range(1, p - 1) for p in ps]
        for t in range(1, r):
            if math.gcd(t, r) != 1:
                continue
            lhs = 0j
            for ks in itertools.product(*ksets):
                tau = sum(
                    char_tuple(ps, ks, x, tables)
                    * cmath.exp(2j * math.pi * x / r)
                    for x in range(1, r + 1)
                )
                eps = tau / math.sqrt(r)
                lhs += eps * eps * char_tuple(ps, ks, t, tables)

            rhs = 0j
            tinv = pow(t, -1, r)
            for d in divisors_squarefree(r):
                e = r // d
                if d == 1:
                    arg = 0
                else:
                    einv = pow(e, -1, d)
                    arg = (einv * einv * (tinv % d)) % d
                rhs += (
                    mu_squarefree(e)
                    * phi(d)
                    / r
                    * kloosterman(1, arg, d)
                )
            err = abs(lhs - rhs)
            maxerr = max(maxerr, err)
            cases += 1
            assert err < 1e-8, (r, t, lhs, rhs, err)
    return cases, maxerr


def ideal_pascadi_saving(theta, eta):
    """Ideal continuous-divisor optimization for squarefree conductor.

    M=r^theta is one additive-Fourier block and N=r^eta is the h length.
    Theorem 7.1 bracket exponents (with f=d=r^delta) are
      delta+3theta+eta-3, delta+2theta-2, -delta.
    We optimize over continuous delta in [0,1], even though a literal divisor
    of that exact size need not exist.  Hence this is optimistic.
    """
    best = -1e9
    best_delta = None
    for j in range(10001):
        delta = j / 10000
        b = max(
            delta + 3 * theta + eta - 3,
            delta + 2 * theta - 2,
            -delta,
        )
        saving = -b / 6
        if saving > best:
            best = saving
            best_delta = delta
    return best, best_delta


def check_restoration_barrier():
    checked = 0
    worst_margin = -1e9
    # M2 has eta=2 beta - 1, beta in (4/7,7/12), hence eta in (1/7,1/6).
    for eta in [1 / 7 + j * (1 / 6 - 1 / 7) / 20 for j in range(21)]:
        for theta in [0.05 + 0.005 * j for j in range(190)]:
            s, delta = ideal_pascadi_saving(theta, eta)
            restoration = (1 - theta) / 2  # Cauchy over r^(1-theta) blocks
            # If s<=0, theorem has no per-block power gain anyway.
            margin = s - restoration
            worst_margin = max(worst_margin, margin)
            assert margin < -1e-5, (eta, theta, s, delta, restoration, margin)
            checked += 1
    return checked, worst_margin


if __name__ == "__main__":
    cases, maxerr = check_eps2_shell()
    checked, worst_margin = check_restoration_barrier()
    print(f"PASS epsilon^2 Kloosterman-shell cases={cases} maxerr={maxerr:.3e}")
    print(
        "PASS Pascadi block-restoration cells="
        f"{checked} max(saving-Cauchy_cost)={worst_margin:.6f}"
    )
    print("G742 EXACT/EXPONENT DIAGNOSTICS PASS")
    print("finite checks are diagnostic only")
