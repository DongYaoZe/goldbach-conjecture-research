from __future__ import annotations

import cmath
import math


def matrix_rank(rows, tol=1e-12):
    a = [list(map(complex, row)) for row in rows]
    if not a:
        return 0
    nrows, ncols = len(a), len(a[0])
    r = 0
    for c in range(ncols):
        pivot = next((i for i in range(r, nrows) if abs(a[i][c]) > tol), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        pv = a[r][c]
        a[r] = [x / pv for x in a[r]]
        for i in range(nrows):
            if i != r and abs(a[i][c]) > tol:
                f = a[i][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == nrows:
            break
    return r


def check_flattening_rank() -> None:
    m = 9
    flattened = []
    for j in range(m):
        # W_j=e_j e_j^*: exactly one nonzero entry, so pointwise matrix rank is one.
        row = [0.0] * (m * m)
        row[j * m + j] = 1.0
        assert sum(1 for x in row if x) == 1
        flattened.append(row)
    assert matrix_rank(flattened) == m
    print(f"pointwise rank-one / hard-family flattening rank={m}: PASS")


def check_rank_two_phase_alignment() -> None:
    ns = list(range(101, 151))
    c = 3
    alpha0 = math.sqrt(2) / 10.0
    total = sum(
        cmath.exp(-2j * math.pi * c * n * alpha0)
        * cmath.exp(2j * math.pi * c * n * alpha0)
        for n in ns
    )
    assert abs(total - len(ns)) < 1e-10
    print("rank-two phase-alignment scalar coordinate: PASS")


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    count = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            count += 1
            if x % p == 0:
                return 0
        p += 1
    if x > 1:
        count += 1
    return -1 if count % 2 else 1


def check_coprimality_projector() -> None:
    for a in range(1, 45):
        for b in range(1, 45):
            s = sum(
                mobius(d)
                for d in range(1, min(a, b) + 1)
                if a % d == 0 and b % d == 0
            )
            target = 1 if math.gcd(a, b) == 1 else 0
            assert s == target
    print("Mobius coprimality projector: PASS")


def check_bounded_k_taylor() -> None:
    k = 2
    mass = math.exp(2 * math.pi * abs(k))
    assert math.isfinite(mass)
    J = 80
    worst = 0.0
    for i in range(21):
        x1 = 0.5 + 0.5 * i / 20
        for j in range(21):
            x2 = 0.5 + 0.5 * j / 20
            z = -2j * math.pi * k * x1 * x2
            partial = sum(z**m / math.factorial(m) for m in range(J + 1))
            exact = cmath.exp(z)
            worst = max(worst, abs(partial - exact))
    assert worst < 1e-10
    print(f"bounded-k Taylor mass finite; grid truncation worst={worst:.3e}: PASS")


if __name__ == "__main__":
    check_flattening_rank()
    check_rank_two_phase_alignment()
    check_coprimality_projector()
    check_bounded_k_taylor()
    print("G914 diagnostic checks: PASS")
