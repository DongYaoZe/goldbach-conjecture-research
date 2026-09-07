from __future__ import annotations

import random


def close(a: complex, b: complex, tol: float = 1e-10) -> bool:
    return abs(a - b) <= tol * (1 + abs(a) + abs(b))


def rc(scale: float = 2.0) -> complex:
    return complex(random.uniform(-scale, scale), random.uniform(-scale, scale))


def main() -> None:
    random.seed(922)
    max_err = 0.0
    for _ in range(20000):
        W, I, V, S, A = rc(), rc(), rc(), rc(), rc()
        kappa = A - 1
        A0 = W * kappa * V
        A1 = W * (S - A) * V
        B = W * (I - S * V)
        U = W * (I - V)
        C = A0 + B
        C_direct = W * (I - (1 + S - A) * V)
        err = max(abs(A0 + A1 + B - U), abs(C - C_direct), abs(A1 + C - U))
        max_err = max(max_err, err)
        assert close(A0 + A1 + B, U)
        assert close(C, C_direct)
        assert close(A1 + C, U)
        t = rc()
        M = S - t * kappa
        stage_a_t = W * (M - 1) * V
        stage_b_t = W * (I - M * V)
        assert close(stage_a_t, A1 + (1 - t) * A0)
        assert close(stage_b_t, B + t * A0)
        assert close(stage_a_t + stage_b_t, U)
    print(f"PASS gauge/transposition identities: 20000 random complex cases; max_abs_err={max_err:.3e}")

    W = 3 + 2j
    V = 5 - 1j
    A = 7 / 5
    S = A
    I = S * V
    A0 = W * (A - 1) * V
    A1 = W * (S - A) * V
    B = W * (I - S * V)
    U = W * (I - V)
    assert A1 == 0
    assert B == 0
    assert close(U, A0)
    assert abs(A0) > 0
    print("PASS perfect-local-density countermodel: A1=0, B=0, U=A0!=0")

    A = 13 / 11
    centered = [-0.3, 0.1, 0.4, -0.2]
    assert abs(sum(centered)) < 1e-15
    avg = sum(A + z - 1 for z in centered) / len(centered)
    assert abs(avg - (A - 1)) < 1e-15
    print("PASS constant-projection test: mean(S-A)=0 but mean(S-1)=A-1")

    for _ in range(5000):
        V, S, A = rc(), rc(), rc()
        M_star = 1 + S - A
        assert close((S - M_star) * V, (A - 1) * V)
    print("PASS absorbed-gauge main mismatch: (S-M*)V=(A-1)V in 5000 cases")
    print("ALL G922 EXACT/STRUCTURAL DIAGNOSTICS PASS")


if __name__ == "__main__":
    main()
