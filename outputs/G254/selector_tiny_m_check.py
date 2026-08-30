from math import log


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
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def mu(n):
    if n == 1:
        return 1
    s = 0
    for _, e in factor(n):
        if e >= 2:
            return 0
        s += 1
    return -1 if s % 2 else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        base = list(ds)
        mul = 1
        for _ in range(e):
            mul *= p
            ds += [d * mul for d in base]
    return sorted(ds)


def small_radical(n, R):
    z = 1
    for p, _ in factor(n):
        if p <= R:
            z *= p
    return z


def nu(n, R):
    return mu(n) if small_radical(n, R) <= R else 0


def pmax(n):
    fs = factor(n)
    return 1 if not fs else max(p for p, _ in fs)


def cR(q, R):
    if pmax(q) > R:
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def conv_c_mu(n, R):
    return sum(cR(q, R) * mu(n // q) for q in divisors(n))


def check_selector_identities():
    total = 0
    for R in [5, 7, 11, 13, 17]:
        for n in range(1, 500):
            assert nu(n, R) == conv_c_mu(n, R), ("c*mu", R, n, nu(n,R), conv_c_mu(n,R))
            if small_radical(n, R) <= R:
                corr = sum(cR(q, R) * mu(n // q) for q in divisors(n) if q > 1)
                assert corr == 0, ("retained-share correction", R, n, corr)
            total += 1
    return total


def check_m2_identity():
    total = 0
    for R in [5, 7, 11, 13, 17, 29]:
        for z in range(1, 1000):
            lhs = nu(2 * z, R)
            rhs = -mu(z) if (z % 2 == 1 and small_radical(z, R) <= R / 2) else 0
            assert lhs == rhs, ("m=2", R, z, lhs, rhs, small_radical(z,R))
            total += 1
    return total


def original_high_a_selector(N, R, Q):
    s = 0.0
    for a in range(Q + 1, N):
        for b in range(2, N):
            if a * b >= N:
                break
            s += mu(a) * nu(N - a * b, R) * log(b)
    return s


def transformed_high_a_selector(N, R, Q):
    s = 0.0
    for b in range(2, N):
        for d in range(1, N):
            for m in range(2, N):
                if d * m <= Q or b * d * m >= N:
                    continue
                s += -log(b) * mu(d) * nu(N - b * d * m, R)
    return s


def check_common_coordinate():
    cases = 0
    for N in [90, 120, 154]:
        for R in [5, 7, 11]:
            a = original_high_a_selector(N, R, Q=8)
            b = transformed_high_a_selector(N, R, Q=8)
            assert abs(a-b) < 1e-9, ("common coordinate", N,R,a,b)
            cases += 1
    return cases


def direct_fixed_m(N, R, Q, Qstar, m):
    s = 0.0
    for b in range(2, N + 1):
        for d in range(1, N + 1):
            if d * m <= Q or b * d <= Qstar or b * d * m >= N:
                continue
            y = N - b * d * m
            s += -log(b) * mu(d) * nu(y, R)
    return s


def grouped_fixed_m(N, R, Q, Qstar, m):
    s = 0.0
    for n in range(1, N // m + 1):
        if n <= Qstar or m * n >= N:
            continue
        G = 0.0
        for d in divisors(n):
            b = n // d
            if b < 2 or d * m <= Q:
                continue
            G += mu(d) * log(b)
        s += -G * nu(N - m * n, R)
    return s


def check_grouping():
    cases = 0
    for N in [120, 154, 200, 222]:
        for R in [5, 7, 11]:
            for m in [2, 3, 4, 5]:
                a = direct_fixed_m(N, R, Q=8, Qstar=10, m=m)
                b = grouped_fixed_m(N, R, Q=8, Qstar=10, m=m)
                assert abs(a-b) < 1e-9, ("grouping", N,R,m,a,b)
                cases += 1
    return cases


if __name__ == "__main__":
    n0 = check_common_coordinate()
    n1 = check_selector_identities()
    n2 = check_m2_identity()
    n3 = check_grouping()
    print(f"PASS common-coordinate proper-divisor transform: {n0} cases")
    print(f"PASS selector/c_R identities: {n1} checks")
    print(f"PASS m=2 selector reduction: {n2} checks")
    print(f"PASS complementary b/d grouping: {n3} cases")
