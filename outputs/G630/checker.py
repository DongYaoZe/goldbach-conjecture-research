from fractions import Fraction
from math import gcd

# G630 diagnostic checker. Exact integer/Fraction arithmetic only.
# It tests the r_g=2 2-adic anatomy, exact quadratic-character sign,
# and the h-v factorization of the bare physical outer coefficient.


def factor(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            out.append((d, e))
        d = 3 if d == 2 else d + 2
    if n > 1:
        out.append((n, 1))
    return out


def rad(n):
    r = 1
    for p, _ in factor(n):
        r *= p
    return r


def mu(n):
    if n == 1:
        return 1
    fs = factor(n)
    if any(e > 1 for _, e in fs):
        return 0
    return -1 if len(fs) % 2 else 1


def v2(n):
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return e


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return -1 if x == p - 1 else 1


def chi2(n, nu, kind=1):
    if nu == 0:
        return 1
    if n % 2 == 0:
        return 0
    r = n % (1 << nu)
    if nu == 2:
        return 1 if r == 1 else -1  # chi_{-4}
    if nu == 3:
        if kind == 1:               # chi_8=(2/.)
            return 1 if r in (1, 7) else -1
        else:                       # chi_{-8}=(-2/.)
            return 1 if r in (1, 3) else -1
    raise ValueError(nu)


def make_chi(nu, odd_primes=(), kind=1):
    q0 = (1 << nu) if nu else 1
    for p in odd_primes:
        q0 *= p

    def chi(n):
        z = chi2(n, nu, kind)
        if z == 0:
            return 0
        for p in odd_primes:
            z *= legendre(n, p)
            if z == 0:
                return 0
        return z

    return q0, chi


def phi(n):
    z = n
    for p, _ in factor(n):
        z = z // p * (p - 1)
    return z


def kappa(q0, chi, a, c):
    s = 0
    for r in range(q0):
        if gcd(r, q0) == 1:
            s += chi(r) * chi(c - a * r)
    return Fraction(s, phi(q0))


def r_g(q0, c):
    return q0 // gcd(q0, c)


# 1. Pure 2-adic valuation classification.
val_cases = 0
for nu in (2, 3):
    for C2 in range(0, 7):
        for B2 in range(0, 4):
            for eps_u in (0, 1):
                t = B2 + eps_u
                g2 = min(t, C2)
                c2 = C2 - g2
                primitive_squarefree_2 = g2 <= 1
                actual_r2 = primitive_squarefree_2 and c2 == nu - 1
                predicted = (
                    C2 in (nu - 1, nu)
                    and t == C2 - (nu - 1)
                    and t <= 1
                )
                assert actual_r2 == predicted, (nu, C2, B2, eps_u, c2, g2)
                val_cases += 1


# 2. Exact local/global kappa on r_g=2: kappa = -chi(-a).
# Include conductor 4, both conductor-8 characters, and odd tensor factors.
kappa_cases = 0
models = [
    make_chi(2, ()),
    make_chi(2, (3,)),
    make_chi(2, (7,)),
    make_chi(3, (), 1),
    make_chi(3, (), 2),
    make_chi(3, (3,), 1),
    make_chi(3, (5,), 2),
]
for q0, chi in models:
    nu = v2(q0)
    qodd = q0 >> nu
    # c has exactly nu-1 powers of 2 and is divisible by qodd.
    for mult in range(1, 8, 2):
        c = (1 << (nu - 1)) * qodd * mult
        if v2(c) != nu - 1:
            continue
        for a in range(1, min(80, q0 * 3)):
            if gcd(a, c) != 1:
                continue
            kap = kappa(q0, chi, a, c)
            assert kap.denominator == 1
            assert kap.numerator == -chi(-a), (q0, a, c, kap, chi(-a))
            # Pointwise coherent identity, including nonunits.
            eps = -chi(-a)
            for n in range(0, 3 * q0 + 1):
                assert chi(c - a * n) == eps * chi(n), (q0, a, c, n)
            kappa_cases += 1


# 3. h-v factorization of the full bare r_g=2 physical coefficient.
hv_cases = 0
for q0, chi in models:
    nu = v2(q0)
    qodd = q0 >> nu
    # Two legal target valuations: nu-1 and nu. Add odd conductor/extra target primes.
    for C2 in (nu - 1, nu):
        C = (1 << C2) * qodd * 5 * 7
        for B in range(1, 16):
            for u in range(1, 100):
                if mu(u) == 0:
                    continue
                g = gcd(B * u, C)
                if mu(g) == 0:
                    continue
                c = C // g
                if r_g(q0, c) != 2:
                    continue
                a = B * u // g
                if gcd(a, c) != 1:
                    raise AssertionError('primitive gcd failure')
                kap = kappa(q0, chi, a, c)
                assert kap.denominator == 1 and abs(kap.numerator) == 1

                h = gcd(u, rad(C))
                v = u // h
                assert gcd(v, C) == 1
                gh = gcd(B * h, C)
                assert gh == g
                ah = B * h // gh
                kap_h = kappa(q0, chi, ah, c)

                lhs = mu(u) * mu(g) * kap
                rhs = mu(h) * mu(g) * kap_h * mu(v) * chi(v)
                assert lhs == rhs, (q0, B, C, u, h, v, lhs, rhs)
                hv_cases += 1


# 4. When v2(C)=nu and B is odd, the natural u=v (r=1) / u=2v (r=2)
# pair has opposite bare arithmetic coefficient, but different g by a factor 2.
pair_cases = 0
for q0, chi in models:
    nu = v2(q0)
    qodd = q0 >> nu
    C = (1 << nu) * qodd * 5
    for B in range(1, 12, 2):
        for v in range(1, 60, 2):
            if gcd(v, C) != 1 or mu(v) == 0:
                continue
            u1, u2 = v, 2 * v
            g1, g2 = gcd(B * u1, C), gcd(B * u2, C)
            if mu(g1) == 0 or mu(g2) == 0:
                continue
            c1, c2 = C // g1, C // g2
            if r_g(q0, c1) != 1 or r_g(q0, c2) != 2:
                continue
            a1, a2 = B * u1 // g1, B * u2 // g2
            assert a1 == a2
            w1 = mu(u1) * mu(g1) * kappa(q0, chi, a1, c1)
            w2 = mu(u2) * mu(g2) * kappa(q0, chi, a2, c2)
            assert g2 == 2 * g1
            assert w2 == -w1
            pair_cases += 1

print('G630 EXACT DIAGNOSTICS PASS')
print('valuation_cases', val_cases)
print('r_g2_kappa_cases', kappa_cases)
print('h_v_factorization_cases', hv_cases)
print('r1_r2_pair_cases', pair_cases)
print('r_g=2: exact support + kappa=-chi(-a) + bare outer mu(v)chi(v) factorization verified.')
