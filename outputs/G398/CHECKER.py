from math import gcd


def mu(n: int) -> int:
    x = n
    sign = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            sign = -sign
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        sign = -sign
    return sign


def primes_upto(n: int):
    return [x for x in range(2, n + 1) if all(x % p for p in range(2, int(x ** 0.5) + 1))]


checked = 0
for N in range(20, 121, 2):
    for p in primes_upto(11):
        for e in (1, 2):
            pe = p ** e
            for h in range(1, 9):
                A = pe * h
                for v in range(1, 16):
                    if gcd(v, p) != 1 or mu(v) == 0:
                        continue
                    q = A * v
                    if q >= N:
                        continue
                    for d in range(1, N):
                        if mu(d) == 0:
                            continue
                        for m in range(1, N // q + 1):
                            if mu(m) == 0:
                                continue
                            rem = N - q * m
                            if rem <= 0 or rem % d:
                                continue
                            k = rem // d

                            g = gcd(d, m)
                            D = d // g
                            n = m // g
                            assert gcd(D, n) == 1
                            assert N % g == 0
                            N0 = N // g

                            c = gcd(D, A)
                            assert N0 % c == 0
                            D0 = D // c
                            A0 = A // c
                            N1 = N0 // c

                            r = gcd(D0, N1)
                            E = D0 // r
                            N2 = N1 // r
                            assert v % r == 0
                            w = v // r
                            assert gcd(E, A0 * n) == 1
                            assert gcd(E, N2) == 1
                            assert (A0 * n * w - N2) % E == 0

                            a = gcd(g, A0)
                            G0 = g // a
                            s = gcd(G0, w)
                            u = w // s
                            G = G0 // s
                            assert gcd(u, G0) == 1
                            assert gcd(u, r) == 1
                            assert gcd(u, p) == 1
                            assert gcd(E, u) == 1
                            assert E * k + A0 * n * s * u == N2

                            actual = d // gcd(d, q)
                            assert actual == G * E
                            checked += 1

print(f"PASS normalized tuples {checked}")
