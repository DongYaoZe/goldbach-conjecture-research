from __future__ import annotations

import cmath
import math
import random

TAU = 2.0 * math.pi


def e(x: float) -> complex:
    return cmath.exp(1j * TAU * x)


def egcd(a: int, b: int):
    if b == 0:
        return (1, 0, a)
    x1, y1, g = egcd(b, a % b)
    return (y1, x1 - (a // b) * y1, g)


def coeff_eval(coeffs: dict[int, complex], x: float) -> complex:
    return sum(c * e(m * x) for m, c in coeffs.items())


def skew_transfer_discrete(A, B, wp: int, wm: int, y: float, nx: int = 512):
    g = math.gcd(wp, wm)
    a, b = wp // g, wm // g
    u, v, gg = egcd(a, b)
    assert gg == 1 and a * u + b * v == 1
    s = 0j
    for j in range(nx):
        x = j / nx
        s += coeff_eval(A, wm * x + u * y) * coeff_eval(B, wp * x - v * y).conjugate()
    return s / nx


def transfer_formula(A, B, wp: int, wm: int, y: float):
    g = math.gcd(wp, wm)
    a, b = wp // g, wm // g
    ts = set()
    for m in A:
        if m % a == 0:
            ts.add(m // a)
    out = 0j
    for t in ts:
        if b * t in B:
            out += A[a * t] * B[b * t].conjugate() * e(t * y)
    return out


def projected_formula(A, B, wp: int, wm: int, y: float):
    out = 0j
    for k in range(-50, 51):
        m = wp * k
        n = wm * k
        if m in A and n in B:
            out += A[m] * B[n].conjugate() * e(math.gcd(wp, wm) * k * y)
    return out


def local_project(H, pnu: int, y: float):
    return sum(H(y + h / pnu) for h in range(pnu)) / pnu


def global_project(H, g: int, y: float):
    return sum(H(y + h / g) for h in range(g)) / g


def prime_power_factors(n: int):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            q = 1
            while n % p == 0:
                n //= p
                q *= p
            out.append(q)
        p += 1
    if n > 1:
        out.append(n)
    return out


def compose_local_projectors(H, factors, y):
    # Recursive application; each factor average is a commuting translation projector.
    vals = [(0.0, 1.0)]
    for q in factors:
        new = []
        for shift, weight in vals:
            for h in range(q):
                new.append((shift + h / q, weight / q))
        vals = new
    return sum(weight * H(y + shift) for shift, weight in vals)


def main():
    rng = random.Random(792)
    max_err = 0.0
    cases = 0

    # Exact Fourier selector tests on trigonometric polynomials.
    for wp in range(1, 9):
        for wm in range(1, 9):
            for _ in range(2):
                A = {m: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for m in range(-18, 19)}
                B = {m: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for m in range(-18, 19)}
                y = rng.random()
                lhs = skew_transfer_discrete(A, B, wp, wm, y)
                rhs = transfer_formula(A, B, wp, wm, y)
                err = abs(lhs - rhs)
                max_err = max(max_err, err)
                assert err < 2e-10, (wp, wm, err)

                g = math.gcd(wp, wm)
                # Apply Pi_g by averaging the exact transfer formula.
                proj = sum(transfer_formula(A, B, wp, wm, y + h / g) for h in range(g)) / g
                target = projected_formula(A, B, wp, wm, y)
                err = abs(proj - target)
                max_err = max(max_err, err)
                assert err < 2e-12, ("proj", wp, wm, err)
                cases += 1

    # Bezout-choice independence after the x-period: alternate solutions produce same t-frequency.
    for wp, wm in [(6, 10), (12, 18), (7, 9), (8, 15), (16, 24)]:
        g = math.gcd(wp, wm)
        a, b = wp // g, wm // g
        u, v, gg = egcd(a, b)
        assert gg == 1
        for t in range(-30, 31):
            for s in range(-5, 6):
                u2, v2 = u + b * s, v - a * s
                assert a * u2 + b * v2 == 1
                m, n = a * t, b * t
                assert m * u2 + n * v2 == t

    # CRT/local projector factorization on random finite Fourier series.
    for g in range(1, 41):
        factors = prime_power_factors(g)
        coeffs = {m: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for m in range(-25, 26)}
        H = lambda y, c=coeffs: coeff_eval(c, y)
        y = rng.random()
        lhs = global_project(H, g, y)
        rhs = compose_local_projectors(H, factors, y)
        err = abs(lhs - rhs)
        max_err = max(max_err, err)
        assert err < 2e-10, ("crt", g, factors, err)

    # Sharpness: projector is norm-one and gives no automatic saving.
    wp, wm, k0 = 12, 18, 3
    A = {wp * k0: 2 + 3j}
    B = {wm * k0: -1 + 4j}
    g = math.gcd(wp, wm)
    y = 0.371
    proj = sum(transfer_formula(A, B, wp, wm, y + h / g) for h in range(g)) / g
    target = A[wp * k0] * B[wm * k0].conjugate() * e(g * k0 * y)
    assert abs(proj - target) < 1e-12
    assert abs(abs(proj) - abs(A[wp * k0] * B[wm * k0].conjugate())) < 1e-12

    # Positive nonseparable channel square: F^*F phase bookkeeping.
    q, d = 11, 7
    rs = [r for r in range(q) if math.gcd(r, q) == 1]
    z = {r: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for r in rs}
    F = sum(e(-r * d / q) * z[r] for r in rs) / q
    square_direct = abs(F) ** 2
    square_open = sum(e((r - rp) * d / q) * z[r].conjugate() * z[rp] for r in rs for rp in rs) / (q * q)
    assert abs(square_direct - square_open) < 2e-12

    print("G792 CHECKER PASS")
    print("skew/projector random cases=", cases)
    print("max numerical error=", max_err)
    print("CRT projector factorizations checked=", 40)
    print("single-common-k sharpness checked")
    print("nonseparable r-channel F*F phase bookkeeping checked")


if __name__ == "__main__":
    main()
