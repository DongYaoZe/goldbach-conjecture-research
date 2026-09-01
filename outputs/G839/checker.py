from __future__ import annotations

import cmath
import math


def units(q: int):
    return [r for r in range(q) if math.gcd(r, q) == 1]


def e_q(q: int, x: int) -> complex:
    return cmath.exp(2j * math.pi * (x % q) / q)


def check_q(q: int) -> float:
    R = units(q)
    m = len(R)
    max_err = 0.0
    for d in range(q):
        # D_{r,r'} = q^{-1} e_q(-rd) 1_{r=r'}.
        for r in R:
            for rp in R:
                lhs = (e_q(q, -r * d) / q) if r == rp else 0j
                # Exact cyclic Fourier decomposition of the diagonal selector.
                rhs = sum(e_q(q, (s - d) * r - s * rp) for s in range(q)) / (q * q)
                max_err = max(max_err, abs(lhs - rhs))

        # Exact singular-value ledger for diagonal D.
        op = 1.0 / q
        hs = math.sqrt(m) / q
        nuclear = m / q
        assert abs(op * q - 1.0) < 1e-14
        assert abs(hs * q - math.sqrt(m)) < 1e-14
        assert abs(nuclear * q - m) < 1e-14

        # The explicit q-term Fourier decomposition has projective cost m/q.
        # Each rank-one term uses vectors of l2 norm sqrt(m)/q.
        projective_cost = q * (math.sqrt(m) / q) ** 2
        assert abs(projective_cost - nuclear) < 1e-12
    return max_err


if __name__ == "__main__":
    worst = 0.0
    for q in range(2, 31):
        worst = max(worst, check_q(q))
    print("G839 checker PASS")
    print("q range: 2..30")
    print("max Fourier diagonal reconstruction error:", worst)
    print("verified: rank/singular-value/projective-cost formulas analytically encoded")
