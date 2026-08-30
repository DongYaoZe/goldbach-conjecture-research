from math import gcd

# Finite algebra checker for the Route171/G398 normalization used by G420.
# It verifies the new symmetric residue-class observation for the retained
# outer Möbius variable n.  It is not a checker for the analytic BV estimate.

def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    cnt = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            cnt += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def inv(a: int, m: int) -> int:
    if m == 1:
        return 0
    return pow(a % m, -1, m)

primes = [2, 3, 5, 7]
checked = 0
for N in range(20, 121, 2):
    for p in primes:
        for e in (1, 2):
            pe = p ** e
            for h in range(1, 7):
                A = pe * h
                for v in range(1, 17):
                    if gcd(v, p) != 1 or mobius(v) == 0:
                        continue
                    q = A * v
                    if q >= N:
                        continue
                    for d in range(1, 25):
                        if mobius(d) == 0:
                            continue
                        for m in range(1, 25):
                            if mobius(m) == 0:
                                continue
                            rem = N - q * m
                            if rem <= 0 or rem % d:
                                continue
                            k = rem // d
                            if k < 1:
                                continue

                            g = gcd(d, m)
                            if N % g:
                                continue
                            D = d // g
                            n = m // g
                            # For nonzero Mobius d,m, these are pairwise coprime.
                            assert gcd(g, D) == gcd(g, n) == gcd(D, n) == 1

                            c = gcd(D, A)
                            if (N // g) % c:
                                continue
                            D0 = D // c
                            A0 = A // c
                            N1 = N // (g * c)
                            r = gcd(D0, N1)
                            # Solvability forces r | v.
                            assert v % r == 0
                            E = D0 // r
                            N2 = N1 // r
                            w = v // r

                            a = gcd(g, A0)
                            G0 = g // a
                            s = gcd(G0, w)
                            u = w // s
                            G = G0 // s

                            # Exact normalized equation and actual-modulus identity.
                            assert E * k + A0 * n * s * u == N2
                            assert d // gcd(d, q) == G * E

                            # E is coprime to every coefficient needed to invert
                            # either n or u in the normalized congruence.
                            assert gcd(E, A0 * n * N2) == 1
                            assert gcd(E, s * u) == 1
                            assert gcd(E, A0 * s * u) == 1

                            if E > 1:
                                # Previously used u-progression.
                                u_res = (N2 * inv(A0 * n * s, E)) % E
                                assert u % E == u_res
                                # G420: symmetric long n-progression.
                                n_res = (N2 * inv(A0 * s * u, E)) % E
                                assert n % E == n_res
                                assert gcd(n_res, E) == 1
                            checked += 1

print(f"PASS normalized tuples {checked}")
