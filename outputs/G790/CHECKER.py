import cmath
import math


def mu(n: int) -> int:
    m = n
    k = 0
    p = 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            k += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        k += 1
    return -1 if k % 2 else 1


def phi(n: int) -> int:
    return sum(math.gcd(a, n) == 1 for a in range(1, n + 1))


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def e(c: int, x: int) -> complex:
    if c == 1:
        return 1.0 + 0.0j
    return cmath.exp(2j * math.pi * (x % c) / c)


def inv(a: int, c: int) -> int:
    return pow(a % c, -1, c)


def kloosterman(m: int, n: int, c: int) -> complex:
    if c == 1:
        return 1.0 + 0.0j
    return sum(
        e(c, m * x + n * inv(x, c))
        for x in range(1, c)
        if math.gcd(x, c) == 1
    )


def g742_shell(r: int, a: int) -> complex:
    # N=h=s=p2=1 specialization of G742 (4.1).
    total = 0.0j
    for d in divisors(r):
        if d == 1:
            rr_inv_sq = 0
        else:
            rr_inv = inv(r // d, d)
            rr_inv_sq = rr_inv * rr_inv
        total += mu(d) * phi(d) * kloosterman(1, -a * rr_inv_sq, d)
    return total / (r * phi(r))


def coherent_crt_kernel(r: int, u: int) -> complex:
    # New exact formula in G790:
    # K_r(u)=mu(r) sum_{d|r} phi(r/d)^(-1)
    #              e_d(overline(r/d) * overline(u)).
    total = 0.0j
    for d in divisors(r):
        if d == 1:
            phase = 1.0 + 0.0j
        else:
            phase = e(d, inv(r // d, d) * inv(u, d))
        total += phase / phi(r // d)
    return mu(r) * total


# 1. Exact coherent full-Fourier contraction check.
maxerr = 0.0
cases = 0
for r in [3, 5, 7, 15, 21, 35, 105]:
    assert mu(r) != 0 and r % 2 == 1
    for p in range(1, r):
        if math.gcd(p, r) != 1:
            continue
        lhs = sum(
            e(r, a * p) * g742_shell(r, a)
            for a in range(1, r)
            if math.gcd(a, r) == 1
        )
        rhs = coherent_crt_kernel(r, p)
        err = abs(lhs - rhs)
        maxerr = max(maxerr, err)
        cases += 1
        assert err < 2e-9, (r, p, lhs, rhs, err)

print(f"PASS coherent shell/Fourier contraction cases={cases} maxerr={maxerr:.3e}")

# 2. Exact l1 coefficient identity: sum_{d|r} 1/phi(r/d)=r/phi(r).
for r in [3, 5, 7, 15, 21, 35, 105, 1155]:
    lhs = sum(1.0 / phi(r // d) for d in divisors(r))
    rhs = r / phi(r)
    assert abs(lhs - rhs) < 1e-12, (r, lhs, rhs)
print("PASS divisor-shell l1 identity")

# 3. Korolev-Changa Theorem 1 power-margin diagnostic.
# alpha=(29-5 sqrt(33))/8.  Fix epsilon=1/30 and theorem-delta=alpha/60.
alpha = (29.0 - 5.0 * math.sqrt(33.0)) / 8.0
beta0 = (4077.0 + 95.0 * math.sqrt(33.0)) / 7116.0
th_delta = alpha / 60.0


def raw_saving(theta: float) -> float:
    # exponent g(theta) such that Delta=q^{-g(theta)}
    if theta <= beta0:
        return alpha * (theta - 0.5)
    if theta <= 21.0 / 26.0:
        return (4.0 / 19.0) * (theta - 5.0 / 8.0)
    if theta <= 9.0 / 10.0:
        return (theta - 0.5) / 8.0
    if theta <= 12.0 / 13.0:
        return (theta - 0.75) / 3.0
    return theta / 16.0

mins = (10.0, None)
for j in range(100001):
    theta = 17.0 / 30.0 + (1.5 - 17.0 / 30.0) * j / 100000.0
    net = raw_saving(theta) - th_delta
    if net < mins[0]:
        mins = (net, theta)

expected = alpha / 20.0
assert mins[0] >= expected - 1e-12, (mins, expected)
print(
    "PASS Korolev-Changa uniform exponent margin "
    f"min={mins[0]:.9f} at theta={mins[1]:.9f}; alpha/20={expected:.9f}"
)

# Large-divisor restoration d >= P^(3/4): d^{-alpha/20}
# gives at beta>=4/7 the Q-exponent 3 alpha / 140 before fixed-log/o(1) losses.
large_Q_exp = 3.0 * alpha / 140.0
claimed_safe = alpha / 1000.0
assert large_Q_exp > 10 * claimed_safe
print(
    "PASS restoration margin "
    f"large-divisor Q exponent={large_Q_exp:.9f}, safe claimed c={claimed_safe:.9f}"
)
print("G790 diagnostics PASS (finite checks are diagnostic only)")
