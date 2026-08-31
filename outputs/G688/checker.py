from fractions import Fraction
from itertools import product
from math import pi


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        ok = True
        p = 2
        while p * p <= x:
            if x % p == 0:
                ok = False
                break
            p += 1
        if ok:
            out.append(x)
    return out


def sigma_local(ell, a1, a2, c):
    """Low-prime affine singular-series factor on the legal material residue domain."""
    if c % ell == 0:
        assert a1 % ell and a2 % ell
        return Fraction(ell, ell - 1)
    assert not (a1 % ell == 0 and a2 % ell == 0)
    if a1 % ell == 0 or a2 % ell == 0:
        return Fraction(ell, ell - 1)
    return Fraction(ell * (ell - 2), (ell - 1) ** 2)


def local_domain(ell, c):
    for a1 in range(ell):
        for a2 in range(ell):
            if c % ell == 0:
                if a1 == 0 or a2 == 0:
                    continue
            else:
                if a1 == 0 and a2 == 0:
                    continue
            yield a1, a2


def local_mean(ell, c):
    vals = [sigma_local(ell, a1, a2, c) for a1, a2 in local_domain(ell, c)]
    return sum(vals, Fraction(0)) / len(vals)


def check_local_means_and_centered_formula():
    for ell in [3, 5, 7, 11, 13, 17, 19, 23, 31]:
        # ell does not divide c
        c = 1
        mean = Fraction(ell * ell, ell * ell - 1)
        assert local_mean(ell, c) == mean
        delta = Fraction(ell, (ell - 1) ** 2)
        for a1, a2 in local_domain(ell, c):
            x = int(a1 == 0) + int(a2 == 0)
            rhs = mean + delta * (Fraction(x, 1) - Fraction(2, ell + 1))
            assert sigma_local(ell, a1, a2, c) == rhs

        vals = [sigma_local(ell, a1, a2, c) - mean for a1, a2 in local_domain(ell, c)]
        var = sum((v * v for v in vals), Fraction(0)) / len(vals)
        want_var = Fraction(2 * ell * ell, (ell - 1) ** 3 * (ell + 1) ** 2)
        assert var == want_var

        # ell divides c: local factor is constant on the legal domain
        c = ell
        want = Fraction(ell, ell - 1)
        assert local_mean(ell, c) == want
        assert all(sigma_local(ell, a1, a2, c) == want for a1, a2 in local_domain(ell, c))
    print("PASS local means, centered residue formula, and variance")


def finite_crt_mean(primes, c):
    domains = []
    for ell in primes:
        domains.append([(a1, a2, sigma_local(ell, a1, a2, c)) for a1, a2 in local_domain(ell, c)])
    total = Fraction(0)
    count = 0
    for tup in product(*domains):
        value = Fraction(2, 1)  # unconditioned parity local factor
        for _, _, sig in tup:
            value *= sig
        total += value
        count += 1
    return total / count


def check_crt_constant_projection():
    for ps in ([3], [3, 5], [3, 5, 7]):
        for c in [1, 3, 5, 15, 21]:
            got = finite_crt_mean(ps, c)
            want = Fraction(2, 1)
            for ell in ps:
                want *= Fraction(ell, ell - 1) if c % ell == 0 else Fraction(ell * ell, ell * ell - 1)
            assert got == want, (ps, c, got, want)
    print("PASS finite CRT constant projection")


def check_infinite_constant_calibration():
    ps = primes_upto(2000)
    for c in [1, 3, 5, 15, 105]:
        partial = 2.0
        for ell in ps:
            if ell < 3 or ell >= 1000:
                continue
            partial *= ell / (ell - 1) if c % ell == 0 else ell * ell / (ell * ell - 1)
        limit = pi * pi / 4.0
        for ell in ps:
            if ell > 2 and c % ell == 0:
                limit *= 1.0 + 1.0 / ell
        assert abs(partial - limit) < 0.01
        print(f"c={c}: partial={partial:.9f}, predicted_limit={limit:.9f}")
    print("PASS infinite-product calibration")


if __name__ == "__main__":
    check_local_means_and_centered_formula()
    check_crt_constant_projection()
    check_infinite_constant_calibration()
    print("ALL G688 CHECKS PASS")
