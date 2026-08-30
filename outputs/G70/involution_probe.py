from __future__ import annotations

import math
from itertools import combinations


def mu_squarefree_from_omega(omega: int) -> int:
    return -1 if omega % 2 else 1


def route006_term(high_divisor_d: int, omega_d: int) -> float:
    """Physical coefficient -mu(d) log d on squarefree support."""
    return -mu_squarefree_from_omega(omega_d) * math.log(high_divisor_d)


def paired_coeff(d: int, omega_d: int, r: int, omega_r: int) -> float:
    # Term with modulus r/high divisor d plus its complement-swapped term.
    return route006_term(d, omega_d) + route006_term(r, omega_r)


def check_identity() -> None:
    examples = [
        # d=P2, residual=P1: Chen/Wu critical P1 branch analogue.
        (101 * 103, 2, 10009, 1, "P2 x P1"),
        # d=P2, residual=P2: critical P2 branch analogue.
        (101 * 103, 2, 107 * 109, 2, "P2 x P2"),
    ]
    for d, od, r, or_, label in examples:
        got = paired_coeff(d, od, r, or_)
        if (od, or_) == (2, 1):
            want = math.log(r / d)
        elif (od, or_) == (2, 2):
            want = -math.log(d * r)
        else:
            raise AssertionError("unexpected test")
        assert abs(got - want) < 1e-12, (label, got, want)
        print(f"{label}: d={d}, r={r}, paired={got:.12f}, target={want:.12f}")


def check_dyadic_invariance() -> None:
    # Same dyadic shell: P1 pair coefficient is uniformly O(1), specifically <= log 2 in abs.
    H = 10_000
    samples = [(10007, 10009), (10007, 19997), (19991, 10009)]
    for d, r in samples:
        assert H <= d < 2 * H and H <= r < 2 * H
        c = paired_coeff(d, 2, r, 1)
        assert abs(c) <= math.log(2) + 1e-12
        print(f"same-shell P1: d={d}, r={r}, |paired|={abs(c):.12f} <= log2={math.log(2):.12f}")


def check_root_band(alpha: float, K: float) -> None:
    # If alpha < d,r < K, the P1 derivative coefficient is bounded by log(K/alpha).
    d = alpha * 1.01
    r = K / 1.01
    c = abs(math.log(r / d))
    bound = math.log(K / alpha)
    assert c <= bound + 1e-12
    print(f"root-band P1: |log(r/d)|={c:.12f} <= log(K/alpha)={bound:.12f}")


def check_moving_endpoint(alpha: float) -> None:
    # Original term (modulus k=r, high divisor d) exists iff r < m/alpha iff d>alpha.
    # Swapped term exists iff d < m/alpha iff r>alpha.
    cases = [
        (2.0 * alpha, 3.0 * alpha, True),
        (2.0 * alpha, 0.5 * alpha, False),
        (0.5 * alpha, 3.0 * alpha, False),
    ]
    for d, r, mutual in cases:
        m = d * r
        original = r < m / alpha
        swapped = d < m / alpha
        assert original == (d > alpha)
        assert swapped == (r > alpha)
        assert (original and swapped) == mutual
        print(f"endpoint: d/alpha={d/alpha:.2f}, r/alpha={r/alpha:.2f}, original={original}, swapped={swapped}")


if __name__ == "__main__":
    check_identity()
    check_dyadic_invariance()
    # Model alpha=sqrt(N)/log^L, K=sqrt(N)log^L => K/alpha=log^(2L) N.
    check_root_band(alpha=10_000.0, K=1_000_000.0)
    check_moving_endpoint(alpha=100.0)
    print("All involution assertions passed.")
