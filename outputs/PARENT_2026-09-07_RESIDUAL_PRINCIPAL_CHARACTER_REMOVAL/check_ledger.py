from cmath import exp, pi
from math import gcd


def e(m, x):
    return exp(2j * pi * ((x % m) / m))


def ramanujan_sum(c, A):
    return sum(e(c, A * x) for x in range(c) if gcd(x, c) == 1)


def squarefree_mu(c):
    k = 0
    p = 2
    while p * p <= c:
        if c % p == 0:
            c //= p
            k += 1
            if c % p == 0:
                raise AssertionError("test modulus is not squarefree")
            while c % p == 0:
                c //= p
        p += 1
    if c > 1:
        k += 1
    return (-1) ** k


def main():
    cases = 0
    for c in (6, 10, 14, 15, 21, 30, 42):
        for A in range(1, c):
            if gcd(A, c) != 1:
                continue
            got = ramanujan_sum(c, A)
            mu = squarefree_mu(c)
            assert abs(got - mu) < 1e-9
            phi = sum(1 for x in range(c) if gcd(x, c) == 1)
            alpha = mu * (1 / phi - 1 / c)
            # Direct principal coefficient of F=e(A/x)-mu/c.
            direct = sum(e(c, A * pow(x, -1, c)) - mu / c
                         for x in range(c) if gcd(x, c) == 1) / phi
            assert abs(alpha - direct) < 1e-9
            cases += 1
    assert cases > 0
    print(f"residual principal-character checks passed cases={cases}")


if __name__ == '__main__':
    main()
