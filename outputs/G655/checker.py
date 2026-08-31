from __future__ import annotations

import math
from itertools import product


def primes_upto(n: int):
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n**0.5) + 1):
        if sieve[p]:
            sieve[p*p:n+1:p] = b"\x00" * (((n - p*p)//p) + 1)
    return [i for i in range(2, n+1) if sieve[i]]


def mobius(n: int) -> int:
    m = n
    s = 1
    p = 2
    while p*p <= m:
        if m % p == 0:
            m //= p
            s = -s
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        s = -s
    return s


def prime_support(n: int):
    out = set()
    m = n
    p = 2
    while p*p <= m:
        if m % p == 0:
            out.add(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        out.add(m)
    return out


def h_of_c(d: int, c: int) -> int:
    return int(prime_support(d).issubset(prime_support(c)))


def divisors(n: int):
    return [d for d in range(1, n+1) if n % d == 0]


def f_c(n: int, c: int) -> int:
    return mobius(n) if math.gcd(n, c) == 1 else 0


def check_convolution():
    cases = 0
    for c in [6, 10, 15, 30, 42, 70, 105, 210]:
        for n in range(1, 250):
            rhs = sum(mobius(n//d) * h_of_c(d, c) for d in divisors(n))
            assert rhs == f_c(n, c), (c, n, rhs, f_c(n,c))
            cases += 1
    print("PASS exact f_c = mu * h_c convolution; cases", cases)


def raw_sum(x: int, q: int, a: int, c: int) -> int:
    return sum(f_c(n,c) for n in range(1,x+1) if n % q == a % q)


def check_progression_convolution():
    cases = 0
    for c in [6, 10, 15, 30, 42]:
        for q in range(2, 17):
            if math.gcd(q,c) != 1:
                continue
            for a in range(1,q):
                if math.gcd(a,q) != 1:
                    continue
                for x in [25, 50, 90]:
                    lhs = raw_sum(x,q,a,c)
                    rhs = 0
                    for d in range(1,x+1):
                        if h_of_c(d,c):
                            inv = pow(d, -1, q)
                            y = x//d
                            rhs += sum(mobius(m) for m in range(1,y+1) if m % q == (a*inv) % q)
                    assert lhs == rhs, (c,q,a,x,lhs,rhs)
                    cases += 1
    print("PASS exact AP convolution for (q,c)=1; cases", cases)


def check_large_prime_union():
    # Finite diagnostic of the pointwise union bound used in G655.L.
    x = 500
    c_small = 2*3*5
    large_ps = [17,19,23]
    c = c_small
    for p in large_ps:
        c *= p
    total_actual = 0
    total_bound = 0
    Q = 19
    for q in range(1,Q+1):
        if math.gcd(q,c) != 1:
            continue
        best = 0
        for a in range(q):
            if math.gcd(a,q) != 1:
                continue
            for z in [100,250,500]:
                diff = abs(raw_sum(z,q,a,c)-raw_sum(z,q,a,c_small))
                best = max(best,diff)
        total_actual += best
        total_bound += sum(x//(p*q)+1 for p in large_ps)
    assert total_actual <= total_bound
    print("PASS finite large-target-prime union inequality", total_actual, total_bound)


def check_reciprocal_mass():
    # Sorted distinct primes p_j >= j+1 imply product (1-1/p)^-1 <= r+1.
    ps = primes_upto(200)
    for r in range(1, min(30,len(ps))+1):
        prodv = 1.0
        for p in ps[:r]:
            prodv *= 1.0/(1.0-1.0/p)
        assert prodv <= r+1+1e-12
    print("PASS elementary reciprocal Euler mass <= omega(c)+1")


def check_exponent_ledger():
    for A in [1,2,5,10,20]:
        Bt = A + 4
        assert 2-Bt <= -A-2
        # large-prime main term x L^(2-Bt)/(Bt log L) beats x L^-A
        for J in [2,6,12]:
            Bmu = 20
            B0 = Bmu + J/2 + 3
            assert B0 - J/2 >= Bmu + 3
    print("PASS fixed-log threshold/root-range exponent ledger")


def elementary_symmetric(vals, k):
    dp = [0.0]*(k+1)
    dp[0] = 1.0
    for v in vals:
        for j in range(k,0,-1):
            dp[j] += dp[j-1]*v
    return dp[k]


def check_medium_prime_tail():
    # Diagnostic only: products of J+1 primes in [kappa L/2,kappa L]
    # lie above L^J and already carry an iterated-log-sized reciprocal tail.
    for L in [2000, 5000, 10000]:
        kappa = 0.4
        lo = int(kappa*L/2)
        hi = int(kappa*L)
        ps = [p for p in primes_upto(hi) if p > lo]
        for J in [1,2,3]:
            if len(ps) < J+1:
                continue
            assert (lo+1)**(J+1) > L**J
            tail_piece = elementary_symmetric([1.0/p for p in ps], J+1)
            # Merely verify it is many orders larger than L^-10 on finite samples.
            assert tail_piece > L**-10
    print("PASS finite medium-prime tail diagnostic")


if __name__ == "__main__":
    check_convolution()
    check_progression_convolution()
    check_large_prime_union()
    check_reciprocal_mass()
    check_exponent_ledger()
    check_medium_prime_tail()
    print("ALL G655 CHECKS PASS")
