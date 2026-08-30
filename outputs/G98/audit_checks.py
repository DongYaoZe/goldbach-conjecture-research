from fractions import Fraction
from math import isqrt


def mobius(n):
    if n == 1:
        return 1
    m = n
    sign = 1
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            sign = -sign
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        sign = -sign
    return sign


def tag(d):
    return d * d + 3 * d + 1


def check_triangle():
    cases = 0
    for N in range(8, 91, 2):
        for alpha in (Fraction(3, 2), Fraction(7, 3), Fraction(11, 4), Fraction(9, 2)):
            # Exact high-divisor sum, with log(1/d) replaced by an injective formal tag.
            s2 = 0
            for n in range(2, N):
                m = N - n
                for d in range(1, m + 1):
                    if m % d == 0 and d > alpha:
                        s2 += (mobius(m) ** 2) * mobius(d) * tag(d) * (5 * n + 1)

            rect = 0
            K = Fraction(N - 1, 1) / alpha
            for k in range(1, N):
                if not Fraction(k, 1) < K:
                    continue
                for n in range(2, N):
                    m = N - n
                    if m % k == 0:
                        d = m // k
                        rect += mobius(m) * mobius(k) * tag(d) * (5 * n + 1)

            wedge = 0
            for d in range(1, N):
                if Fraction(d, 1) <= alpha:
                    for k in range(1, N):
                        if Fraction(k, 1) < K and d * k < N - 1:
                            wedge += mobius(d) * (mobius(d * k) ** 2) * tag(d) * (5 * (N - d * k) + 1)
            assert rect - s2 == wedge, (N, alpha, rect, s2, wedge)
            cases += 1
    return cases


def check_high_k_geometry():
    cases = 0
    for N in range(30, 101):
        for alpha in (Fraction(3, 2), Fraction(7, 3), Fraction(11, 4)):
            for H in (Fraction(3, 1), Fraction(7, 2), Fraction(5, 1), Fraction(13, 2)):
                D = Fraction(N, 1) / H
                for d in range(1, N):
                    if mobius(d) == 0:
                        continue
                    if not (Fraction(d, 1) > alpha and Fraction(d, 1) < D):
                        continue
                    for k in range(1, N):
                        if not (Fraction(k, 1) >= H and Fraction(k, 1) < 2 * H and d * k < N):
                            continue
                        # Squarefree expansion and b=gc, k=gc^2*l factorization.
                        expanded = 0
                        for b in range(1, isqrt(d * k) + 1):
                            if (d * k) % (b * b) == 0:
                                expanded += mobius(b)
                                if mobius(b):
                                    g = __import__("math").gcd(b, d)
                                    c = b // g
                                    assert k % (g * c * c) == 0
                                    ell = k // (g * c * c)
                                    q = d * g * c * c
                                    assert q == (b * b * d) // __import__("math").gcd(b * b, d)
                                    n = N - q * ell
                                    assert Fraction(n, 1) > max(Fraction(0, 1), Fraction(N, 1) - 2 * d * H)
                                    assert Fraction(n, 1) <= Fraction(N, 1) - d * H
                                    assert (n - N) % q == 0
                        assert expanded == mobius(d * k) ** 2
                        cases += 1
    return cases


def partial_sum(coeff, R, weighted=False):
    total = Fraction(0, 1)
    for d, value in coeff.items():
        if Fraction(d, 1) <= R:
            total += value / d if weighted else value
    return total


def check_uv_decomposition():
    cases = 0
    for N in range(40, 121):
        for alpha in (Fraction(5, 2), Fraction(10, 3), Fraction(17, 4)):
            for H in (Fraction(4, 1), Fraction(11, 2), Fraction(7, 1), Fraction(19, 2)):
                D = Fraction(N, 1) / H
                if D <= alpha:
                    continue
                coeff = {d: Fraction(((-1) ** d) * (d * d + 1), d + 2) for d in range(1, N + 1)}
                direct = Fraction(0, 1)
                for d, value in coeff.items():
                    if Fraction(d, 1) > alpha and Fraction(d, 1) < D:
                        width = d * H if Fraction(d, 1) <= D / 2 else Fraction(N, 1) - d * H
                        direct += value * width / d
                U = lambda R: partial_sum(coeff, R, False)
                V = lambda R: partial_sum(coeff, R, True)
                if D >= 2 * alpha:
                    formula = (
                        H * (U(D / 2) - U(alpha))
                        + N * (V(D) - V(D / 2))
                        - H * (U(D) - U(D / 2))
                    )
                else:
                    formula = N * (V(D) - V(alpha)) - H * (U(D) - U(alpha))
                assert direct == formula, (N, alpha, H, D, direct, formula)
                cases += 1
    return cases


if __name__ == "__main__":
    t = check_triangle()
    g = check_high_k_geometry()
    u = check_uv_decomposition()
    print(f"triangle/wedge exact cases: {t}")
    print(f"high-k factorization/endpoint cases: {g}")
    print(f"U/V endpoint-decomposition cases: {u}")
    print("all independent G98 finite identity checks passed")
