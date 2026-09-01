import math
from math import gcd, log


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    parity = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            if e >= 2:
                return 0
            parity ^= 1
        p += 1
    if x > 1:
        parity ^= 1
    return -1 if parity else 1


def von_mangoldt(n: int) -> float:
    if n <= 1:
        return 0.0
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            if x == 1:
                return log(p)
            return 0.0
        p += 1
    return log(n)  # n prime


def residue_count(M: int, a: int, b: int) -> int:
    return sum(1 for m in range(1, M) if m % a == 0 and (M - m) % b == 0)


def zf(N: int):
    L = N - 1
    Z = 0.0
    F = 0.0
    for d in range(1, L + 1):
        md = mobius(d)
        if md == 0:
            continue
        for e in range(1, L + 1):
            me = mobius(e)
            if me == 0:
                continue
            g = gcd(d, e)
            if N % g:
                continue
            a, b = d // g, e // g
            M = N // g
            w = md * me * log(d) * log(e) if d > 1 and e > 1 else 0.0
            if w == 0.0:
                continue
            zero = (M - 1) / (a * b)
            exact = residue_count(M, a, b)
            Z += w * zero
            F += w * (exact - zero)
    return Z, F


for N in [4, 6, 8, 10, 12, 14, 16, 18, 20, 30, 50]:
    R = sum(von_mangoldt(n) * von_mangoldt(N - n) for n in range(1, N))
    Z, F = zf(N)
    print(f"N={N:2d} R={R:.12f} Z={Z:.12f} F={F:.12f} residual={R-Z-F:+.3e}")
