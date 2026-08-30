from __future__ import annotations

from math import gcd, log


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mobius(n: int) -> int:
    if n == 1:
        return 1
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def von_mangoldt(n: int) -> float:
    if n <= 1:
        return 0.0
    f = factor(n)
    if len(f) != 1:
        return 0.0
    p = next(iter(f))
    return log(p)


def divisors(n: int) -> list[int]:
    ds = []
    for d in range(1, int(n**0.5) + 1):
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
    return sorted(ds)


def smooth_radical(n: int, R: int) -> int:
    ans = 1
    for p in factor(n):
        if p <= R:
            ans *= p
    return ans


def nu_R(n: int, R: int) -> int:
    return mobius(n) if smooth_radical(n, R) <= R else 0


def c_R(q: int, R: int) -> int:
    if q == 1:
        return 1
    f = factor(q)
    if f and max(f) > R:
        return 0
    return sum(mobius(s) for s in divisors(q) if s <= R)


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def bezout_for_top(B: int, Q: int) -> tuple[int, int]:
    g, x, y = egcd(B, Q)
    assert g == 1
    # B*s - Q*r = 1
    s = x
    r = -y
    assert B * s - Q * r == 1
    return r, s


def check_four_variable_reassembly() -> int:
    cases = 0
    for R in (2, 3, 5, 7):
        for N in range(8, 82, 2):
            direct = sum(von_mangoldt(x) * nu_R(N - x, R) for x in range(1, N))
            quad = 0.0
            for q in range(1, N):
                cq = c_R(q, R)
                if cq == 0:
                    continue
                for m in range(1, (N - 1) // q + 1):
                    mm = mobius(m)
                    if mm == 0:
                        continue
                    rem = N - q * m
                    if rem <= 0:
                        continue
                    for d in divisors(rem):
                        b = rem // d
                        quad += cq * mm * mobius(d) * log(b)
            assert abs(direct - quad) < 1e-9, (R, N, direct, quad)
            cases += 1
    return cases


def check_top_row_parametrization() -> tuple[int, int]:
    fibers = 0
    points = 0
    for N in range(4, 70):
        for q in range(1, N):
            for b in range(1, N):
                g = gcd(q, b)
                direct = []
                for d in range(1, (N - 1) // b + 1):
                    rem = N - b * d
                    if rem > 0 and rem % q == 0:
                        m = rem // q
                        if m > 0:
                            direct.append((d, m))
                if N % g:
                    assert not direct
                    continue
                B, Q, K = b // g, q // g, N // g
                assert gcd(B, Q) == 1
                r, s = bezout_for_top(B, Q)
                # Every positive solution must be t(B,Q)-K(r,s) in the bottom-row coordinates (m,-d).
                reconstructed = []
                for d, m in direct:
                    num = m + K * r
                    assert num % B == 0
                    t = num // B
                    assert d == K * s - Q * t
                    assert m == B * t - K * r
                    reconstructed.append((d, m))
                assert sorted(reconstructed) == sorted(direct)
                fibers += 1
                points += len(direct)
    return fibers, points


def bottom_pairs(N: int, d: int, m: int, Qcap: int) -> list[tuple[int, int]]:
    out = []
    for q in range(1, Qcap + 1):
        rem = N - q * m
        if rem > 0 and rem % d == 0:
            b = rem // d
            if b > 0:
                out.append((q, b))
    return out


def check_bottom_row_ap_and_singleton() -> tuple[int, int]:
    fibers = 0
    singleton_checks = 0
    for Qcap in (3, 5, 9, 13):
        for N in range(8, 100):
            for d in range(1, N):
                for m in range(1, N):
                    pairs = bottom_pairs(N, d, m, Qcap)
                    if not pairs:
                        continue
                    h = gcd(d, m)
                    assert N % h == 0
                    D, M, K = d // h, m // h, N // h
                    assert gcd(D, M) == 1
                    # Every q lies in the unique class M*q = K (mod D); b moves by -M when q moves by +D.
                    for q, b in pairs:
                        assert (M * q - K) % D == 0
                        assert D * b + M * q == K
                    if len(pairs) >= 2:
                        for (q1, b1), (q2, b2) in zip(pairs, pairs[1:]):
                            assert q2 - q1 == D
                            assert b2 - b1 == -M
                    fibers += 1

            # Specifically audit every q=1 fiber: if D=d/(d,N)>Qcap, (q,b)=(1,b) is unique.
            for d in range(1, N):
                for b in range(1, (N - 1) // d + 1):
                    m = N - d * b
                    if m <= 0:
                        continue
                    D = d // gcd(d, N)
                    if D > Qcap:
                        pairs = bottom_pairs(N, d, m, Qcap)
                        assert pairs == [(1, b)], (N, d, b, m, Qcap, D, pairs)
                        singleton_checks += 1
    return fibers, singleton_checks


def main() -> None:
    reassembly_cases = check_four_variable_reassembly()
    top_fibers, top_points = check_top_row_parametrization()
    bottom_fibers, singleton_checks = check_bottom_row_ap_and_singleton()
    print(f"four-variable reassembly cases: {reassembly_cases}")
    print(f"top-row determinant fibers checked: {top_fibers}; positive points: {top_points}")
    print(f"bottom-row AP fibers checked: {bottom_fibers}")
    print(f"q=1 singleton fibers checked: {singleton_checks}")
    print("G310 finite exact checks: PASS")


if __name__ == "__main__":
    main()
