from __future__ import annotations

import math
from itertools import combinations


def primes_upto(n: int) -> list[int]:
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def factor_squarefree(n: int) -> list[int]:
    fs = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            fs.append(p)
            assert x % p != 0, (n, "not squarefree")
        p += 1
    if x > 1:
        fs.append(x)
    return fs


def mu_from_factors(fs: list[int]) -> int:
    return -1 if len(fs) % 2 else 1


def divisors_squarefree(fs: list[int]) -> list[tuple[int, int]]:
    ans = [(1, 1)]
    for p in fs:
        ans += [(d * p, -mu) for d, mu in list(ans)]
    return ans


def physical_high(m: int, alpha: float) -> float:
    fs = factor_squarefree(m)
    return -sum(mu * math.log(d) for d, mu in divisors_squarefree(fs) if d > alpha)


def smooth_core_and_rough(m: int, alpha: float) -> tuple[int, int, list[int], list[int]]:
    fs = factor_squarefree(m)
    lo = [p for p in fs if p <= alpha]
    hi = [p for p in fs if p > alpha]
    a = math.prod(lo)
    r = math.prod(hi)
    return a, r, lo, hi


def B_alpha(a: int, alpha: float) -> float:
    fs = factor_squarefree(a)
    return sum(mu * math.log(d) for d, mu in divisors_squarefree(fs) if d <= alpha)


def von_mangoldt_squarefree(a: int) -> float:
    fs = factor_squarefree(a)
    return math.log(a) if len(fs) == 1 else 0.0


def check_examples() -> None:
    N = 1000
    alpha = N ** (1 / 3)
    assert abs(alpha - 10) < 1e-12

    examples = [
        11 * 13,
        2 * 11 * 13,
        2 * 3 * 11 * 13,
        2 * 11,
        2 * 3 * 11,
        2 * 7 * 11,
        2 * 7,
        2 * 3 * 7,
    ]

    rows = []
    for m in examples:
        assert m < N
        fs = factor_squarefree(m)
        assert len(fs) >= 2
        a, r, lo, hi = smooth_core_and_rough(m, alpha)
        j = len(hi)
        direct = physical_high(m, alpha)
        B = B_alpha(a, alpha)
        assert abs(direct - B) < 1e-10, (m, direct, B)
        if a <= alpha:
            assert abs(B + von_mangoldt_squarefree(a)) < 1e-10, (m, a, B)
        if j == 2:
            assert a < alpha, (m, a, alpha)
        rows.append((m, a, r, j, direct, B, mu_from_factors(lo), mu_from_factors(hi)))

    print("N alpha m a r Omega(r) H_alpha B_alpha mu(a) mu(r)")
    for row in rows:
        print(N, f"{alpha:.6f}", *row)

    ps = primes_upto(N - 1)
    checked = 0
    for k in range(2, 7):
        for comb in combinations(ps, k):
            m = math.prod(comb)
            if m >= N:
                break
            a, r, lo, hi = smooth_core_and_rough(m, alpha)
            if len(hi) >= 3:
                raise AssertionError(("Omega(r)>=3", m, hi))
            if len(hi) == 2 and not (a < alpha):
                raise AssertionError(("R2 core not below alpha", m, a, hi))
            checked += 1
    print("exhaustive squarefree endpoint checks:", checked)


if __name__ == "__main__":
    check_examples()
