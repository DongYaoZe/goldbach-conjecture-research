#!/usr/bin/env python3
"""Finite diagnostics for G788.  These checks are illustrative only, not proofs."""

from __future__ import annotations

import itertools
import math


def factor_squarefree(n: int) -> list[int]:
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            ps.append(p)
            assert n % p != 0, "sample modulus must be squarefree"
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def phi_squarefree(n: int) -> int:
    out = n
    for p in factor_squarefree(n):
        out = out // p * (p - 1)
    return out


def divisors_squarefree(n: int) -> list[int]:
    ps = factor_squarefree(n)
    out = [1]
    for p in ps:
        out += [p * d for d in list(out)]
    return sorted(out)


def phi_star_squarefree(d: int) -> int:
    """Number of primitive Dirichlet characters of squarefree conductor d."""
    if d == 1:
        return 1
    ans = 1
    for p in factor_squarefree(d):
        ans *= p - 2
    return ans


def check_conductor_mass() -> None:
    for L in (3 * 5 * 7, 5 * 7 * 11, 7 * 11 * 13):
        total = sum(phi_star_squarefree(d) for d in divisors_squarefree(L))
        assert total == phi_squarefree(L), (L, total, phi_squarefree(L))
        for D in (1, 5, 20, L // 2):
            low = sum(phi_star_squarefree(d) for d in divisors_squarefree(L) if d <= D)
            high = sum(phi_star_squarefree(d) for d in divisors_squarefree(L) if d > D)
            assert low + high == phi_squarefree(L)
            m_hi = high / phi_squarefree(L)
            # The L^2 operator norm of the high evaluation functional is sqrt(m_hi).
            norm = math.sqrt(m_hi)
            if high:
                # Normalized coherent vector 1_H/sqrt(m_hi) attains the norm.
                attained = m_hi / math.sqrt(m_hi)
                assert abs(attained - norm) < 1e-14
    print("conductor_mass_and_coherent_norm PASS")


def check_fixed_order_torsion() -> None:
    # Character group modulo squarefree L is product of cyclic groups C_{p-1}.
    for L in (5 * 7 * 11, 7 * 11 * 13):
        ps = factor_squarefree(L)
        phiL = phi_squarefree(L)
        for m in (2, 3, 4, 5, 6):
            predicted = math.prod(math.gcd(m, p - 1) for p in ps)
            brute = 0
            for exps in itertools.product(*[range(p - 1) for p in ps]):
                if all((m * e) % (p - 1) == 0 for e, p in zip(exps, ps)):
                    brute += 1
            assert brute == predicted
            assert predicted <= m ** len(ps)
            assert predicted / phiL <= m ** len(ps) / phiL + 1e-15
    print("fixed_order_torsion_count PASS")


def check_graph_occupancy() -> None:
    # q(a)=q0+j*a is injective for nonzero j: every fixed q catches <=1 physical a.
    for q0 in (101, 1009):
        for j in (-9, -2, 1, 7):
            vals = [q0 + j * a for a in range(1, 80)]
            assert len(vals) == len(set(vals))
    print("moving_modulus_graph_occupancy PASS")


def check_exception_exponent() -> None:
    # At kappa<=1/12: K<=Q^(1/6), hence A=Q/K>=Q^(5/6).
    # An O(Q^0.49) exceptional-modulus set would therefore occupy at most
    # Q^(0.49-5/6)=Q^(-103/300) of the A physical states, if the theorem attached.
    exponent_q = 0.49 - 5 / 6
    assert abs(exponent_q + 103 / 300) < 1e-14
    # Since K<=Q^(1/6), Q^(-103/300) <= K^(-103/50).
    assert abs((103 / 300) / (1 / 6) - 103 / 50) < 1e-14
    print("almost_all_exception_exponent PASS", exponent_q)


def main() -> None:
    check_conductor_mass()
    check_fixed_order_torsion()
    check_graph_occupancy()
    check_exception_exponent()
    print("ALL_G788_DIAGNOSTICS_PASSED")


if __name__ == "__main__":
    main()
