import cmath
import math
from fractions import Fraction


def factor_primes(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def primitive_root_prime(p):
    phi = p - 1
    fac = factor_primes(phi)
    for g in range(2, p):
        if all(pow(g, phi // ell, p) != 1 for ell in fac):
            return g
    raise ValueError(p)


def char_prime(p, k, a):
    a %= p
    if a == 0:
        return 0j
    g = primitive_root_prime(p)
    cur = 1
    logs = {}
    for j in range(p - 1):
        logs[cur] = j
        cur = cur * g % p
    return cmath.exp(2j * math.pi * k * logs[a] / (p - 1))


def induced_char(q, ks, a):
    if math.gcd(a, q) > 1:
        return 0j
    z = 1 + 0j
    for p, k in ks.items():
        z *= char_prime(p, k, a)
    return z


def tau(q, ks, A):
    return sum(induced_char(q, ks, x) * cmath.exp(2j * math.pi * A * x / q) for x in range(q))


def tau_primitive(r, ks):
    if r == 1:
        return 1 + 0j
    return sum(induced_char(r, ks, x) * cmath.exp(2j * math.pi * x / r) for x in range(r))


def chi_star(r, ks, a):
    if r == 1:
        return 1 + 0j
    return induced_char(r, ks, a)


def ramanujan(s, A):
    if s == 1:
        return 1 + 0j
    return sum(cmath.exp(2j * math.pi * A * x / s) for x in range(s) if math.gcd(x, s) == 1)


def mu_squarefree(n):
    return (-1) ** len(factor_primes(n))


def verify_gauss_factorization():
    qs = [15, 21, 33, 35, 55, 65, 77, 105]
    maxerr = 0.0
    count = 0
    for q in qs:
        ps = factor_primes(q)
        for mask in range(1 << len(ps)):
            r = 1
            ks = {}
            for i, p in enumerate(ps):
                if (mask >> i) & 1:
                    r *= p
                    ks[p] = 1  # a nonprincipal local character; all p here are odd
            s = q // r
            for A in range(1, 2 * q + 1):
                lhs = tau(q, ks, A)
                if r > 1 and math.gcd(A, r) > 1:
                    rhs = 0j
                else:
                    rhs = (
                        chi_star(r, ks, s)
                        * chi_star(r, ks, A).conjugate()
                        * tau_primitive(r, ks)
                        * ramanujan(s, A)
                    )
                err = abs(lhs - rhs)
                maxerr = max(maxerr, err)
                count += 1
                assert err < 1e-8, (q, r, s, A, lhs, rhs, err)

    for q in qs:
        ps = factor_primes(q)
        for mask in range(1 << len(ps)):
            r = 1
            ks = {}
            for i, p in enumerate(ps):
                if (mask >> i) & 1:
                    r *= p
                    ks[p] = 1
            s = q // r
            lhs = mu_squarefree(q) * tau(q, ks, 1)
            rhs = mu_squarefree(r) * chi_star(r, ks, s) * tau_primitive(r, ks)
            assert abs(lhs - rhs) < 1e-8
    return count, maxerr


def verify_exponents():
    # Q-exponents: H=Q^(2 beta - 1), U=Q^(2 beta), critical moment=Q^(1+2 beta).
    for beta in [Fraction(4, 7), Fraction(7, 12)]:
        sigma1 = 1 - beta
        sigma2 = Fraction(3, 2) - beta
        # Piece A/B and B/C formulas agree at their switch points.
        assert Fraction(3, 2) * sigma1 == 1 - beta + sigma1 / 2
        assert 1 - beta + sigma2 / 2 == Fraction(5, 2) - 2 * beta - sigma2 / 2
        # Deepest large-lift case is strongly power-saving even at S=Q.
        assert Fraction(2, 1) - 2 * beta > 0
    # Uniform large-lift theorem may take any delta < 5/12 over the whole open M2 strip.
    delta = Fraction(1, 100)
    assert delta < Fraction(5, 12)
    q_gain = Fraction(3, 2) * delta
    n_gain = q_gain / 2
    assert n_gain == Fraction(3, 400)
    return q_gain, n_gain


if __name__ == '__main__':
    count, maxerr = verify_gauss_factorization()
    q_gain, n_gain = verify_exponents()
    print(f'Gauss/Ramanujan factorization cases: {count}')
    print(f'max numerical error: {maxerr:.3e}')
    print('primitive-numerator mu(s) cancellation: verified')
    print(f'example delta=1/100: moment gain Q^(-{q_gain}), final gain N^(-{n_gain})')
