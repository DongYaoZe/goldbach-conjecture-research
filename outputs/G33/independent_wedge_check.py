from fractions import Fraction
from math import isqrt


def mobius(n: int) -> int:
    if n == 1:
        return 1
    x = n
    p = 2
    omega = 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            omega += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        omega += 1
    return -1 if omega % 2 else 1


def divisors(n: int):
    return [d for d in range(1, n + 1) if n % d == 0]


def lt_frac_int(k: int, num: int, den: int) -> bool:
    # k < num/den
    return k * den < num


def le_int_frac(d: int, a: Fraction) -> bool:
    return d * a.denominator <= a.numerator


def check(N: int, alpha: Fraction):
    # Replace Lambda(n) by deterministic arbitrary integer weights to test only combinatorics.
    F = {n: ((17*n*n + 11*n + 5) % 23) - 11 for n in range(1, N)}

    # Original S2 after complementary-divisor substitution, retaining triangular cutoff.
    S2 = Fraction(0)
    # We replace log(k/m)=log(1/d) by a formal tag d -> (d^2+3d+1), preserving the dependency on d.
    # This avoids floating-point logs and tests exact finite region/coefficient identities.
    tag = lambda d: d*d + 3*d + 1
    for n in range(1, N):
        m = N - n
        for k in divisors(m):
            if Fraction(k, 1) < Fraction(m, 1) / alpha:
                S2 += F[n] * mobius(m) * mobius(k) * tag(m // k)

    # Rectangle: same outer k range but n<N only.
    Rect = Fraction(0)
    K = Fraction(N - 1, 1) / alpha
    for k in range(1, N):
        if not Fraction(k, 1) < K:
            continue
        for n in range(1, N):
            m = N - n
            if m % k == 0:
                Rect += F[n] * mobius(m) * mobius(k) * tag(m // k)

    # Claimed wedge in d,k coordinates.
    W = Fraction(0)
    for d in range(1, N):
        if not le_int_frac(d, alpha):
            continue
        for k in range(1, N):
            if not Fraction(k, 1) < K:
                continue
            n = N - d*k
            if 1 <= n < N:
                W += F[n] * mobius(d) * (mobius(d*k) ** 2) * tag(d)

    return S2, Rect, W


cases = []
for N in range(6, 31):
    for alpha in [Fraction(3,2), Fraction(2,1), Fraction(7,3), Fraction(3,1), Fraction(11,4), Fraction(5,1)]:
        if alpha >= N-1:
            continue
        S2, Rect, W = check(N, alpha)
        ok = (Rect - S2 == W)
        cases.append((N, alpha, ok, S2, Rect, W))
        if not ok:
            print('FAIL', N, alpha, S2, Rect, W, Rect-S2)
            raise SystemExit(1)
print(f'PASS {len(cases)} exact rational-alpha cases; Rect-S2 equals claimed wedge.')
print('Sample:', cases[:5])
