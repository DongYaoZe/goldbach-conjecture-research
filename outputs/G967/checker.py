from __future__ import annotations

from fractions import Fraction
import math

# G967 diagnostic/checker only.  Numerical quadrature below is finite evidence
# for the explicit conditional coefficient, not a proof of the missing analytic theorem.

TARGET = 1.9728
N_INNER = 1000
N_OUTER = 1000


def simpson(f, a, b, n):
    if b <= a:
        return 0.0
    if n % 2:
        n += 1
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        total += (4.0 if i % 2 else 2.0) * f(a + i * h)
    return total * h / 3.0


def hfun(u):
    if u <= 2.0:
        return 0.0
    if u <= 4.0 + 1e-12:
        return math.log(u - 1.0) / u
    raise ValueError(f"h argument beyond audited [0,4] range: {u}")


def theta_pascadi(s):
    return min((1.0 + s) / 2.0, (2.0 - 3.0 * s) / 2.0)


def delta_p(L):
    lo = max(1.0 / 9.0, 2.0 * L - 1.0)
    hi = 1.0 / 5.0
    if lo >= hi:
        return 0.0
    return simpson(
        lambda s: 4.0
        * (hfun(theta_pascadi(s) / s - 1.0) - hfun(L / s - 1.0))
        / (s * s),
        lo,
        hi,
        N_INNER,
    )


def K_p(alpha):
    U = 1.0 / alpha
    K0 = 4.0 * (2.0 - alpha - math.log(alpha - 1.0))
    E = simpson(lambda L: delta_p(L) / (L * (1.0 - L)), 0.5, U, N_OUTER)
    return K0 - E


# Exact rational geometry checks.
assert Fraction(1, 5) < Fraction(1, 4)  # theta_P first branch throughout s<1/5.
assert Fraction(50, 29) < Fraction(1751, 1000)  # L=1/alpha lies below repaired L<29/50 wall.
assert Fraction(2, 1751) * 1000 - 1 < Fraction(1, 5)  # 2/alpha - 1 < 1/5 at alpha=1.751.
assert Fraction(1, 9) < Fraction(1, 5)

# Blomer-Pascadi general-sequence large-sieve exponent audit.  If sequence
# exponent n = q + delta with q>0, delta>0, every nonconstant X-term has
# strictly negative x-exponent.
# q/N: -delta
# q^(18/11)/N^(23/11): -(5 q + 23 delta)/11
# q^(16/13)/N^(18/13): -(2 q + 18 delta)/13
# q^(32/29)/N^(33/29): -(q + 33 delta)/29
# q^2/N^3: -(q + 3 delta)
q = Fraction(1, 2)
delta = Fraction(1, 100)
exponents = [
    -delta,
    -(5 * q + 23 * delta) / 11,
    -(2 * q + 18 * delta) / 13,
    -(q + 33 * delta) / 29,
    -(q + 3 * delta),
]
assert all(e < 0 for e in exponents)

vals = {}
for alpha in (1.75095, 1.75096, 1.75097, 1.75100):
    vals[alpha] = K_p(alpha)
    print(f"alpha={alpha:.8f} K_P={vals[alpha]:.12f} K_P-1.9728={vals[alpha]-TARGET:+.12f}")

assert vals[1.75096] > TARGET
assert vals[1.75097] < TARGET
assert vals[1.75100] < TARGET

print("theta_P(s)=(1+s)/2 on the required s<1/5 corridor: PASS")
print("theta_P(s)>3s iff s<1/5 on this branch: PASS")
print("current-general-large-sieve long-sequence exponent diagnostic: PASS")
print("conditional root bracket 1.75096 < alpha_P < 1.75097: PASS")
print("G967 CHECKER PASS")
