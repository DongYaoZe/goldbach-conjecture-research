import math


def mobius(n):
    if n == 1:
        return 1
    m = n
    p = 2
    k = 0
    while p * p <= m:
        if m % p == 0:
            m //= p
            k += 1
            if m % p == 0:
                return 0
            while m % p == 0:
                m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        k += 1
    return -1 if k % 2 else 1


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def rad(n):
    r = 1
    for p in range(2, n + 1):
        if n % p == 0 and all(p % q for q in range(2, int(math.sqrt(p)) + 1)):
            r *= p
    return r


def small_rad(n, R):
    r = 1
    for p in range(2, R + 1):
        if n % p == 0 and all(p % q for q in range(2, int(math.sqrt(p)) + 1)):
            r *= p
    return r


def omega(n):
    return sum(1 for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, int(math.sqrt(p)) + 1)))


def logf(n):
    return 0.0 if n == 1 else math.log(n)


def conv_at(n, f, g):
    return sum(f(d) * g(n // d) for d in divisors(n))


def lam(n):
    return conv_at(n, mobius, logf)


def mu_le(R):
    return lambda n: mobius(n) if n <= R else 0


def mu_gt(R):
    return lambda n: mobius(n) if n > R else 0


def G(S):
    return lambda n: S if n == 1 else math.log(n)


def q_direct(n, R):
    return conv_at(n, mu_gt(R), logf)


def qg_direct(n, R, S):
    return conv_at(n, mu_gt(R), G(S))


def additive(N, f, g):
    return sum(f(x) * g(N - x) for x in range(1, N))


def one_toggle_joint(y, R, S, p):
    H = y // p
    cross = 0.0
    tail = 0.0
    for m in divisors(H):
        if mobius(m) == 0:
            continue
        if m <= R < p * m:
            cross += mobius(m) * math.log(y / (p * m))
        if m > R:
            tail += mobius(m)
    return -cross + math.log(p) * tail - S * mobius(H)


def prime_divisors(n):
    return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, int(math.sqrt(p)) + 1))]


def main():
    tol = 1e-9
    checked = 0
    zero_class = 0
    toggle_checked = 0
    for R in range(2, 13):
        for S in (0.7, 2.3, 5.1):
            muL = mu_le(R)
            muH = mu_gt(R)
            g = G(S)
            A = lambda n, muL=muL: conv_at(n, muL, logf)
            B = lambda n, muL=muL, g=g: conv_at(n, muL, g)
            Q = lambda n, R=R: q_direct(n, R)
            QG = lambda n, R=R, S=S: qg_direct(n, R, S)
            total2 = lambda n, S=S: lam(n) + S * mobius(n)

            for n in range(2, 100):
                lhs = QG(n)
                rhs = Q(n) + (S * mobius(n) if n > R else 0.0)
                if abs(lhs - rhs) > tol:
                    raise AssertionError(("QG split", R, S, n, lhs, rhs))
                if abs(Q(n) - (lam(n) - A(n))) > tol:
                    raise AssertionError(("Q identity", R, n))
                if abs(QG(n) - (total2(n) - B(n))) > tol:
                    raise AssertionError(("QG completion", R, S, n))

                sr = small_rad(n, R)
                if mobius(n) != 0 and sr <= R and omega(sr) >= 2:
                    zero_class += 1
                    if abs(Q(n)) > tol:
                        raise AssertionError(("zero ordinary class", R, n, sr, Q(n)))

                if mobius(n) != 0 and n > R:
                    ps = prime_divisors(n)
                    if ps:
                        p = ps[-1]
                        ot = one_toggle_joint(n, R, S, p)
                        if abs(ot - QG(n)) > tol:
                            raise AssertionError(("one-toggle joint", R, S, n, p, ot, QG(n)))
                        toggle_checked += 1

            for N in range(6, 80):
                H = additive(N, Q, QG)
                T = additive(N, lam, total2)
                Lc = additive(N, lam, B)
                La = additive(N, A, total2)
                Lac = additive(N, A, B)
                rhs = T - Lc - La + Lac
                if abs(H - rhs) > 1e-8:
                    raise AssertionError(("joint completion", R, S, N, H, rhs))
                checked += 1

    print(f"PASS joint completion cases: {checked}")
    print(f"PASS one-toggle joint cases: {toggle_checked}")
    print(f"PASS zero-ordinary centered-only class hits: {zero_class}")


if __name__ == "__main__":
    main()
