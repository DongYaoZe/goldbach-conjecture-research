from math import gcd
import cmath


def ramanujan_sum(n: int, a: int) -> complex:
    return sum(
        cmath.exp(2j * cmath.pi * a * x / n)
        for x in range(n)
        if gcd(x, n) == 1
    )


def check(r: int, pi: int, A: int) -> float:
    q = r * pi
    total = 0j
    for x in range(q):
        if gcd(x, q) != 1:
            continue
        total += cmath.exp(2j * cmath.pi * A * pow(x, -1, q) / q)
        total += (1 / (pi - 1)) * cmath.exp(
            2j * cmath.pi * A * pow(pi, -1, r) * pow(x, -1, r) / r
        )
    return abs(total)


cases = [(12, 5, 6), (18, 7, 12), (20, 11, 30), (45, 7, 15), (16, 13, 8)]
errors = [check(*case) for case in cases]
assert max(errors) < 1e-9, errors
print("U25_NONUNIT_ZERO_CYCLE_PASS", len(cases), "max_error", max(errors))
