import math
from math import gcd


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def mu(n):
    if n == 1:
        return 1
    ans = 1
    for _, e in factor(n):
        if e > 1:
            return 0
        ans = -ans
    return ans


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return ds


def tau3(n):
    ans = 1
    for _, e in factor(n):
        ans *= (e + 1) * (e + 2) // 2
    return ans


def c_R(q, R):
    if q > 1 and max((p for p, _ in factor(q)), default=1) > R:
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def D_R(y, R):
    return sum(c_R(q, R) * mu(y // q) * math.log(q) for q in divisors(y))


def s_R(y, R):
    ans = 1
    for p, _ in factor(y):
        if p <= R:
            ans *= p
    return ans


def kappa(n):
    return sum(mu(d) * mu(n // d) for d in divisors(n))


# Route123 support, crude coefficient bound, and Route125 exact log-lift identity.
for R in [3, 5, 10]:
    for y in range(1, 300):
        d = D_R(y, R)
        s = s_R(y, R)
        assert not (s <= R and abs(d) > 1e-10)
        assert not (abs(d) > 1e-10 and not (R < s <= R * R))
        if y > 1:
            assert abs(d) <= math.log(y) * tau3(y) + 1e-10
            rhs = -sum(kappa(r) * math.log(y // r) for r in divisors(y)) / math.log(y)
            assert abs(mu(y) - rhs) < 1e-10

print("D_R support/bound + log-lift: PASS")

# Route123 boundary correlation in the exact Route124 gcd coordinates.
R = 5
for N in range(20, 80, 2):
    direct = 0.0
    for a in range(1, N):
        ma = mu(a)
        if not ma:
            continue
        for b in range(2, N):
            y = N - a * b
            if y <= 0:
                break
            direct += ma * D_R(y, R) * math.log(b)

    gcd_sum = 0.0
    for d in divisors(N):
        K = N // d
        for m in range(1, K):
            for b in range(2, K + 1):
                n = K - m * b
                if n <= 0:
                    break
                if gcd(m, n) != 1:
                    continue
                gcd_sum += mu(d * m) * D_R(d * n, R) * math.log(b)

    assert abs(direct - gcd_sum) < 1e-8

print("Route123 coefficient in Route124 gcd coordinates: PASS")

# Boundary support is arithmetic, not a small numerical-y condition.
examples = [y for y in range(1, 2000) if abs(D_R(y, 5)) > 1e-10]
print("R=5 nonzero D_R examples, largest:", examples[-8:])
print("their s_R:", [s_R(y, 5) for y in examples[-8:]])
