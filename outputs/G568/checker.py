from math import gcd, log


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    p = 2
    cnt = 0
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            if e > 1:
                return 0
            cnt += 1
        p += 1
    if x > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def von_mangoldt(n: int) -> float:
    if n <= 0:
        return 0.0
    # Find the least prime divisor if composite.
    p = 2
    while p * p <= n and n % p:
        p += 1
    if p * p > n:
        return log(n)  # n is prime
    x = n
    while x % p == 0:
        x //= p
    return log(p) if x == 1 else 0.0


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def is_prime(p: int) -> bool:
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def is_prime_power(n: int) -> bool:
    if n <= 1:
        return False
    for p in range(2, n + 1):
        if not is_prime(p):
            continue
        x = p
        while x < n:
            x *= p
        if x == n:
            return True
    return False


nonzero_cells = 0
nonprimitive_cells = 0
primitive_gcd_checks = 0

for C in range(40, 121):
    for B in range(1, 8):
        for u in range(1, 10):
            q = B * u
            g = gcd(q, C)
            for n in range(1, C // q + 1):
                m = C - q * n
                if m <= 0:
                    continue

                # Exact coordinate identity for the completed divisor correction.
                lhs = sum(
                    mobius(r) * von_mangoldt(m // r)
                    for r in divisors(g)
                )
                rhs = sum(
                    mobius(r)
                    * von_mangoldt(C // r - (q // r) * n)
                    for r in divisors(g)
                )
                assert abs(lhs - rhs) < 1e-12

                # Residual gcd and prime-power support of every nonprimitive term.
                for r in divisors(g):
                    if mobius(r) == 0:
                        continue
                    assert gcd(q // r, C // r) == g // r
                    if r == g:
                        primitive_gcd_checks += 1
                        assert gcd(q // r, C // r) == 1
                    val = von_mangoldt(m // r)
                    if val:
                        nonzero_cells += 1
                        h = g // r
                        if h > 1:
                            nonprimitive_cells += 1
                            assert is_prime_power(h), (
                                C,
                                B,
                                u,
                                n,
                                r,
                                g,
                                h,
                                m // r,
                            )

print(
    "G568 finite gcd/prime-power support checks:",
    nonzero_cells,
    "nonprimitive nonzero cells:",
    nonprimitive_cells,
)
print("primitive residual-gcd checks:", primitive_gcd_checks)
print("G568 structural checker: PASS")
