from math import gcd, isqrt
from itertools import product


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def mobius(n):
    if n == 1:
        return 1
    x = n
    mu = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            mu = -mu
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        mu = -mu
    return mu


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius_transform(f, N):
    # hat f = mu * f, so f(n)=sum_{d|n} hat f(d)
    out = [0] * (N + 1)
    for d in range(1, N + 1):
        out[d] = sum(mobius(k) * f(d // k) for k in divisors(d))
    return out


def incidence(N, d, e, lo=1, hi=None):
    if hi is None:
        hi = N - 1
    return sum(1 for m in range(lo, hi + 1) if m % d == 0 and (N - m) % e == 0)


def incidence_gcd(N, d, e, lo=1, hi=None):
    if hi is None:
        hi = N - 1
    g = gcd(d, e)
    if N % g:
        return 0
    a, b, M = d // g, e // g, N // g
    # m=d*x = g*a*x; N-m=e*y = g*b*y.
    # Preserve the original m-window exactly.
    return sum(1 for x in range(1, M + 1) if lo <= g * a * x <= hi and (M - a * x) > 0 and (M - a * x) % b == 0)


def semiprime_branch(m):
    # Li-Liu a=1.9 branch: m=r*q, r and q prime, r <= q^(9/10).
    # Integer form r^10 <= q^9. The condition forces r<q for r>1, so one-count is automatic.
    for r in divisors(m):
        if not is_prime(r):
            continue
        q = m // r
        if is_prime(q) and r**10 <= q**9:
            return 1
    return 0


def corr_direct(N, f, g):
    return sum(f(m) * g(N - m) for m in range(1, N))


def corr_incidence(N, fhat, ghat):
    return sum(fhat[d] * ghat[e] * incidence(N, d, e)
               for d in range(1, N) for e in range(1, N))


def odd_prime_product(z, Q):
    P = 1
    for p in range(3, z):
        if is_prime(p) and gcd(p, Q) == 1:
            P *= p
    return P


def sieve_atom_direct(N, c, Q, z, eps_num=1, eps_den=5):
    P = odd_prime_product(z, Q)
    lo = (eps_num * N) // eps_den + 1
    hi = N - 2
    return sum(1 for m in range(lo, hi + 1)
               if m % c == 0 and gcd(m, P) == 1 and is_prime(N - m))


def sieve_atom_expanded(N, c, Q, z, kappa, eps_num=1, eps_den=5):
    P = odd_prime_product(z, Q)
    lo = (eps_num * N) // eps_den + 1
    hi = N - 2
    total = 0
    for s in divisors(P):
        mu = mobius(s)
        D = c * s // gcd(c, s)
        for e in range(1, N):
            total += mu * kappa[e] * incidence(N, D, e, lo, hi)
    return total


def main():
    for N in (30, 42, 60, 84):
        P = lambda n: int(is_prime(n))
        S = lambda n: semiprime_branch(n)
        kap = mobius_transform(P, N)
        rho = mobius_transform(S, N)
        for n in range(1, N + 1):
            assert P(n) == sum(kap[d] for d in divisors(n))
            assert S(n) == sum(rho[d] for d in divisors(n))
        prime_direct = corr_direct(N, P, P)
        prime_inc = corr_incidence(N, kap, kap)
        semi_direct = corr_direct(N, S, P)
        semi_inc = corr_incidence(N, rho, kap)
        contrast_direct = prime_direct - semi_direct
        contrast_inc = sum((kap[d] - rho[d]) * kap[e] * incidence(N, d, e)
                           for d in range(1, N) for e in range(1, N))
        assert prime_direct == prime_inc
        assert semi_direct == semi_inc
        assert contrast_direct == contrast_inc
        for d in range(1, N):
            for e in range(1, N):
                assert incidence(N, d, e) == incidence_gcd(N, d, e)
        for c, Q, z in ((1, N, 7), (3, N * 3, 11), (5, N * 5, 13)):
            assert sieve_atom_direct(N, c, Q, z) == sieve_atom_expanded(N, c, Q, z, kap)
        print(f"N={N}: P={prime_direct} S={semi_direct} contrast={contrast_direct} PASS")
    print("G770_BRIDGE_DIAGNOSTIC=PASS")


if __name__ == '__main__':
    main()
