"""Finite/exact sanity checks for G342.

This checker is evidence for the elementary identities only.  It is not evidence
for an infinite Goldbach statement or for any analytic estimate.
"""

from __future__ import annotations

import math


def factor(n: int) -> list[tuple[int, int]]:
    if n <= 1:
        return []
    out: list[tuple[int, int]] = []
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            e = 0
            while x % d == 0:
                x //= d
                e += 1
            out.append((d, e))
        d = 3 if d == 2 else d + 2
    if x > 1:
        out.append((x, 1))
    return out


def pminus(n: int) -> float | int:
    return math.inf if n == 1 else factor(n)[0][0]


def mobius(n: int) -> int:
    if n == 1:
        return 1
    ans = 1
    for _, e in factor(n):
        if e > 1:
            return 0
        ans = -ans
    return ans


def mangoldt(n: int) -> float:
    fs = factor(n)
    return math.log(fs[0][0]) if len(fs) == 1 else 0.0


def omega(n: int) -> int:
    return len(factor(n))


def vq(n: int, q: int) -> int:
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def check_rough_coprimality_and_parity() -> int:
    checks = 0
    for R in (3, 5, 7, 11, 13, 17, 19):
        for ell in range(1, R):
            for u in range(1, 500):
                if pminus(u) > R and pminus(u + ell) > R:
                    checks += 1
                    assert math.gcd(u, u + ell) == 1
                    assert math.gcd(u, ell) == 1
                    assert math.gcd(u + ell, ell) == 1
                    assert ell % 2 == 0
    return checks


def check_prime_side_exception() -> dict[str, object]:
    # A live nonreduced term.  It shows that rough-side coprimality does not
    # literally force (N-u,ell)=1 before the prime-power layer is removed.
    R, ell, u, N = 7, 6, 11, 20
    data = {
        "R": R,
        "ell": ell,
        "u": u,
        "N": N,
        "Pminus_u": pminus(u),
        "Pminus_u_plus_ell": pminus(u + ell),
        "N_minus_u": N - u,
        "N_minus_u_minus_ell": N - u - ell,
        "gcd_1": math.gcd(N - u, ell),
        "gcd_2": math.gcd(N - u - ell, ell),
    }
    assert pminus(u) > R and pminus(u + ell) > R
    assert mangoldt(N - u) > 0 and mangoldt(N - u - ell) > 0
    assert data["gcd_1"] > 1 and data["gcd_2"] > 1
    return data


def check_nonreduced_classification() -> int:
    # If Lambda(n)Lambda(n-ell) != 0 and (n,ell)>1, then both are powers of
    # the same prime q|ell.  Writing n=q^a, n-ell=q^b gives
    # b=v_q(ell) and q^(a-b)=1+ell/q^b.  Hence at most one n per q|ell.
    classified = 0
    for R in (3, 5, 7, 11, 13):
        for ell in range(1, R):
            for N in range(4, 250, 2):
                for u in range(1, N):
                    if u + ell >= N:
                        continue
                    if not (pminus(u) > R and pminus(u + ell) > R):
                        continue
                    n = N - u
                    if mangoldt(n) == 0 or mangoldt(n - ell) == 0:
                        continue
                    if math.gcd(n, ell) == 1:
                        continue
                    classified += 1
                    fn, fm = factor(n), factor(n - ell)
                    assert len(fn) == len(fm) == 1
                    q, a = fn[0]
                    r, b = fm[0]
                    assert q == r and ell % q == 0
                    assert b == vq(ell, q)
                    assert q ** (a - b) == 1 + ell // (q**b)

    for ell in range(2, 100):
        vals = {
            n
            for n in range(ell + 1, 10_000)
            if mangoldt(n) and mangoldt(n - ell) and math.gcd(n, ell) > 1
        }
        assert len(vals) <= omega(ell)
    return classified


def check_sieve_residues() -> None:
    # For p<=R the rough pair excludes u=0 and u=-ell mod p.  These are one
    # residue when p|ell and two otherwise.
    for ell in (2, 4, 6, 10, 12, 14):
        for p in (2, 3, 5, 7, 11, 13):
            forbidden = {0, (-ell) % p}
            assert len(forbidden) == (1 if ell % p == 0 else 2)


def check_autocorrelation_identity() -> None:
    # T_ell(N) is exactly the autocorrelation of
    # F_N(x)=mu(x)1_{P^-(x)>R} Lambda(N-x).
    for R in (5, 7):
        for N in (40, 60, 100):
            def F(x: int) -> float:
                if x < 1 or x >= N:
                    return 0.0
                return mobius(x) * (1 if pminus(x) > R else 0) * mangoldt(N - x)

            for ell in range(1, R):
                lhs = 0.0
                rhs = 0.0
                for u in range(1, N):
                    if u + ell < N and pminus(u) > R and pminus(u + ell) > R:
                        lhs += (
                            mobius(u)
                            * mobius(u + ell)
                            * mangoldt(N - u)
                            * mangoldt(N - u - ell)
                        )
                    rhs += F(u) * F(u + ell)
                assert abs(lhs - rhs) < 1e-10
                if ell % 2:
                    assert abs(lhs) < 1e-10


def main() -> None:
    rough_checks = check_rough_coprimality_and_parity()
    counterexample = check_prime_side_exception()
    classified = check_nonreduced_classification()
    check_sieve_residues()
    check_autocorrelation_identity()
    print(f"rough live tuples checked: {rough_checks}")
    print(f"classified nonreduced prime-power terms: {classified}")
    print(f"prime-side gcd counterexample: {counterexample}")
    print("local sieve residue identity: OK")
    print("autocorrelation identity and odd-shift vanishing: OK")


if __name__ == "__main__":
    main()
