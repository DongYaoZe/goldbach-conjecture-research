import cmath
import itertools
import math
from fractions import Fraction


def factor_distinct(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            n //= d
            if n % d == 0:
                return None
        d += 1
    if n > 1:
        out.append(n)
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    return sum(math.gcd(a, n) == 1 for a in range(1, n + 1))


def distinct_prime_factors(n):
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


def primitive_root(p):
    fs = distinct_prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in fs):
            return g
    raise RuntimeError(p)


def local_log(p):
    g = primitive_root(p)
    out = {}
    x = 1
    for j in range(p - 1):
        out[x] = j
        x = x * g % p
    return out


def primitive_chars_squarefree(r):
    ps = factor_distinct(r)
    assert ps is not None
    logs = {p: local_log(p) for p in ps}
    ranges = [range(1, p - 1) for p in ps]
    for ks in itertools.product(*ranges):
        def chi(a, ks=ks):
            if math.gcd(a, r) != 1:
                return 0j
            z = 1 + 0j
            for p, k in zip(ps, ks):
                z *= cmath.exp(2j * math.pi * k * logs[p][a % p] / (p - 1))
            return z
        yield chi


def e(q, a):
    return cmath.exp(2j * math.pi * (a % q) / q)


def gauss(chi, q):
    return sum(chi(x) * e(q, x) for x in range(q))


# 1. Exact primitive Gauss/dual-character divisor formula.
checked = 0
for r in [5, 7, 11, 13, 15, 17, 19, 21, 33, 35]:
    units = [a for a in range(1, r) if math.gcd(a, r) == 1]
    for a in units[:7]:
        for b in units[:7]:
            lhs = 0j
            for chi in primitive_chars_squarefree(r):
                lhs += gauss(chi, r) * chi(a) * chi(b).conjugate()
            c = b * pow(a, -1, r) % r
            rhs = 0j
            for d in divisors(r):
                t = r // d
                phase = 1 if d == 1 else e(d, c * pow(t, -1, d))
                rhs += phi(d) * phase
            assert abs(lhs - rhs) < 2e-7, (r, a, b, lhs, rhs)
            checked += 1
print("PASS primitive Gauss divisor formula", checked)

# 2. Prime-conductor full toy M2 reassembly.
toys = 0
for p in [11, 13, 17, 19, 23]:
    N = 2
    hs = list(range(1, min(7, p)))
    us = [u for u in range(2, min(10, p)) if math.gcd(u, p) == 1]
    ah = {h: (1 + 2 * h) / 7 for h in hs}
    bu = {u: ((-1) ** u) * (u + 1) / 11 for u in us}
    lhs = 0j
    for chi in primitive_chars_squarefree(p):
        H = sum(ah[h] * chi(h).conjugate() for h in hs)
        U = sum(bu[u] * chi(u) for u in us)
        lhs += gauss(chi, p) * chi(N).conjugate() * H * U
    lhs /= p - 1
    physical = sum(
        ah[h] * bu[u] * e(p, N * h * pow(u, -1, p))
        for h in hs for u in us
    )
    correction = sum(ah.values()) * sum(bu.values()) / (p - 1)
    assert abs(lhs - physical - correction) < 5e-7
    toys += 1
print("PASS prime joint-moment reassembly", toys)

# 3. Bettin--Chandee literal joint-h exponent comparison.
# Physical critical target exponent is beta+1/2 in N.
# BC Theorem 1 terms become 39 beta/20 and 2 beta-1/16.
for beta in [Fraction(4, 7), Fraction(23, 40), Fraction(7, 12)]:
    critical = beta + Fraction(1, 2)
    bc1 = Fraction(39, 20) * beta
    bc2 = 2 * beta - Fraction(1, 16)
    assert bc1 - critical == (19 * beta - 10) / 20
    assert bc2 - critical == beta - Fraction(9, 16)
    assert bc1 > critical
    assert bc2 > critical
print("PASS Bettin-Chandee joint-h exponent no-go")

# 4. Reciprocity scale identity in exponents: U=QH.
for beta in [Fraction(4, 7), Fraction(23, 40), Fraction(7, 12)]:
    q = Fraction(1, 2)
    h = beta - Fraction(1, 2)
    u = beta
    assert q + h == u
    assert q > u / 2
    assert q < u
print("PASS reciprocity critical scale Q*H=U")
