from __future__ import annotations

from fractions import Fraction
from math import gcd, isclose, log


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mobius(n: int) -> int:
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def mangoldt(n: int) -> float:
    f = factor(n)
    if len(f) != 1:
        return 0.0
    p, _e = next(iter(f.items()))
    return log(p)


def divisors(n: int) -> list[int]:
    ds = []
    for d in range(1, int(n**0.5) + 1):
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
    return sorted(ds)


# 1. Exact Dirichlet-convolution identity mu*Lambda = -mu log, checked numerically.
max_err = 0.0
for n in range(2, 501):
    lhs = mobius(n) * log(n)
    rhs = -sum(mobius(r) * mangoldt(n // r) for r in divisors(n))
    max_err = max(max_err, abs(lhs - rhs))
assert max_err < 1e-12, max_err


# 2. gcd reduction and sign identity on squarefree a,r.
#    a=gq, r=gs => mu(a)mu(r)=mu(q)mu(s), and ab+rt=N iff qb+st=N/g.
for N in (210, 330, 462, 770):
    for a in range(2, 60):
        if mobius(a) == 0:
            continue
        for r in range(2, 60):
            if mobius(r) == 0:
                continue
            g = gcd(a, r)
            q, s = a // g, r // g
            assert gcd(q, s) == 1
            assert gcd(g, q) == gcd(g, s) == 1
            assert mobius(a) * mobius(r) == mobius(q) * mobius(s)
            if N % g:
                continue
            n = N // g
            for b in range(1, 15):
                for t in range(2, 30):
                    assert (a * b + r * t == N) == (q * b + s * t == n)


# 3. Exact scale translation for Maynard Theorem 1.2.
# q ~ N^(1/2), T ~ N^(1-rho). Requiring q <= T^(1/2+delta)
# gives rho <= 2 delta/(1+2 delta). At the theorem supremum delta=1/1000,
# the limiting rho is 1/501 (the theorem itself is strict delta<1/1000).
delta_sup = Fraction(1, 1000)
rho_sup = 2 * delta_sup / (1 + 2 * delta_sup)
assert rho_sup == Fraction(1, 501)

# A legal fixed interior example, delta0=1/2000, has rho ceiling 1/1001.
delta0 = Fraction(1, 2000)
rho0 = 2 * delta0 / (1 + 2 * delta0)
assert rho0 == Fraction(1, 1001)


# 4. Maynard Theorem 1.2's Q2,Q3 parameter window is nonempty.
# At the limiting delta=1/1000 the Q2 exponent lies strictly between 1/25 and 43/1000.
lo_q2 = 40 * delta_sup
hi_q2 = Fraction(1, 20) - 7 * delta_sup
assert lo_q2 == Fraction(1, 25)
assert hi_q2 == Fraction(43, 1000)
assert lo_q2 < hi_q2

# Choosing the midpoint exponent gives a nonempty Q3 interval.
q2 = (lo_q2 + hi_q2) / 2
lo_q3 = Fraction(1, 10) + 12 * delta_sup - q2
hi_q3 = Fraction(1, 10) - 4 * delta_sup - Fraction(3, 5) * q2
assert q2 == Fraction(83, 2000)
assert lo_q3 == Fraction(141, 2000)
assert hi_q3 == Fraction(711, 10000)
assert lo_q3 < hi_q3


# 5. Main-term change of variables: n=N/g, u=s*t/n gives g*s*t=N*u exactly.
for N, g, s, t in [(30030, 3, 5, 101), (510510, 7, 11, 103)]:
    assert N % g == 0
    n = Fraction(N, g)
    u = Fraction(s * t, n)
    assert Fraction(g) * s * t == Fraction(N) * u


print('mu*Lambda max numerical error:', max_err)
print('Maynard delta supremum:', delta_sup)
print('limiting rho supremum:', rho_sup, float(rho_sup))
print('interior delta0, rho0:', delta0, rho0, float(rho0))
print('limiting Q2 exponent window:', lo_q2, hi_q2)
print('midpoint Q2 exponent:', q2)
print('corresponding Q3 exponent window:', lo_q3, hi_q3)
print('all exact algebra/scale checks passed')
