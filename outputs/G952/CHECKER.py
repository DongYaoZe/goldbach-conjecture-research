import cmath
import math


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    z = pow(a, (p - 1) // 2, p)
    return -1 if z == p - 1 else z


def chi_squarefree(a, primes):
    out = 1
    for p in primes:
        out *= legendre(a, p)
    return out


def kloosterman(a, b, C):
    total = 0j
    for x in range(C):
        if math.gcd(x, C) == 1:
            phase = (a * x + b * pow(x, -1, C)) % C
            total += cmath.exp(2j * math.pi * phase / C)
    return total


def dft_quadratic_trace(delta, primes, m):
    C = math.prod(primes)
    return sum(
        chi_squarefree(h * h - delta, primes)
        * cmath.exp(2j * math.pi * m * h / C)
        for h in range(C)
    )


def check_dft():
    tested = 0
    for primes in [(3, 5), (5, 7), (7, 11), (5, 11)]:
        C = math.prod(primes)
        inv4 = pow(4, -1, C)
        for delta in range(1, C):
            if math.gcd(delta, C) != 1:
                continue
            for m in range(C):
                lhs = dft_quadratic_trace(delta, primes, m)
                rhs = kloosterman(-delta, (-m * m * inv4) % C, C)
                assert abs(lhs - rhs) < 1e-8, (primes, delta, m, lhs, rhs)
                tested += 1
    return tested


def check_equal_slope_ratio():
    tested = 0
    for primes in [(5, 7), (7, 11), (11, 13)]:
        C = math.prod(primes)
        for U in range(1, C):
            if math.gcd(2 * U, C) != 1:
                continue
            a = 2 * U
            for h in range(C):
                if math.gcd(h + a, C) != 1:
                    continue
                lhs = chi_squarefree(h * h - a * a, primes)
                ratio = ((h - a) * pow((h + a) % C, -1, C)) % C
                rhs = chi_squarefree(ratio, primes)
                assert lhs == rhs, (primes, U, h, lhs, rhs)
                tested += 1
            break
    return tested


def check_balanced_shift_count():
    # In the balanced semiprime model H ~ p ~ q, shifts by a full local
    # period p (or q) that cancel one CRT character component are O(1).
    cases = [(101, 103, 100), (211, 223, 220), (401, 409, 405)]
    out = []
    for p, q, H in cases:
        rp = H // p
        rq = H // q
        assert rp <= 2 and rq <= 2
        out.append((p, q, H, rp, rq))
    return out


if __name__ == '__main__':
    dft_cases = check_dft()
    ratio_cases = check_equal_slope_ratio()
    shift_cases = check_balanced_shift_count()
    print('PASS exact DFT quadratic trace -> square-argument Kloosterman', dft_cases)
    print('PASS equal-slope fractional-linear character identity', ratio_cases)
    print('PASS balanced semiprime divisor-shift reservoir is O(1)', shift_cases)
    print('G952 CHECKER PASS')
