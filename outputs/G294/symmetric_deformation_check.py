#!/usr/bin/env python3
"""Finite checker for G294's exact symmetric selector deformation.

Checks, for several small R and all y in a finite range:
  1. c_R * mu = nu_R coefficientwise;
  2. D_R + Dtilde_R = nu_R log y numerically;
  3. the finite symmetric Mellin/product identity
       sum_{qm=y} c_R(q) mu(m) (qm)^z = nu_R(y) y^z
     exactly for integer z = -1, 1, 2 using Fraction arithmetic;
  4. retained fibers have no nonzero q>1 correction divisor;
  5. excluded fibers with D_R != 0 exist, so asymmetric first variation
     cannot vanish identically on the excluded side.

This is only a finite sanity check; the proof in RESULT.md is algebraic.
"""

from fractions import Fraction
import math


def factor(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def mobius(n):
    parity = 0
    for _, e in factor(n):
        if e > 1:
            return 0
        parity ^= 1
    return -1 if parity else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d * (p ** j) for d in ds for j in range(e + 1)]
    return ds


def c_R(q, R):
    if any(p > R for p, _ in factor(q)):
        return 0
    return sum(mobius(s) for s in divisors(q) if s <= R)


def s_R(y, R):
    s = 1
    for p, _ in factor(y):
        if p <= R:
            s *= p
    return s


def nu_R(y, R):
    return mobius(y) if s_R(y, R) <= R else 0


def deform_weight(base, z):
    if z >= 0:
        return Fraction(base ** z, 1)
    return Fraction(1, base ** (-z))


def run(R, ymax):
    first_nonzero_excluded = None
    for y in range(1, ymax + 1):
        ds = divisors(y)
        conv = sum(c_R(q, R) * mobius(y // q) for q in ds)
        assert conv == nu_R(y, R), (R, y, conv, nu_R(y, R))

        D = sum(c_R(q, R) * mobius(y // q) * math.log(q) for q in ds)
        Dt = sum(
            c_R(q, R) * mobius(y // q) * math.log(y // q) for q in ds
        )
        rhs = nu_R(y, R) * math.log(y)
        assert abs((D + Dt) - rhs) < 1e-10, (R, y, D, Dt, rhs)

        for z in (-1, 1, 2):
            lhs = Fraction(0, 1)
            for q in ds:
                m = y // q
                lhs += c_R(q, R) * mobius(m) * deform_weight(q * m, z)
            exact_rhs = nu_R(y, R) * deform_weight(y, z)
            assert lhs == exact_rhs, (R, y, z, lhs, exact_rhs)

        if s_R(y, R) <= R:
            for q in ds:
                if q > 1:
                    assert c_R(q, R) == 0, (R, y, q, c_R(q, R))
        elif first_nonzero_excluded is None and abs(D) > 1e-12:
            first_nonzero_excluded = (y, s_R(y, R), D)

    assert first_nonzero_excluded is not None
    return first_nonzero_excluded


if __name__ == "__main__":
    for R in (5, 10, 30):
        witness = run(R, 2000)
        print(f"R={R}: first excluded D_R != 0 witness {witness}")
    print("all G294 finite checks passed")
