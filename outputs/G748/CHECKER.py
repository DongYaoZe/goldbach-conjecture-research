from __future__ import annotations

import cmath
import math

TOL = 2e-9


def vp(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def units(m: int):
    return [a for a in range(1, m) if math.gcd(a, m) == 1]


def primitive_root_prime_power(p: int, e: int) -> int:
    assert p % 2 == 1
    m = p**e
    phi = (p - 1) * p ** (e - 1)
    fac = set()
    z = phi
    d = 2
    while d * d <= z:
        if z % d == 0:
            fac.add(d)
            while z % d == 0:
                z //= d
        d += 1
    if z > 1:
        fac.add(z)
    for g in range(2, m):
        if math.gcd(g, m) != 1:
            continue
        if all(pow(g, phi // ell, m) != 1 for ell in fac):
            return g
    raise AssertionError((p, e))


def odd_primitive_character(p: int, t: int):
    m = p**t
    g = primitive_root_prime_power(p, t)
    phi = (p - 1) * p ** (t - 1)
    log = {}
    x = 1
    for a in range(phi):
        log[x] = a
        x = (x * g) % m
    assert len(log) == phi

    def chi(x: int) -> complex:
        y = x % m
        if math.gcd(y, m) != 1:
            return 0j
        a = log[y]
        return cmath.exp(2j * math.pi * a / phi)

    return chi


def two_primitive_character(t: int):
    assert t >= 2
    m = 2**t
    if t == 2:
        def chi4(x: int) -> complex:
            y = x % 4
            if y % 2 == 0:
                return 0j
            return 1.0 + 0j if y == 1 else -1.0 + 0j
        return chi4

    order = 2 ** (t - 2)
    log5 = {}
    x = 1
    for b in range(order):
        log5[x] = b
        x = (x * 5) % m
    assert len(log5) == order

    def chi(x: int) -> complex:
        y = x % m
        if y % 2 == 0:
            return 0j
        if y in log5:
            b = log5[y]
        else:
            z = (-y) % m
            assert z in log5
            b = log5[z]
        return cmath.exp(2j * math.pi * b / order)

    return chi


def induced_character(p: int, e: int, t: int):
    if t == 0:
        return lambda x: (1.0 + 0j) if math.gcd(x, p) == 1 else 0j
    base = odd_primitive_character(p, t) if p != 2 else two_primitive_character(t)
    mod = p**t
    return lambda x: base(x % mod)


def normalized_r_transform(p: int, e: int, t: int, d: int) -> complex:
    q = p**e
    chi = induced_character(p, e, t)
    z = 0j
    for r in units(q):
        z += chi(r).conjugate() * cmath.exp(-2j * math.pi * d * r / q)
    return z / q


def check_nonprincipal_gauss():
    cases = 0
    maxerr = 0.0
    # Odd prime powers: all conductor depths 1..e.
    for p in (3, 5, 7):
        for e in range(1, 4):
            q = p**e
            for t in range(1, e + 1):
                expected_mag2 = p ** (-t)
                for d in range(q):
                    R = normalized_r_transform(p, e, t, d)
                    mag2 = abs(R) ** 2
                    live = vp(d, p) == e - t
                    target = expected_mag2 if live else 0.0
                    err = abs(mag2 - target)
                    maxerr = max(maxerr, err)
                    assert err < TOL, (p, e, t, d, mag2, target)
                    cases += 1

    # 2-adic primitive conductors exist from 4 onward; test t=2..e.
    for e in range(2, 7):
        q = 2**e
        for t in range(2, e + 1):
            expected_mag2 = 2 ** (-t)
            for d in range(q):
                R = normalized_r_transform(2, e, t, d)
                mag2 = abs(R) ** 2
                live = vp(d, 2) == e - t
                target = expected_mag2 if live else 0.0
                err = abs(mag2 - target)
                maxerr = max(maxerr, err)
                assert err < TOL, (2, e, t, d, mag2, target)
                cases += 1
    return cases, maxerr


def ramanujan_prime_power(p: int, e: int, d: int) -> int:
    q = p**e
    total = 0j
    for r in units(q):
        total += cmath.exp(-2j * math.pi * d * r / q)
    assert abs(total.imag) < 1e-8
    return int(round(total.real))


def check_principal_layers():
    cases = 0
    maxerr = 0.0
    for p in (2, 3, 5, 7):
        for e in range(1, 6 if p == 2 else 4):
            q = p**e
            for d in range(q):
                c = ramanujan_prime_power(p, e, d)
                R2 = (c / q) ** 2
                a = vp(d, p)
                if a < e - 1:
                    expected = 0.0
                elif a == e - 1:
                    expected = p ** (-2)
                else:
                    expected = (1 - 1 / p) ** 2
                err = abs(R2 - expected)
                maxerr = max(maxerr, err)
                assert err < TOL, (p, e, d, c, R2, expected)
                cases += 1
    return cases, maxerr


def check_d_density_energy():
    # Exact finite periodic average over one p^e residue period.
    cases = 0
    max_ratio = 0.0
    for p in (2, 3, 5, 7):
        for e in range(1, 6 if p == 2 else 4):
            q = p**e
            # Exact Parseval mean on a full d-period is phi(q)/q^2=(1-1/p)/q.
            exact_mean = (1 - 1 / p) / q
            s = 0.0
            for d in range(q):
                R = normalized_r_transform(p, e, 0, d)
                s += abs(R) ** 2
            mean = s / q
            ratio = mean * q
            max_ratio = max(max_ratio, ratio)
            assert abs(mean - exact_mean) < TOL, (p, e, "principal", mean, exact_mean)
            cases += 1
            # The same exact Parseval mean holds for every induced primitive character.
            t0 = 2 if p == 2 else 1
            for t in range(t0, e + 1):
                s = 0.0
                for d in range(q):
                    R = normalized_r_transform(p, e, t, d)
                    s += abs(R) ** 2
                mean = s / q
                err = abs(mean - exact_mean)
                assert err < TOL, (p, e, t, mean, exact_mean)
                cases += 1
    return cases, max_ratio


def check_normalization_ledger():
    cases = 0
    equality = 0
    for e in range(1, 13):
        for Mp in range(0, 15):
            for Mm in range(0, 15):
                rp = max(e - Mp, 0)
                rm = max(e - Mm, 0)
                lhs = rp + rm - 2 * e
                rhs = -min(e, Mp) - min(e, Mm)
                assert lhs == rhs, (e, Mp, Mm, lhs, rhs)
                assert lhs <= 0
                if lhs == 0:
                    assert Mp == 0 and Mm == 0
                    equality += 1
                cases += 1
    return cases, equality


def check_q_cell_density():
    # For exact valuation e, count <= Q/p^e + 1; enough for p^{-e+o(1)} dyadic density.
    cases = 0
    worst_excess = 0
    for p in (2, 3, 5, 7, 11):
        for e in range(1, 6):
            pe = p**e
            for Q in (100, 257, 1000, 4096):
                lo, hi = Q + 1, 2 * Q
                count = sum(1 for q in range(lo, hi + 1) if vp(q, p) == e)
                bound = Q // pe + 2
                assert count <= bound, (p, e, Q, count, bound)
                worst_excess = max(worst_excess, count - Q / pe)
                cases += 1
    return cases, worst_excess


def check_bessel_invariance():
    cases = 0
    maxerr = 0.0
    for m in (1, 7, 31):
        for k in (1, 13, 97):
            for S in (1, 6, 25):
                for c0 in (1, 5, 17):
                    for w in (1, 2, 9, 25):
                        x0 = math.sqrt(m * k) / (S * c0)
                        x1 = math.sqrt(m * w * k) / (S * math.sqrt(w) * c0)
                        err = abs(x0 - x1)
                        maxerr = max(maxerr, err)
                        assert err < 1e-12
                        cases += 1
    return cases, maxerr


if __name__ == "__main__":
    ng, eg = check_nonprincipal_gauss()
    pr, er = check_principal_layers()
    dd, rd = check_d_density_energy()
    nl, eq = check_normalization_ledger()
    qc, qe = check_q_cell_density()
    bi, be = check_bessel_invariance()
    print("G748 CHECKER PASS")
    print("nonprincipal common-r Gauss cases=", ng, "max error=", eg)
    print("principal Ramanujan cases=", pr, "max error=", er)
    print("d-density Parseval cases=", dd, "max q*mean=", rd)
    print("normalization ledger cases=", nl, "equality cells=", eq)
    print("q-cell counting cases=", qc, "worst additive excess=", qe)
    print("Bessel invariance cases=", bi, "max error=", be)
