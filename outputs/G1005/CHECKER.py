import cmath
import itertools
import math
import random


def mu_squarefree_divisor(e, primes):
    k = 0
    x = e
    for p in primes:
        if x % p == 0:
            k += 1
            x //= p
    assert x == 1
    return -1 if k % 2 else 1


def divisors_from_primes(primes):
    out = []
    for mask in range(1 << len(primes)):
        e = 1
        for i, p in enumerate(primes):
            if mask >> i & 1:
                e *= p
        out.append(e)
    return out


def walsh_ratio_direct(primes, z0, k2, F):
    q = math.prod(primes)
    total = 0.0
    for e in divisors_from_primes(primes):
        total += mu_squarefree_divisor(e, primes) * math.log(e * k2) * F(
            z0 + 2.0 * math.log(e) - math.log(q)
        )
    return total


def repeated_difference(primes, z0, k2, F):
    q = math.prod(primes)
    x0 = z0 - math.log(q)

    def G(x):
        return (math.log(k2) + 0.5 * (x - x0)) * F(x)

    values = {(): G(x0)}
    # Direct finite-difference expansion is cleaner and exact enough numerically.
    total = 0.0
    r = len(primes)
    for mask in range(1 << r):
        shift = 0.0
        bits = 0
        for i, p in enumerate(primes):
            if mask >> i & 1:
                shift += 2.0 * math.log(p)
                bits += 1
        total += ((-1) ** (r - bits)) * G(x0 + shift)
    return ((-1) ** r) * total


def fourier_factor_direct(primes, tau, k2):
    q = math.prod(primes)
    total = 0j
    for e in divisors_from_primes(primes):
        d = q // e
        total += (
            mu_squarefree_divisor(e, primes)
            * math.log(e * k2)
            * cmath.exp(1j * tau * math.log(e / d))
        )
    return total


def fourier_factor_product(primes, tau, k2):
    q = math.prod(primes)
    expv = {p: cmath.exp(2j * tau * math.log(p)) for p in primes}
    Z = 1 + 0j
    for p in primes:
        Z *= 1 - expv[p]

    Zp = 0j
    for p in primes:
        term = -2j * math.log(p) * expv[p]
        for r in primes:
            if r != p:
                term *= 1 - expv[r]
        Zp += term

    return cmath.exp(-1j * tau * math.log(q)) * (
        math.log(k2) * Z + Zp / (2j)
    )


def check_ratio_finite_difference():
    profiles = [
        lambda x: math.exp(-0.4 * x * x),
        lambda x: 1.0 + 0.1 * x + 0.02 * x * x,
        lambda x: math.cos(0.7 * x) + 1.3,
    ]
    cases = 0
    for primes in ([2, 3], [2, 5], [3, 5, 7], [2, 3, 5, 7]):
        for z0 in (-1.1, 0.2, 1.7):
            for k2 in (2, 11, 101):
                for F in profiles:
                    a = walsh_ratio_direct(primes, z0, k2, F)
                    b = repeated_difference(primes, z0, k2, F)
                    if abs(a - b) > 1e-9 * (1 + abs(a) + abs(b)):
                        raise AssertionError((primes, z0, k2, a, b))
                    cases += 1
    print(f"PASS ratio finite-difference identity cases={cases}")


def check_fourier_factorization():
    cases = 0
    for primes in ([2], [2, 3], [2, 5], [3, 5, 7], [2, 3, 5, 7]):
        for tau in (-1.7, -0.2, 0.0, 0.13, 0.8, 1.9):
            for k2 in (1, 2, 19, 997):
                a = fourier_factor_direct(primes, tau, k2)
                b = fourier_factor_product(primes, tau, k2)
                if abs(a - b) > 2e-10 * (1 + abs(a) + abs(b)):
                    raise AssertionError((primes, tau, k2, a, b))
                cases += 1
    print(f"PASS Fourier factorization cases={cases}")


def check_center_and_material_obstruction():
    for primes in ([2, 3], [2, 5], [3, 5, 7], [2, 3, 5, 7]):
        val = fourier_factor_product(primes, 0.0, 37)
        if abs(val) > 1e-12:
            raise AssertionError((primes, val))
    q6 = fourier_factor_product([2, 3], 1.0, 1)
    if abs(q6) < 2.0:
        raise AssertionError(q6)
    print(
        "PASS composite center vanishing and q=6 material obstruction "
        f"|C_6(1;1)|={abs(q6):.12f}"
    )


def check_two_prime_grouping():
    rng = random.Random(1005)
    cases = 0
    for r in range(2, 8):
        primes = list(range(r))
        p, s = 0, 1
        rest = primes[2:]
        for _ in range(200):
            vals = {mask: rng.uniform(-3, 3) for mask in range(1 << r)}
            lhs = 0.0
            for mask, v in vals.items():
                lhs += (-1 if mask.bit_count() % 2 else 1) * v

            rhs = 0.0
            for u_bits in range(1 << len(rest)):
                mask = 0
                for j, idx in enumerate(rest):
                    if u_bits >> j & 1:
                        mask |= 1 << idx
                sign = -1 if u_bits.bit_count() % 2 else 1
                d2 = (
                    vals[mask | (1 << p) | (1 << s)]
                    - vals[mask | (1 << p)]
                    - vals[mask | (1 << s)]
                    + vals[mask]
                )
                rhs += sign * d2
            if abs(lhs - rhs) > 1e-10 * (1 + abs(lhs) + abs(rhs)):
                raise AssertionError((r, lhs, rhs))
            cases += 1
    print(f"PASS exact two-prime grouping cases={cases}")


def check_harmonic_restoration():
    prime_sets = ([2, 3], [2, 3, 5], [2, 3, 5, 7], [3, 5, 11, 13])
    for primes in prime_sets:
        lhs = 0.0
        for e in divisors_from_primes(primes):
            omega = sum(1 for p in primes if e % p == 0)
            lhs += (2 ** omega) / e
        rhs = math.prod(1 + 2 / p for p in primes)
        if abs(lhs - rhs) > 1e-12:
            raise AssertionError((primes, lhs, rhs))
        c = math.prod(primes)
        if rhs > (1 + math.log(c)) ** 2 + 1e-12:
            raise AssertionError((primes, rhs, (1 + math.log(c)) ** 2))
    print("PASS harmonic restoration identity and finite upper bound")


def main():
    check_ratio_finite_difference()
    check_fourier_factorization()
    check_center_and_material_obstruction()
    check_two_prime_grouping()
    check_harmonic_restoration()
    print("G1005_CHECKER=PASS")


if __name__ == "__main__":
    main()
