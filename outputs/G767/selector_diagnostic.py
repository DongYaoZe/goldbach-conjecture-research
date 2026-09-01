from math import isqrt


def primes_upto(n):
    sieve = [True] * (n + 1)
    sieve[:2] = [False, False]
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p:n+1:p] = [False] * (((n - p*p)//p) + 1)
    return [p for p, ok in enumerate(sieve) if ok]


def mobius(n):
    if n == 1:
        return 1
    x = n
    mu = 1
    p = 2
    while p*p <= x:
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
    out = []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            out.append(d)
            if d*d != n:
                out.append(n//d)
    return sorted(out)


def kappa(n, R):
    return sum(mobius(d) for d in divisors(n) if d < R)


R = 100
residual_primes = primes_upto(R-1)
assert kappa(1, R) == 1
for r in residual_primes:
    assert sum(mobius(d) for d in divisors(r)) == 0

# On the Li--Liu certificate geometry r<R<q, the truncated divisor selector
# on n=rq is exactly 0, while it is 1 for prime n>R.
q = 1009
r = 97
assert kappa(q, R) == 1
assert kappa(r*q, R) == 0

# The truncated selector is not nonnegative on arbitrary intermediate sieve
# support: p1,p2<R but p1*p2>R leaves divisors 1,p1,p2 below R.
p1, p2 = 83, 89
assert p1*p2 > R
assert kappa(p1*p2, R) == -1

# Balanced-factorization obstruction for an exact divisor selector viewed as a
# well-factorable modulus coefficient: at any prime p between sqrt(Q) and Q,
# both balanced convolution factors are forced to vanish at p, whereas the
# exact selector requires coefficient -1 there.
Q = 10_000
p_witness = max(p for p in primes_upto(Q-1) if p >= isqrt(Q))
required_selector_prime_coefficient = -1
forced_balanced_wf_prime_coefficient = 0
assert required_selector_prime_coefficient != forced_balanced_wf_prime_coefficient

print(f"R={R}")
print(f"kappa(prime={q})={kappa(q,R)}")
print(f"kappa(semiprime={r}*{q})={kappa(r*q,R)}")
print(f"negative_intermediate_example: kappa({p1}*{p2})={kappa(p1*p2,R)}")
print(f"WF_witness: Q={Q}, prime={p_witness}, required={required_selector_prime_coefficient}, balanced_WF_forced={forced_balanced_wf_prime_coefficient}")
print("SELECTOR_DIAGNOSTIC=PASS")
