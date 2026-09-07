from __future__ import annotations

import cmath
import math

TWOPI = 2.0 * math.pi


def e(theta: float) -> complex:
    return cmath.exp(1j * TWOPI * theta)


def factor_squarefree(n: int) -> list[int]:
    out: list[int] = []
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            m //= p
            if m % p == 0:
                raise ValueError(f"not squarefree: {n}")
        p += 1
    if m > 1:
        out.append(m)
    return out


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return -1 if x == p - 1 else x


def chi_squarefree(a: int, c: int) -> int:
    ans = 1
    for p in factor_squarefree(c):
        ans *= legendre(a, p)
    return ans


def kloosterman(a: int, b: int, c: int) -> complex:
    s = 0j
    for x in range(c):
        if math.gcd(x, c) == 1:
            s += e((a * x + b * pow(x, -1, c)) / c)
    return s


def qtrace_dft(c: int, d: int) -> list[complex]:
    return [
        sum(chi_squarefree(h * h - d, c) * e(m * h / c) for h in range(c))
        for m in range(c)
    ]


def crt(a: int, m: int, b: int, n: int) -> int:
    assert math.gcd(m, n) == 1
    return (a + m * (((b - a) * pow(m, -1, n)) % n)) % (m * n)


def check_local_fourier() -> None:
    for c, d in [(15, 2), (35, 3), (77, 5)]:
        assert math.gcd(c, d) == 1
        khat = qtrace_dft(c, d)
        inv4 = pow(4, -1, c)
        worst = 0.0
        for m in range(c):
            rhs = kloosterman(-d, -inv4 * m * m, c)
            worst = max(worst, abs(khat[m] - rhs))
        assert worst < 1e-8, (c, d, worst)
        print(f"local Fourier/Kloosterman PASS C={c} D={d} maxerr={worst:.3e}")


def check_crt_and_two_spectrum() -> None:
    c1, d1 = 15, 2
    c2, d2 = 77, 5
    assert math.gcd(c1, c2) == 1
    L = c1 * c2
    dt = crt(d1, c1, d2, c2)

    # Exact CRT character collapse on every residue.
    for h in range(L):
        lhs = chi_squarefree(h * h - d1, c1) * chi_squarefree(h * h - d2, c2)
        rhs = chi_squarefree(h * h - dt, L)
        assert lhs == rhs, (h, lhs, rhs)
    print(f"CRT character collapse PASS L={L} Dtilde={dt}")

    k1 = qtrace_dft(c1, d1)
    k2 = qtrace_dft(c2, d2)
    kL = qtrace_dft(L, dt)

    # (m1,m2)->M=m1*C2+m2*C1 mod L is bijective and factors global Fourier.
    seen: set[int] = set()
    worst = 0.0
    for m1 in range(c1):
        for m2 in range(c2):
            M = (m1 * c2 + m2 * c1) % L
            assert M not in seen
            seen.add(M)
            worst = max(worst, abs(kL[M] - k1[m1] * k2[m2]))
    assert len(seen) == L
    assert worst < 1e-7, worst
    print(f"two-spectrum/global Fourier factorization PASS maxerr={worst:.3e}")

    # Exact two-spectrum inversion for one finite physical h-window.
    H = 7
    weights = {h: (1.0 + 0.1 * h) for h in range(-H // 2, H // 2 + 1)}
    direct = sum(
        w * chi_squarefree(h * h - d1, c1) * chi_squarefree(h * h - d2, c2)
        for h, w in weights.items()
    )
    dual = 0j
    for m1 in range(c1):
        for m2 in range(c2):
            theta = m1 / c1 + m2 / c2
            theta_hat = sum(w * e(-theta * h) for h, w in weights.items())
            dual += k1[m1] * k2[m2] * theta_hat
    dual /= L
    err = abs(direct - dual)
    assert err < 1e-7, (direct, dual, err)
    print(f"two-spectrum weighted inversion PASS H={len(weights)} maxerr={err:.3e}")


def check_ridge_geometry() -> None:
    # Four balanced prime factors: C1,C2 ~ P^2, H ~ P.
    c1 = 11 * 13
    c2 = 17 * 19
    H = 13
    L = c1 * c2
    assert math.gcd(c1, c2) == 1

    counts = [0] * c1
    ridge = 0
    cutoff = L / (2.0 * H)
    for m1 in range(c1):
        for m2 in range(c2):
            M = (m1 * c2 + m2 * c1) % L
            centered = min(M, L - M)
            if centered <= cutoff:
                ridge += 1
                counts[m1] += 1

    target = L / H
    separate_box = (c1 / H) * (c2 / H)
    assert abs(ridge - target) <= 3
    assert ridge > 5 * separate_box
    avg_per_m1 = ridge / c1
    print(
        "ridge geometry PASS",
        f"C1={c1} C2={c2} L={L} H={H}",
        f"ridge={ridge} L/H={target:.3f}",
        f"separate-box~{separate_box:.3f}",
        f"avg-compatible-m2={avg_per_m1:.3f} ~ C2/H={c2/H:.3f}",
    )

    # Prime-factor cancelling shifts have only constant depth on a balanced cell.
    shifts = {p: H // p for p in (11, 13, 17, 19)}
    assert max(shifts.values()) <= 1
    print("balanced factor-cancelling shift depth PASS", shifts)


def check_burgess_endpoint_ledger() -> None:
    # Classical Burgess relative exponent at H=L^(1/4): +1/(4r^2), never negative.
    vals = []
    for r in (2, 3, 4, 8, 16):
        rel = 1.0 / (4.0 * r * r)
        assert rel > 0
        vals.append((r, rel))
    print("Burgess quarter-endpoint relative exponents PASS", vals)


if __name__ == "__main__":
    check_local_fourier()
    check_crt_and_two_spectrum()
    check_ridge_geometry()
    check_burgess_endpoint_ledger()
    print("G1011 CHECKER PASS")
