from __future__ import annotations
from collections import Counter
from fractions import Fraction
from math import gcd


def factor(n: int):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def mu(n: int) -> int:
    fs = factor(n)
    if any(e > 1 for _, e in fs):
        return 0
    return -1 if len(fs) % 2 else 1


def squarefree(n: int) -> bool:
    return all(e == 1 for _, e in factor(n))


def lambda_base(n: int):
    if n <= 1:
        return None
    fs = factor(n)
    if len(fs) == 1:
        return fs[0][0]
    return None


def divisors(n: int):
    ds = [1]
    for p, e in factor(n):
        old = list(ds)
        mult = 1
        for _ in range(e):
            mult *= p
            ds += [d * mult for d in old]
    return sorted(ds)


def add_logd_lambda(C: Counter, coeff: int, d: int, p_lambda: int):
    # coeff * log(d) * log(p_lambda), represented exactly in the basis
    # {log(r) log(p_lambda): r prime}.
    for r, e in factor(d):
        assert e == 1
        C[(r, p_lambda)] += coeff
        if C[(r, p_lambda)] == 0:
            del C[(r, p_lambda)]


def P_direct(N: int, alpha: Fraction, primitive=False) -> Counter:
    C = Counter()
    for m in range(1, N):
        p_lambda = lambda_base(N - m)
        if p_lambda is None or not squarefree(m):
            continue
        for d in divisors(m):
            if Fraction(d) <= alpha:
                continue
            k = m // d
            if primitive and gcd(k, N) != 1:
                continue
            # physical coefficient is mu(d) log(1/d) = -mu(d) log d
            add_logd_lambda(C, -mu(d), d, p_lambda)
    return C


def P_block(N: int, alpha: Fraction, H: int, primitive=False) -> Counter:
    C = Counter()
    for d in range(1, N):
        if Fraction(d) <= alpha or mu(d) == 0:
            continue
        k = H
        while k < 2 * H and d * k < N:
            if squarefree(d * k) and (not primitive or gcd(k, N) == 1):
                p_lambda = lambda_base(N - d * k)
                if p_lambda is not None:
                    add_logd_lambda(C, -mu(d), d, p_lambda)
            k += 1
    return C


def annulus(N: int, a1: Fraction, a2: Fraction, k_lo=1, k_hi=None, primitive=False) -> Counter:
    C = Counter()
    for d in range(1, N):
        if not (a1 < d <= a2) or mu(d) == 0:
            continue
        for k in range(k_lo, N):
            if k_hi is not None and k >= k_hi:
                break
            if d * k >= N:
                break
            if primitive and gcd(k, N) != 1:
                continue
            if not squarefree(d * k):
                continue
            p_lambda = lambda_base(N - d * k)
            if p_lambda is not None:
                # P(a2)-P(a1) has +mu(d) log d.
                add_logd_lambda(C, mu(d), d, p_lambda)
    return C


def signed_sub(A: Counter, B: Counter) -> Counter:
    C = Counter(A)
    C.subtract(B)
    return +C if False else Counter({k: v for k, v in C.items() if v})


def signed_add(A: Counter, B: Counter) -> Counter:
    C = Counter(A)
    C.update(B)
    return Counter({k: v for k, v in C.items() if v})


def check_case(N: int, a1: Fraction, a2: Fraction, K0: int):
    assert a1 < a2
    full1 = P_direct(N, a1, primitive=False)
    full2 = P_direct(N, a2, primitive=False)
    T = signed_sub(full2, full1)
    A = annulus(N, a1, a2)
    assert T == A, ("full annulus", N, a1, a2, T, A)

    prim1 = P_direct(N, a1, primitive=True)
    prim2 = P_direct(N, a2, primitive=True)
    np1 = signed_sub(full1, prim1)
    np2 = signed_sub(full2, prim2)
    Aprim = annulus(N, a1, a2, primitive=True)
    assert signed_sub(prim2, prim1) == Aprim, ("primitive annulus", N, a1, a2)
    assert T == signed_add(Aprim, signed_sub(np2, np1)), ("nonprimitive restoration", N, a1, a2)

    low = annulus(N, a1, a2, k_lo=1, k_hi=K0)
    high = Counter()
    H = K0
    while H < N:
        block_ann = annulus(N, a1, a2, k_lo=H, k_hi=2 * H)
        block_diff = signed_sub(P_block(N, a2, H), P_block(N, a1, H))
        assert block_diff == block_ann, ("common block", N, a1, a2, H)
        high = signed_add(high, block_diff)
        H *= 2
    assert T == signed_add(low, high), ("low+dyadic", N, a1, a2)


pairs = [
    (Fraction(2), Fraction(5)),
    (Fraction(5, 2), Fraction(13, 2)),
    (Fraction(3), Fraction(9)),
    (Fraction(7, 3), Fraction(29, 3)),
]
count = 0
for N in range(20, 161):
    for a1, a2 in pairs:
        if a2 >= N:
            continue
        for K0 in (2, 3, 5, 8):
            check_case(N, a1, a2, K0)
            count += 1

print(f"PASS {count} exact annulus / primitive-restoration / common-dyadic cases")
