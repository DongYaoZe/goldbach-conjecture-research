from fractions import Fraction
from math import comb, factorial


def tau_j_from_exponents(j, exps):
    out = 1
    for e in exps:
        out *= comb(e + j - 1, e)
    return out


def sector_sum(K, t, exps):
    s = Fraction(0, 1)
    for j in range(max(1, t), K + 1):
        tau = tau_j_from_exponents(j, exps)
        s += ((-1) ** (j - 1)) * comb(K, j) * comb(j, t) * Fraction(tau, j)
    return s


def partitions(n, max_part=None):
    if n == 0:
        yield ()
        return
    if max_part is None or max_part > n:
        max_part = n
    for first in range(max_part, 0, -1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


K, t = 5, 2
print(f"K={K}, t={t}")
print("Omega <= 4 residual exponent partitions:")
for omega in range(1, 5):
    for exps in partitions(omega):
        val = sector_sum(K, t, exps)
        expected = Fraction(0, 1)
        if omega == 4:
            den = 1
            for e in exps:
                den *= factorial(e)
            expected = Fraction(factorial(K), factorial(t) * den)  # 5!/2!/prod e! = 60/prod e!
        print(f"  Omega={omega:>1}, exponents={exps!s:<12} coefficient={val}, expected={expected}")
        assert val == expected

print("\nOrdered deletion-sequence placement counts for t=2:")
for j in range(2, 6):
    ordered = comb(j, 2)
    unordered_distinct = 2 * ordered
    repeated = ordered
    print(f"  j={j}: fixed ordered (a,b)={ordered}; unordered distinct {{a,b}}={unordered_distinct}; repeated (a,a)={repeated}")

print("\nt=0 diagnostic (Route023 missing-j=0 effect):")
for exps in [(1,), (2,), (3,), (1, 1), (2, 1), (1, 1, 1)]:
    val = sector_sum(K, 0, exps)
    print(f"  exponents={exps!s:<10} coefficient={val}")

print("\nAll assertions passed.")
