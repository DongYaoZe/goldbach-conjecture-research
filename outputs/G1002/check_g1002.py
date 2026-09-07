from __future__ import annotations

import cmath
import math
import random


def liouville(n: int) -> int:
    x = n
    omega = 0
    p = 2
    while p * p <= x:
        while x % p == 0:
            omega += 1
            x //= p
        p += 1
    if x > 1:
        omega += 1
    return -1 if omega % 2 else 1


def is_squarefree(n: int) -> bool:
    p = 2
    x = n
    while p * p <= x:
        if x % (p * p) == 0:
            return False
        p += 1
    return True


def mobius_squarefree(n: int) -> int:
    assert is_squarefree(n)
    return liouville(n)


def legendre_mod_prime(a: int, q: int) -> int:
    a %= q
    if a == 0:
        return 0
    r = pow(a, (q - 1) // 2, q)
    return -1 if r == q - 1 else 1


def det3(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def main() -> None:
    rng = random.Random(1002)
    q = 101
    beta = 0.93
    eps = 1.0 - beta

    dephase_checks = 0
    affine_checks = 0
    g_invariance_checks = 0
    det_checks = 0
    walsh_checks = 0
    euler_checks = 0

    d_choices = [1, 2, 3, 5, 6, 10, 15, 30]
    e_choices = [1, 7, 11, 13, 77, 91, 143]

    for _ in range(3000):
        d = rng.choice(d_choices)
        e = rng.choice(e_choices)
        if math.gcd(d, e) != 1:
            continue
        assert is_squarefree(d) and is_squarefree(e)

        B0 = rng.randint(1, 20)
        if math.gcd(B0, q) != 1:
            continue
        B = d * B0
        y = rng.randint(1, 80)
        if math.gcd(y, q) != 1:
            continue
        z = e * y

        # C = d e c0 with c0 chosen large enough to make R positive.
        c0 = B0 * y + rng.randint(5, 80)
        C = d * e * c0
        R = C - B * z
        assert R > 0
        assert R % (d * e) == 0
        M = R // (d * e)

        tau = rng.uniform(-3.0, 3.0)
        chi_e = legendre_mod_prime(e, q)
        chi_left = legendre_mod_prime(-(B * e * y) // (d * e), q)
        chi_right = legendre_mod_prime(-(B * y) // d, q)
        assert chi_left == chi_right
        assert chi_e != 0

        left = (
            (R ** (beta - 1.0))
            * cmath.exp(-1j * tau * math.log(R))
            * liouville(e * y)
            * mobius_squarefree(d * e)
            * ((d * e) ** (1.0 - beta))
            * chi_left
        )
        Q = C // e - B * y
        right = (
            mobius_squarefree(d)
            * (d ** (1.0 - beta))
            * cmath.exp(-1j * tau * math.log(e))
            * (Q ** (beta - 1.0))
            * cmath.exp(-1j * tau * math.log(Q))
            * liouville(y)
            * chi_right
        )
        if abs(left - right) > 1e-9 * max(1.0, abs(left), abs(right)):
            raise AssertionError((left, right, d, e, B, C, y, tau))
        dephase_checks += 1

        assert d * M + B * y == C // e
        affine_checks += 1

        # Shared-simple a choices change h and t but not g = de.
        divs_a = [a for a in range(1, d + 1) if d % a == 0]
        a = rng.choice(divs_a)
        h = e * a
        t = d // a
        assert h * t == d * e
        g_invariance_checks += 1

        # Three points on one fixed-e line have zero affine determinant.
        ys = [rng.randint(1, max(1, c0 // max(1, B0) - 1)) for _ in range(3)]
        rows = []
        for yy in ys:
            QQ = C // e - B * yy
            if QQ % d != 0:
                raise AssertionError("divisibility lost")
            MM = QQ // d
            rows.append((1, yy, MM))
        assert det3(rows) == 0
        det_checks += 1

    # Primitive singleton Walsh multipliers are never exact zero for beta<1.
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
        if p == q:
            continue
        for chi in (-1, 1):
            alpha = -chi * (p ** eps)
            assert abs(1 + alpha) > 1e-12
            assert abs(1 - alpha) > 1e-12
            walsh_checks += 1

    # Local Euler identity: 1/(1+chi*x) = (1-chi*x)/(1-x^2), chi^2=1.
    for _ in range(1000):
        x = rng.uniform(0.001, 0.7)
        chi = rng.choice((-1, 1))
        lhs = 1.0 / (1.0 + chi * x)
        rhs = (1.0 - chi * x) / (1.0 - x * x)
        assert abs(lhs - rhs) < 1e-12
        euler_checks += 1

    print(f"dephasing identity checks: {dephase_checks}")
    print(f"affine quotient checks: {affine_checks}")
    print(f"shared-state g invariance checks: {g_invariance_checks}")
    print(f"parallel-line determinant checks: {det_checks}")
    print(f"primitive Walsh nonzero checks: {walsh_checks}")
    print(f"Euler-factor checks: {euler_checks}")
    print("G1002 CHECK PASS")


if __name__ == "__main__":
    main()
