from __future__ import annotations

import cmath
from math import gcd, pi

# G743 exact finite diagnostics for the repaired I30 overlap-normalization audit.
# Diagnostic only; the RESULT.md arguments are algebraic/source-based.


def vp(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def units(q: int):
    return [a for a in range(q) if gcd(a, q) == 1]


def chars_prime_power(p: int, e: int):
    """Return all multiplicative characters on units mod p^e as value tables.

    For odd p use a primitive-root parametrization.  For 2^e use the
    standard C2 x C_{2^{e-2}} parametrization for e>=3.
    """
    q = p**e
    U = units(q)
    if p != 2:
        # find primitive root modulo p^e
        phi = (p - 1) * p ** (e - 1)
        fac = []
        n = phi
        f = 2
        while f * f <= n:
            if n % f == 0:
                fac.append(f)
                while n % f == 0:
                    n //= f
            f += 1
        if n > 1:
            fac.append(n)
        g = next(x for x in U if all(pow(x, phi // r, q) != 1 for r in fac))
        log = {}
        y = 1
        for j in range(phi):
            log[y] = j
            y = (y * g) % q
        out = []
        for k in range(phi):
            vals = {u: cmath.exp(2j * pi * k * log[u] / phi) for u in U}
            out.append(vals)
        return out

    if e == 1:
        return [{1: 1 + 0j}]
    if e == 2:
        return [
            {1: 1 + 0j, 3: 1 + 0j},
            {1: 1 + 0j, 3: -1 + 0j},
        ]

    m = 2 ** (e - 2)
    # Every odd u uniquely equals (-1)^a 5^b mod 2^e.
    rep = {}
    y = 1
    for b in range(m):
        rep[y] = (0, b)
        rep[(-y) % q] = (1, b)
        y = (y * 5) % q
    out = []
    for eps in range(2):
        for k in range(m):
            vals = {}
            for u in U:
                a, b = rep[u]
                vals[u] = ((-1) ** (eps * a)) * cmath.exp(2j * pi * k * b / m)
            out.append(vals)
    return out


def conductor_exp(vals: dict[int, complex], p: int, e: int) -> int:
    q = p**e
    U = units(q)
    for t in range(e + 1):
        mod = p**t
        good = True
        classes = {}
        for u in U:
            key = u % mod if mod > 1 else 0
            z = vals[u]
            if key in classes and abs(classes[key] - z) > 1e-8:
                good = False
                break
            classes[key] = z
        if good:
            return t
    raise AssertionError("no conductor")


def normalized_common_r_sum(vals: dict[int, complex], p: int, e: int, d: int) -> complex:
    q = p**e
    return sum(vals[r].conjugate() * cmath.exp(-2j * pi * d * r / q) for r in units(q)) / q


def check_common_r_gauss(p: int, emax: int):
    cases = 0
    maxerr = 0.0
    for e in range(1, emax + 1):
        q = p**e
        for vals in chars_prime_power(p, e):
            t = conductor_exp(vals, p, e)
            for d in range(q):
                z = normalized_common_r_sum(vals, p, e, d)
                a2 = abs(z) ** 2
                vd = vp(d, p)
                if t > 0:
                    expected = p ** (-t) if vd == e - t else 0.0
                else:
                    # normalized Ramanujan sum c_{p^e}(d)/p^e
                    if vd >= e:
                        expected = ((p - 1) / p) ** 2
                    elif vd == e - 1:
                        expected = p ** (-2)
                    else:
                        expected = 0.0
                err = abs(a2 - expected)
                maxerr = max(maxerr, err)
                assert err < 2e-8, (p, e, t, d, a2, expected)
                cases += 1
    return cases, maxerr


odd_cases = 0
maxerr = 0.0
for p in (3, 5, 7):
    c, er = check_common_r_gauss(p, 3)
    odd_cases += c
    maxerr = max(maxerr, er)

two_cases, er2 = check_common_r_gauss(2, 5)
maxerr = max(maxerr, er2)

# Exact p-adic normalization ledger.
# r_±=(e-M_±)_+ and the coherent repaired character+cusp coefficient-square
# mass is p^(r_++r_-+o(1)).  Common-r + physical-d contributes p^-e;
# dyadic q valuation density contributes p^-e.  Net exponent is therefore
# r_+ + r_- - 2e = -min(e,M_+) - min(e,M_-).
ledger_cases = 0
equality_cases = 0
for e in range(1, 25):
    for Mp in range(0, 2 * e + 3):
        for Mm in range(0, 2 * e + 3):
            rp = max(e - Mp, 0)
            rm = max(e - Mm, 0)
            lhs = rp + rm - 2 * e
            rhs = -min(e, Mp) - min(e, Mm)
            assert lhs == rhs
            assert lhs <= 0
            if lhs == 0:
                equality_cases += 1
                assert Mp == 0 and Mm == 0
            ledger_cases += 1

# Bessel-scale invariance under Route344 dilation.
for m in range(1, 10):
    for k in range(1, 10):
        for w in (1, 2, 3, 5, 8, 16, 25):
            for M in (1, 2, 7, 11):
                old = (m * k) ** 0.5 / M
                new = (m * w * k) ** 0.5 / (M * (w ** 0.5))
                assert abs(old - new) < 1e-12

# Elementary q-cell cardinality guardrail on dyadic blocks:
# #{Q<q<=2Q: p^e || q} <= 2Q/p^e.
for Q in (100, 1000, 10000):
    for p in (2, 3, 5, 7):
        for e in range(1, 6):
            cnt = sum(1 for q in range(Q + 1, 2 * Q + 1) if vp(q, p) == e)
            assert cnt <= (2 * Q) // (p**e) + 2

print("G743 CHECKER PASS")
print("odd common-r Gauss cases=", odd_cases)
print("2-adic common-r Gauss cases=", two_cases)
print("max complex-roundoff=", maxerr)
print("normalization ledger cases=", ledger_cases)
print("equality cells are exactly M_+=M_-=0; count=", equality_cases)
