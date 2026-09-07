from __future__ import annotations

import math
from fractions import Fraction


def smoothstep_F(t: float) -> float:
    if t <= 0.0:
        return 0.0
    if t >= 1.0:
        return 1.0
    # Exact polynomial integral of u^12 (1-u)^12, normalized by Beta(13,13).
    num = 0.0
    for j in range(13):
        num += ((-1.0) ** j) * math.comb(12, j) * (t ** (13 + j)) / (13 + j)
    den = math.factorial(12) * math.factorial(12) / math.factorial(25)
    return num / den


def chi(x: float) -> float:
    return 1.0 - smoothstep_F(x - 1.0)


def w(x: float) -> float:
    return chi(x) - chi(2.0 * x)


def simpson(f, a: float, b: float, n: int = 40000) -> float:
    if n % 2:
        n += 1
    h = (b - a) / n
    s = f(a) + f(b)
    for k in range(1, n):
        s += (4.0 if k % 2 else 2.0) * f(a + k * h)
    return s * h / 3.0


def mobius_sieve(n: int):
    mu = [1] * (n + 1)
    is_prime = [True] * (n + 1)
    primes = []
    mu[0] = 0
    for i in range(2, n + 1):
        if is_prime[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            is_prime[i * p] = False
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def check_scale_identities() -> None:
    betas = [Fraction(9, 16), Fraction(23, 40), Fraction(7, 12)]
    for beta in betas:
        h = beta - Fraction(1, 2)
        r = 2 * h
        g = Fraction(1, 2) - r
        f = 1 - beta
        assert h + r + g == beta  # H R G = P
        assert 2 * r + 2 * g == 1  # R^2 G^2 = N
        assert h + f - Fraction(1, 2) == 0  # h F / q has scale N^0
        assert 1 - (2 * r + 2 * g) == 0  # N/(r1r2p1p2) has scale N^0


def check_g583_weight() -> tuple[float, list[float]]:
    # w is supported on [1/2,2]. Its Mellin -1 moment is exactly log 2;
    # numerical quadrature is diagnostic only.
    m1 = simpson(lambda x: w(x) / x, 0.5, 2.0)
    assert abs(m1 - math.log(2.0)) < 2e-8, (m1, math.log(2.0))
    inverse_moments = []
    for m in range(0, 11):
        val = simpson(lambda x, mm=m: w(x) / (x ** (mm + 1)), 0.5, 2.0)
        assert val > 0.0
        inverse_moments.append(val)
    return m1, inverse_moments


def check_primitive_constant() -> tuple[float, float]:
    D = 50000
    mu = mobius_sieve(D)
    partial = sum(mu[d] / (d * d) for d in range(1, D + 1))
    target = 6.0 / (math.pi * math.pi)
    assert abs(partial - target) < 5e-5, (partial, target)
    e = 1
    I_abs_sq = (math.log(2.0) ** 2) / (4.0 * math.pi * math.pi * e * e)
    primitive = target * I_abs_sq
    closed = 3.0 * (math.log(2.0) ** 2) / (2.0 * math.pi ** 4 * e * e)
    assert abs(primitive - closed) < 1e-15
    assert primitive > 0.0
    return partial, primitive


def main() -> None:
    check_scale_identities()
    m1, inv = check_g583_weight()
    partial, primitive = check_primitive_constant()
    print("G983 CHECKER PASS")
    print("scale-free U1 exponent identities PASS")
    print("G583 integral w(t)/t dt =", repr(m1), "target log(2)=", repr(math.log(2.0)))
    print("inverse Mellin moments m=0..10 all positive; min=", min(inv), "max=", max(inv))
    print("sum_{d<=50000} mu(d)/d^2 =", repr(partial), "target 6/pi^2=", repr(6.0 / math.pi**2))
    print("primitive one-sided constant e=1 =", repr(primitive))
    print("finite computations are diagnostic only")


if __name__ == "__main__":
    main()
