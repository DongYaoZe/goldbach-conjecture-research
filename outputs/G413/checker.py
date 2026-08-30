from fractions import Fraction
from itertools import permutations, combinations
from math import comb


def factorial(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def factor(n):
    out = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            k = 0
            while x % p == 0:
                x //= p
                k += 1
            out.append((p, k))
        p += 1
    if x > 1:
        out.append((x, 1))
    return out


def divisors(n):
    ds = [1]
    for p, k in factor(n):
        ds = [d * p**j for d in ds for j in range(k + 1)]
    return ds


def mobius(n):
    mu = 1
    for _, k in factor(n):
        if k >= 2:
            return 0
        mu = -mu
    return mu


def highpart(n, R):
    h = 1
    for p, _ in factor(n):
        if p > R:
            h *= p
    return h


def uniform_first_high_check(primes, R):
    lows = [p for p in primes if p <= R]
    highs = [p for p in primes if p > R]
    if not highs:
        return
    k = len(primes)
    kfac = factorial(k)
    by_s = {s: 0 for s in highs}
    for perm in permutations(primes):
        s = next(p for p in perm if p > R)
        by_s[s] += 1
    for s in highs:
        assert Fraction(by_s[s], kfac) == Fraction(1, len(highs))

    # Exact event count for a prescribed low prefix-set C and first high s.
    for j in range(len(lows) + 1):
        for C in combinations(lows, j):
            C = set(C)
            n = k - j - 1
            expected = factorial(j) * factorial(n)
            for s in highs:
                cnt = 0
                for perm in permutations(primes):
                    if set(perm[:j]) == C and perm[j] == s:
                        cnt += 1
                assert cnt == expected


def pl_order_probability(order, rates):
    rem = sum(rates[p] for p in order)
    ans = Fraction(1)
    for p in order:
        ans *= Fraction(rates[p], rem)
        rem -= rates[p]
    return ans


def size_biased_first_high_check(primes, R, rates):
    highs = [p for p in primes if p > R]
    by_s = {s: Fraction(0) for s in highs}
    for perm in permutations(primes):
        prob = pl_order_probability(perm, rates)
        s = next(p for p in perm if p > R)
        by_s[s] += prob
    den = sum(rates[s] for s in highs)
    for s in highs:
        assert by_s[s] == Fraction(rates[s], den)


def fixed_depth_tail_check(ell, k):
    # ell low labels, exactly one high label, uniform permutation.
    p = Fraction(1)
    for j in range(k):
        p *= Fraction(ell - j, ell + 1 - j)
    assert p == Fraction(ell + 1 - k, ell + 1)


def product_crossing_check(primes, Y):
    k = len(primes)
    u = 1
    for p in primes:
        u *= p
    counts = {}
    for perm in permutations(primes):
        d = 1
        for p in perm:
            d *= p
            if d > Y:
                counts[d] = counts.get(d, 0) + 1
                break
        else:
            raise AssertionError("threshold was not crossed")
    mass = Fraction(0)
    for d, cnt in counts.items():
        r = sum(1 for p in primes if d % p == 0)
        cY = sum(1 for p in primes if d % p == 0 and d // p <= Y < d)
        lam = Fraction(cY, r * comb(k, r))
        assert lam == Fraction(cnt, factorial(k))
        mass += lam
    assert mass == 1


def c_u1_prime_power(p, k):
    # c_{R,u}(p^k)=p^{-ku}-p^{-(k-1)u}; here u=1.
    return Fraction(1, p**k) - Fraction(1, p ** (k - 1))


def c_u1(n, R):
    ans = Fraction(1)
    for p, k in factor(n):
        if p > R:
            return Fraction(0)
        ans *= c_u1_prime_power(p, k)
    return ans


def weighted_mobius_convolution_check(R, limit):
    # beta_1(n)=mu(n) H_R(n)^{-1} = (mu(n)n^{-1}) * c_{R,1}(n).
    for n in range(1, limit + 1):
        lhs = Fraction(mobius(n), highpart(n, R))
        rhs = Fraction(0)
        for d in divisors(n):
            m = n // d
            rhs += Fraction(mobius(m), m) * c_u1(d, R)
        assert lhs == rhs, (n, lhs, rhs)


for primes, R in [([2, 3, 5, 7], 3), ([2, 3, 5, 7, 11], 5), ([2, 5, 7], 2)]:
    uniform_first_high_check(primes, R)

size_biased_first_high_check(
    [2, 3, 5, 7], 3, {2: 2, 3: 3, 5: 5, 7: 7}
)
size_biased_first_high_check(
    [2, 3, 5, 7, 11], 5, {2: 1, 3: 4, 5: 2, 7: 6, 11: 9}
)

for ell in [3, 10, 50, 100]:
    for k in [1, 2, 3]:
        if k <= ell:
            fixed_depth_tail_check(ell, k)

product_crossing_check([2, 3, 5, 7], 10)
product_crossing_check([2, 3, 5, 7, 11], 20)
weighted_mobius_convolution_check(5, 1000)

# A concrete low-only crossing before a high prime exists.
primes = [2, 3, 5, 101]
Y = 20
low_cross = 0
for perm in permutations(primes):
    d = 1
    for p in perm:
        d *= p
        if d > Y:
            if p <= 5:
                low_cross += 1
            break
assert low_cross == 6

print("uniform first-high permutation identity: PASS")
print("size-biased/Plackett-Luce first-high collapse: PASS")
print("fixed-depth one-high tail formula: PASS")
print("plain-mu product first-crossing identity: PASS")
print("weighted-Mobius low-prime correction convolution (u=1): PASS")
print("low-only product crossing example count: 6/24")
print("ALL G413 EXACT CHECKS PASSED")
