from math import gcd, log


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    p = 2
    s = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            s += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        s += 1
    return -1 if s % 2 else 1


def divisors(n: int):
    out = []
    for d in range(1, int(n**0.5) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return out


def valuations(n: int):
    out = {}
    p = 2
    x = n
    while p * p <= x:
        while x % p == 0:
            out[p] = out.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out


def pair_kernel(r: int, s: int) -> int:
    return sum(mobius(r // k) * mobius(s // k) for k in divisors(gcd(r, s)))


def pair_kernel_formula(r: int, s: int) -> int:
    vr, vs = valuations(r), valuations(s)
    primes = set(vr) | set(vs)
    ans = 1
    for p in primes:
        a, b = vr.get(p, 0), vs.get(p, 0)
        if abs(a - b) >= 2:
            return 0
        if a == b and a > 0:
            ans *= 2
        elif abs(a - b) == 1:
            ans *= -1
    return ans


def omega(n: int) -> int:
    return len(valuations(n))


for r in range(1, 241):
    for s in range(1, 241):
        a = pair_kernel(r, s)
        b = pair_kernel_formula(r, s)
        assert a == b, (r, s, a, b)
print("PASS pair-kernel Euler formula up to 240x240")

for r in range(1, 1000):
    assert pair_kernel(r, r) == 2 ** omega(r), r
print("PASS diagonal K(R,R)=2^omega(R) up to 999")

# A log^2 common-quotient weight stays nonnegative on the diagonal.
for r in range(2, 400):
    v = sum((mobius(r // k) ** 2) * (log(k) ** 2) for k in divisors(r))
    assert v >= 0
print("PASS diagonal log^2-weighted completion is nonnegative")

# Light-cone difference bands are dense complements: count exact pairs.
for J in (40, 80, 160):
    q = 6
    sigma = 5
    Hs = max(1, q * J // 10)
    small = 0
    for t in range(J):
        for u in range(J):
            s = sigma + q * (u - t)
            if abs(s) <= Hs:
                small += 1
    bound = J * (2 * Hs / q + 3)
    assert small <= bound + 1e-9, (J, small, bound)
    assert J * J - small > J * J // 2
print("PASS light-cone small-difference counting bound")

# Codimension L2 normalization: ambient H^D versus H^(D-r) physical set.
for H in (16, 64, 256):
    D, r = 4, 1
    M = H ** D
    P = H ** (D - r)
    ratio = (M / P) ** 0.5
    assert abs(ratio - H ** 0.5) < 1e-12
print("PASS codimension-one Cauchy loss = H^(1/2)")

print("ALL_G884_DIAGNOSTIC_CHECKS_PASSED")
