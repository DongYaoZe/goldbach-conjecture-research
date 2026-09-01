import cmath
import math


def ee(x):
    return cmath.exp(2j * math.pi * x)


def inv(a, m):
    return pow(a, -1, m)


def kloosterman(a, b, c):
    return sum(
        ee((a * x + b * inv(x, c)) / c)
        for x in range(1, c)
        if math.gcd(x, c) == 1
    )


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def prime_fhat(p, A, B, h):
    return sum(
        kloosterman(A * k, B * k, p) * ee(h * k / p)
        for k in range(1, p)
    )


def prime_rhs(p, A, B, h):
    return 1 + p * legendre(h * h - 4 * A * B, p)


def prime_factors_squarefree(n):
    out = []
    d = 2
    m = n
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            m //= d
            if m % d == 0:
                raise ValueError("not squarefree")
        d += 1
    if m > 1:
        out.append(m)
    return out


def composite_fhat(C, A, B, h):
    return sum(
        kloosterman(A * k, B * k, C) * ee(h * k / C)
        for k in range(C)
        if math.gcd(k, C) == 1
    )


def composite_product_rhs(C, A, B, h):
    ans = 1
    for p in prime_factors_squarefree(C):
        ans *= 1 + p * legendre(h * h - 4 * A * B, p)
    return ans


def jacobi_squarefree(a, s):
    if s == 1:
        return 1
    ans = 1
    for p in prime_factors_squarefree(s):
        ans *= legendre(a, p)
    return ans


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def composite_divisor_rhs(C, A, B, h):
    disc = h * h - 4 * A * B
    return sum(s * jacobi_squarefree(disc, s) for s in divisors(C))


def unrestricted_fhat(C, A, B, h):
    return sum(
        kloosterman(A * k, B * k, C) * ee(h * k / C)
        for k in range(C)
    )


def root_count(C, A, B, h):
    return sum(
        1
        for x in range(C)
        if math.gcd(x, C) == 1
        and (A * x * x + h * x + B) % C == 0
    )


def main():
    max_err = 0.0
    prime_cases = 0
    for p in [5, 7, 11, 13, 17, 19]:
        for A in range(1, min(p, 5)):
            for B in range(1, min(p, 5)):
                if math.gcd(A * B, p) != 1:
                    continue
                for h in range(p):
                    lhs = prime_fhat(p, A, B, h)
                    rhs = prime_rhs(p, A, B, h)
                    max_err = max(max_err, abs(lhs - rhs))
                    prime_cases += 1

    composite_cases = 0
    for C in [15, 21, 35, 55, 77]:
        for A, B in [(1, 1), (2, 1), (2, 3), (4, 1)]:
            if math.gcd(A * B, C) != 1:
                continue
            for h in range(C):
                lhs = composite_fhat(C, A, B, h)
                rhs1 = composite_product_rhs(C, A, B, h)
                rhs2 = composite_divisor_rhs(C, A, B, h)
                max_err = max(max_err, abs(lhs - rhs1), abs(lhs - rhs2))
                composite_cases += 1

    root_cases = 0
    for C in [9, 15, 21, 25, 27, 35]:
        for A, B in [(1, 1), (2, 1), (2, 3)]:
            if math.gcd(A * B, C) != 1:
                continue
            for h in range(C):
                lhs = unrestricted_fhat(C, A, B, h)
                rhs = C * root_count(C, A, B, h)
                max_err = max(max_err, abs(lhs - rhs))
                root_cases += 1

    # Balanced semiprime exponent ledger: C=P^2, K=H=P.
    # s=1 term exponent 0; s~P proper terms exponent 1; full term exponent 2.
    proper_exponents = [0, 1, 1]
    full_exponent = 2
    assert max(proper_exponents) <= full_exponent - 1

    # Blomer--Pascadi critical operator exponent and diagonal nuclear-norm tax.
    op_exp_C = 31 / 32
    N_exp_C = 1 / 2
    blackbox_diag_exp_C = op_exp_C + N_exp_C
    direct_diag_exp_C = 1
    assert abs(blackbox_diag_exp_C - 47 / 32) < 1e-12
    assert blackbox_diag_exp_C > direct_diag_exp_C

    assert max_err < 1e-8, max_err
    print("G838 CHECKER PASS")
    print("prime Fourier cases=", prime_cases)
    print("squarefree composite Fourier cases=", composite_cases)
    print("arbitrary-modulus root-count cases=", root_cases)
    print("max numerical error=", max_err)
    print("proper-conductor exponents P^", proper_exponents, "vs full P^", full_exponent)
    print("BP black-box diagonal exponent C^", blackbox_diag_exp_C, "vs direct C^", direct_diag_exp_C)


if __name__ == "__main__":
    main()
