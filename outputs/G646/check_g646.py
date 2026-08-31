from __future__ import annotations

from fractions import Fraction
from math import gcd


def primes_upto(n: int) -> list[int]:
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in out if p * p <= x):
            out.append(x)
    return out


def nu_bruteforce(A: int, B: int, C: int, ell: int) -> int:
    # Choose one solution Au-Bv=C modulo ell when possible, then count roots
    # of (u+Bt)(v+At). For legal primitive cases this is independent of the
    # chosen solution.
    sol = None
    for u in range(ell):
        for v in range(ell):
            if (A * u - B * v - C) % ell == 0:
                sol = (u, v)
                break
        if sol:
            break
    if sol is None:
        raise AssertionError("no modular solution")
    u0, v0 = sol
    roots = 0
    for t in range(ell):
        if ((u0 + B * t) * (v0 + A * t)) % ell == 0:
            roots += 1
    return roots


def closed_nu(A: int, B: int, C: int, ell: int) -> int:
    return 1 if (A * B * C) % ell == 0 else 2


def local_factor(A: int, B: int, C: int, ell: int) -> Fraction:
    nu = closed_nu(A, B, C, ell)
    return (Fraction(1, 1) - Fraction(nu, ell)) / (Fraction(1, 1) - Fraction(1, ell)) ** 2


def ramanujan_prime(C: int, ell: int) -> int:
    return ell - 1 if C % ell == 0 else -1


def closed_local_via_modes(A: int, B: int, C: int, ell: int) -> Fraction:
    # Euler factor of rad(AB)/phi(rad(AB)) times the Ramanujan product over
    # primes coprime to AB.
    if (A * B) % ell == 0:
        return Fraction(ell, ell - 1)
    return Fraction(1, 1) + Fraction(ramanujan_prime(C, ell), (ell - 1) ** 2)


def check_root_and_mode_identities() -> int:
    ps = primes_upto(43)
    count = 0
    for A in range(1, 35):
        for B in range(1, 35):
            if gcd(A, B) != 1:
                continue
            for C in range(1, 25):
                if gcd(A * B, C) != 1:
                    continue
                # Legal parity/admissibility condition: nu(2)=1, equivalent
                # to 2|ABC. If not, the two-prime system is parity-obstructed.
                if (A * B * C) % 2 != 0:
                    continue
                for ell in ps:
                    got = nu_bruteforce(A, B, C, ell)
                    want = closed_nu(A, B, C, ell)
                    assert got == want, (A, B, C, ell, got, want)
                    assert local_factor(A, B, C, ell) == closed_local_via_modes(A, B, C, ell)
                    count += 1
    return count


def check_finite_euler_products() -> int:
    ps = primes_upto(29)
    cases = 0
    for A, B, C in [
        (2, 3, 5),
        (3, 4, 5),
        (5, 6, 7),
        (7, 8, 9),
        (9, 10, 7),
        (11, 12, 5),
    ]:
        if gcd(A, B) != 1 or gcd(A * B, C) != 1 or (A * B * C) % 2:
            continue
        direct = Fraction(1, 1)
        modes = Fraction(1, 1)
        for ell in ps:
            direct *= local_factor(A, B, C, ell)
            modes *= closed_local_via_modes(A, B, C, ell)
        assert direct == modes
        cases += 1
    return cases


def check_uniform_gap_bound() -> None:
    # Rigorous paper proof used in RESULT:
    # C2 = (3/4) prod_{p>=5}(1-1/(p-1)^2).
    # prod(1-x_i) >= 1-sum x_i and
    # sum_{p>=5}1/(p-1)^2 <= sum_{m>=4}1/m^2 < 5/16.
    # Hence C2 > (3/4)(11/16)=33/64 and 2*C2 > 33/32.
    lower_C2 = Fraction(3, 4) * Fraction(11, 16)
    assert lower_C2 == Fraction(33, 64)
    assert 2 * lower_C2 == Fraction(33, 32)
    assert 2 * lower_C2 - 1 == Fraction(1, 32)

    # Diagnostic finite twin-prime product: it should already lie well above
    # the rigorous 33/32 lower bound for 2*C2.
    prod = Fraction(2, 1)
    for p in primes_upto(997):
        if p == 2:
            continue
        prod *= Fraction((p - 1) ** 2 - 1, (p - 1) ** 2)
    assert prod > Fraction(33, 32)


def check_scale_identities() -> int:
    # Exact rational exponent ledger for beta in the strict U1 strip.
    vals = [Fraction(9, 16) + Fraction(j, 10000) for j in range(1, 200)]
    checked = 0
    for beta in vals:
        if not (Fraction(9, 16) < beta < Fraction(7, 12)):
            continue
        h = beta - Fraction(1, 2)
        r = 2 * beta - 1
        g = Fraction(3, 2) - 2 * beta
        # R=H^2, RG=Q0, HRG=P at exponent level.
        assert r == 2 * h
        assert r + g == Fraction(1, 2)
        assert h + r + g == beta
        # Reduced affine prime-pair slopes A,B have size HR=H^3;
        # containing t-interval has exponent G-HR = 3-5 beta >0.
        assert h + r == 3 * h
        texp = g - (h + r)
        assert texp == 3 - 5 * beta
        assert texp > 0
        checked += 1
    return checked


if __name__ == "__main__":
    n1 = check_root_and_mode_identities()
    n2 = check_finite_euler_products()
    check_uniform_gap_bound()
    n3 = check_scale_identities()
    print(f"local-root/mode identities checked: {n1}")
    print(f"finite Euler-product cases checked: {n2}")
    print(f"U1 exponent ledgers checked: {n3}")
    print("uniform singular-series gap proof target: S(A,B,C)-1 > 1/32")
    print("G646 exact structural checks: PASS")
