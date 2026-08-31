from math import gcd


def mobius(n: int) -> int:
    if n == 1:
        return 1
    p = 2
    s = 0
    m = n
    while p * p <= m:
        if m % p == 0:
            m //= p
            s += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        s += 1
    return -1 if s % 2 else 1

checked = 0
for c in range(2, 180):
    for a in range(1, c):
        if gcd(a, c) != 1:
            continue
        for E in range(1, c + 1):
            if mobius(E) == 0:
                continue
            for k in range(1, c // E + 1):
                rem = c - k * E
                if rem <= 0 or rem % a:
                    continue
                n = rem // a
                if mobius(n) == 0:
                    continue
                d = gcd(E, c)
                assert n % d == 0 and E % d == 0 and c % d == 0
                E1, n1, c1 = E // d, n // d, c // d
                assert gcd(E1, c1) == 1
                r = gcd(k, c1)
                assert n1 % r == 0 and k % r == 0 and c1 % r == 0
                k1, n2, c2 = k // r, n1 // r, c1 // r
                assert k1 * E1 + a * n2 == c2
                assert gcd(k1, c2) == 1
                assert gcd(E1, c2) == 1
                assert gcd(a, k1) == 1
                assert gcd(d * r, E1 * n2) == 1
                assert gcd(n2, c2) == 1
                assert gcd(n2, k1) == 1
                assert gcd(n2, E1) == 1
                g = d * r
                assert g == gcd(k * E, c) == gcd(n, c)
                assert gcd(d, r) == 1
                lhs_sign = mobius(E) * mobius(n)
                rhs_sign = mobius(r) * mobius(E1) * mobius(n2)
                assert lhs_sign == rhs_sign
                checked += 1
print(f"checked={checked}")
