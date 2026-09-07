from __future__ import annotations

import cmath
import math
import random


def primes(lo: int, hi: int) -> list[int]:
    sieve = [True] * (hi + 1)
    sieve[:2] = [False, False]
    for p in range(2, int(hi**0.5) + 1):
        if sieve[p]:
            for m in range(p * p, hi + 1, p):
                sieve[m] = False
    return [p for p in range(max(2, lo), hi + 1) if sieve[p]]


def l1(v: list[complex]) -> float:
    return sum(abs(z) for z in v) / len(v)


def bv(vals: list[complex]) -> float:
    if not vals:
        return 0.0
    return abs(vals[-1]) + sum(abs(b - a) for a, b in zip(vals, vals[1:]))


def check_smooth_prime_bv() -> tuple[float, float]:
    P = 2000
    ps = primes(P + 1, 2 * P)

    # theta(x) = polynomial/trig smooth test on x in [1,2].
    def theta(x: float) -> complex:
        return (1 + 0.3 * x - 0.2 * x * x) * cmath.exp(0.7j * x)

    def dtheta(x: float) -> complex:
        amp = 1 + 0.3 * x - 0.2 * x * x
        damp = 0.3 - 0.4 * x
        return cmath.exp(0.7j * x) * (damp + 0.7j * amp)

    vals = [theta(p / P) for p in ps]
    discrete = bv(vals)

    # Numerical upper proxy for sup|theta| + integral |theta'|.
    M = 200000
    dx = 1.0 / M
    xs = [1.0 + i * dx for i in range(M + 1)]
    continuous = max(abs(theta(x)) for x in xs)
    continuous += sum(abs(dtheta(1.0 + (i + 0.5) * dx)) * dx for i in range(M))

    if discrete > continuous + 1e-5:
        raise AssertionError((discrete, continuous))
    return discrete, continuous


def check_projective_triangle(seed: int = 921) -> tuple[float, float]:
    rng = random.Random(seed)
    J = 17
    M = 257
    R = 11

    # H_r(alpha) independent of prime index; tau_r(j) is the moving prime coordinate.
    H: list[list[complex]] = []
    tau: list[list[complex]] = []
    coeff: list[complex] = []
    for r in range(R):
        coeff.append(complex(rng.uniform(-1, 1), rng.uniform(-1, 1)))
        H.append([
            complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
            for _ in range(M)
        ])
        base = complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
        drift = complex(rng.uniform(-0.05, 0.05), rng.uniform(-0.05, 0.05))
        tau.append([base + drift * j + 0.02 * cmath.exp(0.3j * j * (r + 1)) for j in range(J)])

    K: list[list[complex]] = []
    for j in range(J):
        row = []
        for m in range(M):
            z = sum(coeff[r] * tau[r][j] * H[r][m] for r in range(R))
            row.append(z)
        K.append(row)

    direct = l1(K[-1]) + sum(
        l1([b - a for a, b in zip(K[j], K[j + 1])])
        for j in range(J - 1)
    )
    projective = sum(
        abs(coeff[r]) * bv(tau[r]) * l1(H[r])
        for r in range(R)
    )
    if direct > projective + 1e-9:
        raise AssertionError((direct, projective))
    return direct, projective


def check_log_ledger() -> tuple[int, int, int]:
    # G863: P L^{-B-2} * (P L^C). Choose B=A+C+4.
    for A in range(1, 31):
        for C in range(0, 41):
            B = A + C + 4
            exponent = -B - 2 + C
            if exponent > -A:
                raise AssertionError((A, C, B, exponent))
    return 30, 41, 6  # excess log powers beyond requested A


if __name__ == "__main__":
    dbv, cbv = check_smooth_prime_bv()
    direct, projective = check_projective_triangle()
    na, nc, margin = check_log_ledger()
    print("G921 diagnostics PASS")
    print(f"smooth prime-BV: discrete={dbv:.12f}, C1-variation proxy={cbv:.12f}")
    print(f"direct kernel variation={direct:.12f}, projective-BV upper={projective:.12f}")
    print(f"log ledger checked A=1..{na}, C=0..{nc-1}; spare log exponent={margin}")
    print("Finite checks are diagnostic only; Goldbach is not proved.")
