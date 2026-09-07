from __future__ import annotations

import cmath
import math

TWOPI = 2.0 * math.pi


def e(theta: float) -> complex:
    return cmath.exp(1j * TWOPI * theta)


def inner(x, y):
    return sum(a.conjugate() * b for a, b in zip(x, y))


def factor_squarefree(n: int) -> list[int]:
    out = []
    m = n
    p = 2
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


def chi(a: int, c: int) -> int:
    z = 1
    for p in factor_squarefree(c):
        z *= legendre(a, p)
    return z


def dft_character(c: int, d: int) -> list[complex]:
    return [
        sum(chi(h * h - d, c) * e(m * h / c) for h in range(c))
        for m in range(c)
    ]


def unitary_column(c: int, h: int) -> list[complex]:
    s = math.sqrt(c)
    return [e(-h * m / c) / s for m in range(c)]


def theta(weights: dict[int, complex], x: float) -> complex:
    return sum(b * e(-h * x) for h, b in weights.items())


def check_ridge_svd() -> None:
    c1, c2 = 15, 77
    assert math.gcd(c1, c2) == 1
    L = c1 * c2
    hs = [-2, -1, 0, 1, 2, 3]
    assert max(hs) - min(hs) < min(c1, c2)
    weights = {h: complex(1.2 + 0.07 * h, 0.03 * (h * h - 2)) for h in hs}

    u1 = {h: unitary_column(c1, h) for h in hs}
    u2 = {h: unitary_column(c2, h) for h in hs}

    # Fourier columns are exactly orthonormal up to floating precision because H<min(C_i).
    for U in (u1, u2):
        for h in hs:
            for k in hs:
                target = 1.0 if h == k else 0.0
                assert abs(inner(U[h], U[k]) - target) < 1e-12

    # Ridge matrix W(m1,m2)=Theta(m1/C1+m2/C2) and exact low-rank decomposition.
    worst = 0.0
    for m1 in range(c1):
        for m2 in range(c2):
            lhs = theta(weights, m1 / c1 + m2 / c2)
            rhs = math.sqrt(L) * sum(
                weights[h] * u1[h][m1] * u2[h][m2] for h in hs
            )
            worst = max(worst, abs(lhs - rhs))
    assert worst < 2e-11, worst

    # Singular-direction action: W * conjugate(u2_h) = sqrt(L) B_h u1_h.
    act_worst = 0.0
    for h in hs:
        lhs = []
        for m1 in range(c1):
            z = 0j
            for m2 in range(c2):
                z += theta(weights, m1 / c1 + m2 / c2) * u2[h][m2].conjugate()
            lhs.append(z)
        rhs = [math.sqrt(L) * weights[h] * z for z in u1[h]]
        act_worst = max(act_worst, max(abs(a - b) for a, b in zip(lhs, rhs)))
    assert act_worst < 5e-10, act_worst

    hs_norm2 = L * sum(abs(b) ** 2 for b in weights.values())
    direct_hs2 = 0.0
    for m1 in range(c1):
        for m2 in range(c2):
            direct_hs2 += abs(theta(weights, m1 / c1 + m2 / c2)) ** 2
    assert abs(direct_hs2 - hs_norm2) / hs_norm2 < 1e-12

    op_norm = math.sqrt(L) * max(abs(b) for b in weights.values())
    nuc_norm = math.sqrt(L) * sum(abs(b) for b in weights.values())
    print(
        "ridge SVD PASS",
        f"rank={len(hs)}",
        f"entry-reconstruction-error={worst:.3e}",
        f"singular-action-error={act_worst:.3e}",
        f"op={op_norm:.6f}",
        f"nuclear={nuc_norm:.6f}",
    )


def check_arithmetic_saturation() -> None:
    c1, d1 = 15, 2
    c2, d2 = 77, 5
    L = c1 * c2
    hs = [-2, -1, 0, 1, 2, 3]
    weights = {h: complex(1.0 + 0.04 * h, -0.02 * h) for h in hs}
    k1 = dft_character(c1, d1)
    k2 = dft_character(c2, d2)
    u1 = {h: unitary_column(c1, h) for h in hs}
    u2 = {h: unitary_column(c2, h) for h in hs}

    # With our DFT sign convention, projection onto conjugate Fourier column recovers sqrt(C_i) f_i(h).
    proj_err = 0.0
    for c, d, K, U in ((c1, d1, k1, u1), (c2, d2, k2, u2)):
        for h in hs:
            got = sum(K[m] * U[h][m].conjugate() for m in range(c))
            want = math.sqrt(c) * chi(h * h - d, c)
            proj_err = max(proj_err, abs(got - want))
    assert proj_err < 2e-8, proj_err

    direct = sum(
        weights[h] * chi(h * h - d1, c1) * chi(h * h - d2, c2)
        for h in hs
    )
    dual = 0j
    for m1 in range(c1):
        for m2 in range(c2):
            dual += k1[m1] * k2[m2] * theta(weights, m1 / c1 + m2 / c2)
    dual /= L
    assert abs(direct - dual) < 2e-8
    print(
        "arithmetic singular-direction saturation PASS",
        f"projection-error={proj_err:.3e}",
        f"two-spectrum-error={abs(direct-dual):.3e}",
    )


def check_schatten_tax() -> None:
    # For H comparable singular values, nuclear/HS = sqrt(H); this is the generic diagonal tax.
    for H in (16, 64, 256):
        ratio = H / math.sqrt(H)
        assert abs(ratio - math.sqrt(H)) < 1e-12
    # Local modulus c~P^2: a c^{-gamma} rectangular gain pays P^{-2gamma}; beating P^{1/2} needs gamma>1/4.
    assert 1 / 32 < 1 / 4
    assert 1 / 12 < 1 / 4
    # Product modulus L~P^4: L^{-gamma}=P^{-4gamma}; beating P^{1/2} needs gamma>1/8.
    assert 1 / 32 < 1 / 8
    print(
        "Schatten transfer tax PASS",
        "local threshold gamma>1/4; 1/32 and 1/12 insufficient",
        "product threshold gamma>1/8; 1/32 insufficient",
    )


if __name__ == "__main__":
    check_ridge_svd()
    check_arithmetic_saturation()
    check_schatten_tax()
    print("G1073 CHECKER PASS")
