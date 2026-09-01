from fractions import Fraction
from math import pi, prod
import cmath
import random


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def finite_A(c, ps):
    z = Fraction(2, 1)
    for p in ps:
        if p == 2:
            continue
        if c % p == 0:
            z *= Fraction(p, p - 1)
        else:
            z *= Fraction(p * p, p * p - 1)
    return z


def closed_A(c):
    f = pi * pi / 4.0
    for p in primes_upto(abs(c)):
        if p > 2 and c % p == 0:
            f *= (1.0 + 1.0 / p)
    return f


def F(m):
    out = Fraction(1, 1)
    for p in primes_upto(abs(m)):
        if p > 2 and m % p == 0:
            out *= Fraction(p - 1, p - 2)
    return out


def F_divisor(m):
    ps = [p for p in primes_upto(abs(m)) if p > 2 and m % p == 0]
    total = Fraction(0, 1)
    for mask in range(1 << len(ps)):
        term = Fraction(1, 1)
        for j, p in enumerate(ps):
            if mask >> j & 1:
                term *= Fraction(1, p - 2)
        total += term
    return total


def sigma(p, divides):
    if divides:
        return Fraction(p, p - 1)
    return Fraction(p * (p - 2), (p - 1) ** 2)


def local_mean(p, c):
    if c % p == 0:
        return Fraction(p, p - 1)
    return Fraction(p * p, p * p - 1)


def check_gauge():
    worst = 0.0
    rng = random.Random(820)
    for _ in range(3000):
        I = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        V = complex(rng.uniform(-3, 3), rng.uniform(-3, 3))
        S = complex(rng.uniform(-2, 4), rng.uniform(-2, 2))
        A = rng.uniform(0.5, 4.0)
        U = I - V
        A0 = (A - 1.0) * V
        A1 = (S - A) * V
        B = I - S * V
        J = I - A * V
        worst = max(worst, abs(U - (A0 + A1 + B)), abs(J - (A1 + B)))
    assert worst < 1e-12
    return worst


def check_constant_projection():
    # Partial Euler products converge to the closed form; use 5000 for a clear diagnostic.
    ps = primes_upto(5000)
    errors = []
    for c in [1, 3, 5, 15, 21, 35, 105, -15]:
        a = float(finite_A(c, ps))
        b = closed_A(c)
        errors.append(abs(a - b) / b)
    assert max(errors) < 0.001
    return max(errors)


def check_singular_factorization():
    # Verify local product equals 2*C2_partial*F(A)F(B)F(C) for pairwise-coprime ABC.
    ps = [p for p in primes_upto(97) if p > 2]
    samples = [(3, 5, 14), (5, 7, 6), (7, 11, 30), (9, 25, 14), (11, 13, 30)]
    for A, B, C in samples:
        assert __import__('math').gcd(A, B) == 1
        assert __import__('math').gcd(A * B, C) == 1
        left = Fraction(2, 1)
        base = Fraction(2, 1)
        corr = Fraction(1, 1)
        for p in ps:
            left *= sigma(p, (A * B * C) % p == 0)
            base *= Fraction(p * (p - 2), (p - 1) ** 2)
            if (A * B * C) % p == 0:
                corr *= Fraction(p - 1, p - 2)
        assert left == base * corr
        # Since divisor sets are disjoint, correction splits.
        corr2 = Fraction(1, 1)
        for m in (A, B, C):
            for p in ps:
                if m % p == 0:
                    corr2 *= Fraction(p - 1, p - 2)
        assert corr == corr2


def check_F_expansion():
    for m in [1, 3, 5, 9, 15, 21, 45, 105, 315]:
        assert F(m) == F_divisor(m)


def check_centered_ladder():
    rng = random.Random(1820)
    ps = [3, 5, 7, 11]
    for c in [1, 3, 5, 15]:
        means = [local_mean(p, c) for p in ps]
        for _ in range(100):
            # Choose arbitrary local sigma values to test pure difference-of-products algebra.
            vals = [Fraction(rng.randint(1, 30), rng.randint(1, 20)) for _ in ps]
            lhs = prod(vals, start=Fraction(1, 1)) - prod(means, start=Fraction(1, 1))
            rhs = Fraction(0, 1)
            for j in range(len(ps)):
                rhs += (prod(vals[:j], start=Fraction(1, 1))
                        * (vals[j] - means[j])
                        * prod(means[j + 1:], start=Fraction(1, 1)))
            assert lhs == rhs


def check_centered_local_formula():
    # Enumerate primitive pairs mod p for p not dividing c and verify exact mean and centered formula.
    for p in [3, 5, 7, 11, 13]:
        vals = []
        centered_sum = Fraction(0, 1)
        m = Fraction(p * p, p * p - 1)
        for a1 in range(p):
            for a2 in range(p):
                if a1 == 0 and a2 == 0:
                    continue
                onezero = (a1 == 0) + (a2 == 0)
                s = Fraction(p, p - 1) if onezero else Fraction(p * (p - 2), (p - 1) ** 2)
                formula = m + Fraction(p, (p - 1) ** 2) * (
                    Fraction(int(a1 == 0) + int(a2 == 0), 1) - Fraction(2, p + 1)
                )
                assert s == formula
                vals.append(s)
                centered_sum += s - m
        assert centered_sum == 0
        assert sum(vals, Fraction(0, 1)) / len(vals) == m


def check_hermitian_scalar():
    rng = random.Random(2820)
    for _ in range(1000):
        x = complex(rng.uniform(-2, 2), rng.uniform(-2, 2))
        k = rng.uniform(-5, 5)
        left = k * x + k * x.conjugate()
        right = 2 * k * x.real
        assert abs(left - right) < 1e-12


def main():
    worst_gauge = check_gauge()
    euler_rel = check_constant_projection()
    check_singular_factorization()
    check_F_expansion()
    check_centered_ladder()
    check_centered_local_formula()
    check_hermitian_scalar()
    print(f"gauge_max_error={worst_gauge:.3e}")
    print(f"constant_projection_partial_euler_max_relative_error={euler_rel:.3e}")
    print("singular_series_factorization=PASS")
    print("squarefree_F_expansion=PASS")
    print("constant_centered_euler_ladder=PASS")
    print("centered_local_formula_and_uniform_mean=PASS")
    print("hermitian_scalar_pairing=PASS")
    print("ALL G820 CHECKS PASSED")


if __name__ == "__main__":
    main()
