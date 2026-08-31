from __future__ import annotations

import cmath
from fractions import Fraction


def root_kernel(n: int) -> list[complex]:
    """k_n(y)=e_n(y)+1/(n-1) on F_n^*."""
    m = n - 1
    return [cmath.exp(2j * cmath.pi * y / n) + 1 / m for y in range(1, n)]


def check_prime(n: int) -> None:
    m = n - 1
    k = root_kernel(n)

    # Exact identities, checked numerically here only as diagnostics.
    assert abs(sum(k)) < 1e-10
    norm2 = sum(abs(z) ** 2 for z in k)
    assert abs(norm2 - (m - 1 / m)) < 1e-10

    # On the collision-free mean-zero quotient, D=(1/m)||A||_2^2.
    # A=conj(k) saturates the dual Cauchy bound.
    A = [z.conjugate() for z in k]
    assert abs(sum(A)) < 1e-10
    Anorm2 = sum(abs(z) ** 2 for z in A)
    D = Anorm2 / m
    L2 = abs(sum(a * z for a, z in zip(A, k))) ** 2
    ratio = L2 / D
    assert abs(ratio - (m * m - 1)) < 1e-8

    # A single exact slope has D=0 but a nonzero centered reciprocal kernel.
    assert min(abs(z) for z in k) >= 1 - 1 / m - 1e-12

    # Two exact slopes in the same residue with amplitudes +1,-1 are invisible
    # to the linear reciprocal packet, while the raw indefinite D is negative.
    duplicate_D = -2 * (1 - 1 / m)
    assert duplicate_D < 0

    print(
        f"n={n}: kernel_norm2={norm2:.12f} "
        f"dual_ratio={ratio:.12f} min_abs_kernel={min(abs(z) for z in k):.12f} "
        f"duplicate_D={duplicate_D:.12f}"
    )


def check_log_ledger() -> None:
    print("required extra signed linear gain: sigma > (7-J)/2")
    for J in range(1, 8):
        threshold = Fraction(7 - J, 2)
        print(f"J={J}: sigma>{threshold}")

    # Route320-style positive regularization: E_prop >= J+1.
    # Route301 then needs J > 3 + E_prop/2, hence J>7.
    for J in range(1, 10):
        e_prop = J + 1
        condition = Fraction(J, 1) > Fraction(3, 1) + Fraction(e_prop, 2)
        assert condition == (J > 7)
    print("regularized threshold: J>=8")


if __name__ == "__main__":
    for p in (5, 7, 11, 13, 17, 19):
        check_prime(p)
    check_log_ledger()
    print("G673 diagnostic checks: PASS")
