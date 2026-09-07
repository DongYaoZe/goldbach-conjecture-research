"""Finite diagnostic for U15; not an asymptotic proof."""
import cmath
from math import gcd


def egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def inv(a, m):
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError("nonunit")
    return x % m


def primitive_root(p):
    phi = p - 1
    fac = []
    x = phi
    d = 2
    while d * d <= x:
        if x % d == 0:
            fac.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, phi // f, p) != 1 for f in fac):
            return g
    raise AssertionError


def logs_mod_prime(p):
    g = primitive_root(p)
    out = {}
    x = 1
    for j in range(p - 1):
        out[x] = j
        x = x * g % p
    return out


def chi_value(a, q, log5, log7, j5, j7):
    if gcd(a, q) != 1:
        return 0j
    # q=5*7; characters are products of the two cyclic components.
    z5 = cmath.exp(2j * cmath.pi * j5 * log5[a % 5] / 4)
    z7 = cmath.exp(2j * cmath.pi * j7 * log7[a % 7] / 6)
    return z5 * z7


def e(a, m):
    return cmath.exp(2j * cmath.pi * (a % m) / m)


def main():
    r, pi, q = 5, 7, 35
    N, h = 2, 3
    assert gcd(N * h, q) == 1
    l5, l7 = logs_mod_prime(5), logs_mod_prime(7)
    chars = [(j5, j7) for j5 in range(4) for j7 in range(6)]
    units = [x for x in range(1, q) if gcd(x, q) == 1]

    # Full CRT character expansion of e_q(N h x^{-1}).
    for n in units:
        lhs = e(N * h * inv(n, q), q)
        rhs = 0j
        for j5, j7 in chars:
            tau = sum(chi_value(a, q, l5, l7, j5, j7) * e(a, q) for a in units)
            eta_a = chi_value(N * h, q, l5, l7, j5, j7)
            eta_n = chi_value(n, q, l5, l7, j5, j7)
            rhs += tau * eta_a.conjugate() * eta_n
        assert abs(lhs - rhs / len(units)) < 2e-10

    # Centered giant-prime expansion: retain only characters nonprincipal on pi.
    for n in units:
        direct = e((N * h * inv(r, pi) * inv(n, pi)) % pi, pi) + 1 / (pi - 1)
        rhs = 0j
        for j7 in range(6):
            if j7 == 0:  # principal character on the giant prime
                continue
            tau_pi = sum(
                cmath.exp(2j * cmath.pi * j7 * l7[a % 7] / 6) * e(a, pi)
                for a in range(1, pi)
            )
            # The residual factor e_r(N h rbar nbar) is handled outside.
            chi_pi_a = cmath.exp(2j * cmath.pi * j7 * l7[(N * h * inv(r, pi)) % pi] / 6)
            chi_pi_n = cmath.exp(2j * cmath.pi * j7 * l7[n % pi] / 6)
            rhs += tau_pi * chi_pi_a.conjugate() * chi_pi_n / (pi - 1)
        assert abs(direct - rhs) < 2e-10

    # h-orthogonality for a short block H<q.
    hs = [1, 2, 3]
    aa = [1 + 2j, -2 + 1j, 3 - 1j]
    lhs = 0.0
    for j5, j7 in chars:
        z = sum(a * chi_value(x, q, l5, l7, j5, j7).conjugate() for a, x in zip(aa, hs))
        lhs += abs(z) ** 2
    rhs = len(units) * sum(abs(a) ** 2 for a in aa)
    assert abs(lhs - rhs) < 2e-8
    print("U15_CRT_CHARACTER_H_CHECK_PASS")


if __name__ == "__main__":
    main()
