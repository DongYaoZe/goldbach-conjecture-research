from cmath import exp, pi
from math import gcd


def e(m: int, x: int) -> complex:
    return exp(2j * pi * (x % m) / m)


def inv(a: int, m: int) -> int:
    return pow(a % m, -1, m)


def check_case(r1, r2, p1, p2, h1, h2, n, N):
    L = r1 * r2 * p1 * p2
    assert gcd(n, L) == 1
    E = r2 * p2 * h1 - r1 * p1 * h2
    lhs = e(L, N * E * inv(n, L))
    rhs = e(r1, N * h1 * inv(p1 * n, r1))
    rhs *= e(r2, -N * h2 * inv(p2 * n, r2))
    rhs *= e(p1, N * h1 * inv(r1 * n, p1))
    rhs *= e(p2, -N * h2 * inv(r2 * n, p2))
    assert abs(lhs - rhs) < 1e-9
    q1, q2 = r1 * p1, r2 * p2
    compact = e(q1, N * h1 * inv(n, q1)) * e(q2, -N * h2 * inv(n, q2))
    assert abs(lhs - compact) < 1e-9


def main():
    cases = 0
    for r1, r2 in ((5, 7), (11, 13), (7, 17)):
        for p1, p2 in ((19, 23), (29, 31)):
            if len({r1, r2, p1, p2}) != 4:
                continue
            for h1, h2, n, N in ((1, 2, 4, 6), (3, -2, 5, 10), (4, 7, 11, 14)):
                if gcd(n, r1 * r2 * p1 * p2) != 1:
                    continue
                check_case(r1, r2, p1, p2, h1, h2, n, N)
                cases += 1
    assert cases > 0
    print(f"d=1 CRT side-factorization checks passed cases={cases}")


if __name__ == "__main__":
    main()
