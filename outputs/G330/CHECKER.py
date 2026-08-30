#!/usr/bin/env python3
"""Exact structural checker for G330.

Checks two purely algebraic claims used in RESULT.md:
1. finite L1 sign-duality, exhaustively for short integer vectors;
2. the fixed-reflection direction pairs remain proportional under every
   tested invertible integer 2x2 reparameterization.
It also gives a concrete nonmultiplicativity witness for nu_R at R=10.
"""
from itertools import product


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def mat_t_vec(A, v):
    # Under x = A x', a gradient/direction vector transforms by A^T.
    return (
        A[0][0] * v[0] + A[1][0] * v[1],
        A[0][1] * v[0] + A[1][1] * v[1],
    )


def check_l1_duality():
    values = (-2, -1, 0, 1, 2)
    H = 5
    for c in product(values, repeat=H):
        lhs = sum(abs(x) for x in c)
        rhs = max(sum(e * x for e, x in zip(eps, c))
                  for eps in product((-1, 1), repeat=H))
        if lhs != rhs:
            raise AssertionError((c, lhs, rhs))
    print(f"PASS L1 duality for all {len(values)**H} vectors in {values}^{H}")


def check_reflection_directions():
    dirs = {
        "y": (1, 0),
        "y+h": (1, 1),
        "N-y": (-1, 0),
        "N-y-h": (-1, -1),
    }
    assert det(dirs["y"], dirs["N-y"]) == 0
    assert det(dirs["y+h"], dirs["N-y-h"]) == 0
    tested = 0
    for a, b, c, d in product(range(-2, 3), repeat=4):
        if a * d - b * c == 0:
            continue
        A = ((a, b), (c, d))
        t = {name: mat_t_vec(A, v) for name, v in dirs.items()}
        if det(t["y"], t["N-y"]) != 0:
            raise AssertionError((A, t))
        if det(t["y+h"], t["N-y-h"]) != 0:
            raise AssertionError((A, t))
        tested += 1
    print(f"PASS proportional-direction invariance for {tested} invertible integer matrices")


def mobius_squarefree(n):
    p = 2
    k = 0
    x = n
    while p * p <= x:
        if x % p == 0:
            x //= p
            k += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        k += 1
    return -1 if k % 2 else 1


def small_radical(n, R):
    r = 1
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            if p <= R:
                r *= p
            while x % p == 0:
                x //= p
        p += 1
    if x > 1 and x <= R:
        r *= x
    return r


def nu(n, R):
    m = mobius_squarefree(n)
    if m == 0:
        return 0
    return m if small_radical(n, R) <= R else 0


def check_nonmultiplicativity():
    R = 10
    a, b = 5, 7
    assert nu(a, R) == -1
    assert nu(b, R) == -1
    assert nu(a * b, R) == 0
    assert nu(a * b, R) != nu(a, R) * nu(b, R)
    print("PASS nu_R nonmultiplicativity witness: R=10, a=5, b=7")


if __name__ == "__main__":
    check_l1_duality()
    check_reflection_directions()
    check_nonmultiplicativity()
    print("all exact G330 structural checks passed")