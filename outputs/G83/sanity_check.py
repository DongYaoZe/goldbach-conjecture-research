import math

A_TARGET = 1.189
B_TARGET = 1.209226
AGGREGATE_CONSTANT = 0.04 * 0.04 * 0.01 * 0.01
EVEN_TARGET_DENSITY = (B_TARGET - A_TARGET) / 2
C_X = AGGREGATE_CONSTANT / EVEN_TARGET_DENSITY
C_N = C_X / B_TARGET


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    # Deterministic Miller--Rabin bases for n < 2^64.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def first_prime(lo: float, hi: float):
    n = math.ceil(lo)
    if n <= 2 <= hi:
        return 2
    if n % 2 == 0:
        n += 1
    while n <= hi:
        if is_prime(n):
            return n
        n += 2
    return None


def check_x(X: int):
    x14 = X ** 0.25
    x12 = X ** 0.5
    p1 = first_prime(0.60 * x14, 0.61 * x14)
    p2 = first_prime(0.70 * x14, 0.71 * x14)
    p3 = first_prime(0.45 * x12, 0.46 * x12)
    q = first_prime(1.00 * X, 1.01 * X)
    assert None not in (p1, p2, p3, q)
    m = p1 * p2 * p3
    N = m + q
    assert p1 < p2 < p3
    assert N % 2 == 0
    assert math.gcd(m, N) == 1
    assert A_TARGET * X <= N <= B_TARGET * X
    assert q > X > m
    A = p1 * p2
    for L in (1, 2, 10):
        alpha = math.sqrt(N) / (math.log(N) ** L)
        assert A > alpha
        assert p3 > alpha
        assert p2 * p3 > alpha
        assert p1 * p3 > alpha
        assert m > alpha

    # Exact five physical coefficients for the canonical Omega=3 complement.
    c_k1 = +math.log(m)
    c_kp1 = -math.log(p2 * p3)
    c_kp2 = -math.log(p1 * p3)
    c_kp3 = -math.log(p1 * p2)
    c_kp1p2 = +math.log(p3)
    c_low = c_k1 + c_kp1 + c_kp2
    c_mutual = c_kp3 + c_kp1p2
    c_full = c_low + c_mutual
    assert abs(c_low + math.log(p3)) < 1e-12
    assert abs(c_mutual - math.log(p3 / (p1 * p2))) < 1e-12
    assert abs(c_full + math.log(p1 * p2)) < 1e-12

    return {
        'X': X, 'p1': p1, 'p2': p2, 'p3': p3, 'q': q,
        'm': m, 'N': N, 'ratio': p3 / (p1 * p2),
        'low': c_low, 'mutual': c_mutual, 'full': c_full,
    }


print(f'aggregate_constant={AGGREGATE_CONSTANT:.17g}')
print(f'even_target_density={EVEN_TARGET_DENSITY:.17g}')
print(f'C_X={C_X:.17g}')
print(f'C_N={C_N:.17g}')
for X in (10**8, 10**12, 10**16):
    r = check_x(X)
    print('X={X} p1={p1} p2={p2} p3={p3} q={q} m={m} N={N} ratio={ratio:.12f} low={low:.12f} mutual={mutual:.12f} full={full:.12f}'.format(**r))
print('ALL_ASSERTIONS_PASSED')
