import math


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    parity = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            parity ^= 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        parity ^= 1
    return -1 if parity else 1


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def von_mangoldt(n: int) -> float:
    if n < 2:
        return 0.0
    for p in range(2, n + 1):
        if any(p % r == 0 for r in range(2, int(p ** 0.5) + 1)):
            continue
        v = p
        while v < n:
            v *= p
        if v == n:
            return math.log(p)
    return 0.0


def high_kernel(q: int, D: float) -> float:
    return sum(mobius(d) * math.log(q / d) for d in divisors(q) if d > D)


def low_kernel(q: int, D: float) -> float:
    return sum(mobius(d) * math.log(q / d) for d in divisors(q) if d <= D)


for D in (2.5, 4.0, 7.2):
    for q in range(2, 80):
        lhs = high_kernel(q, D)
        rhs = von_mangoldt(q) - low_kernel(q, D)
        assert abs(lhs - rhs) < 1e-12, (D, q, lhs, rhs)

for N in (40, 44, 50, 58):
    X = N // 2
    P2 = sum(von_mangoldt(q) * mobius(N - 2 * q) for q in range(1, X))
    if X % 2 == 0:
        conv = sum(von_mangoldt(q) * mobius(X - q) for q in range(1, X))
        even_correction = sum(
            von_mangoldt(q) * mobius(X - q) for q in range(1, X) if q % 2 == 0
        )
        assert abs(P2 - (-conv + even_correction)) < 1e-12
    else:
        even_part = sum(
            von_mangoldt(q) * mobius(X - q) for q in range(1, X) if q % 2 == 0
        )
        assert abs(P2 + even_part) < 1e-12

for m, N in ((2, 40), (3, 90), (6, 360), (5, 250)):
    X = N // m
    assert N % (m * m) == 0
    Pm = sum(von_mangoldt(q) * mobius(N - m * q) for q in range(1, X))
    restricted = sum(
        von_mangoldt(q) * mobius(X - q)
        for q in range(1, X)
        if math.gcd(q, m) == 1
    )
    assert abs(Pm - mobius(m) * restricted) < 1e-12

print('G278 finite sanity checks: PASS')
