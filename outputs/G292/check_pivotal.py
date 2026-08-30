from math import log, isqrt


def factor(n):
    out = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            out.append((p, a))
        p += 1
    if x > 1:
        out.append((x, 1))
    return out


def mobius(n):
    m = 1
    for _, a in factor(n):
        if a >= 2:
            return 0
        m = -m
    return m


def von_mangoldt(n):
    if n <= 1:
        return 0.0
    fs = factor(n)
    if len(fs) == 1:
        return log(fs[0][0])
    return 0.0


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        base = list(ds)
        pp = 1
        for _ in range(a):
            pp *= p
            ds += [d * pp for d in base]
    return sorted(ds)


def is_prime(n):
    return n >= 2 and len(factor(n)) == 1 and factor(n)[0][1] == 1


def small_part(n, R):
    u = 1
    for p, a in factor(n):
        if p <= R:
            u *= p ** a
    return u


def small_rad(n, R):
    s = 1
    for p, _ in factor(n):
        if p <= R:
            s *= p
    return s


def Pplus(n):
    return 1 if n == 1 else max(p for p, _ in factor(n))


def cR(q, R):
    if Pplus(q) > R:
        return 0
    return sum(mobius(s) for s in divisors(q) if s <= R)


def D_direct(n, R):
    return sum(cR(q, R) * mobius(n // q) * log(q)
               for q in divisors(n) if q > 1)


def D_route123_formula(n, R):
    u = small_part(n, R)
    v = n // u
    return mobius(v) * (
        mobius(u) * (log(u) if u <= R else 0.0)
        + sum(mobius(s) * von_mangoldt(u // s)
              for s in divisors(u) if s <= R)
    )


def D_pivotal(n, R):
    total = 0.0
    for p in [p for p in range(2, R + 1) if is_prime(p)]:
        # a is the exact p-adic exponent in n, hence w=n/p^a is p-free.
        a = 0
        x = n
        while x % p == 0:
            x //= p
            a += 1
        if a == 0:
            continue
        w = x
        if mobius(w) == 0 or w % p == 0:
            continue
        s = small_rad(w, R)
        if R / p < s <= R:
            total += mobius(w) * log(p)
    return total


def alpha_R(q, R):
    """Smooth pivotal coefficient in D_R = alpha_R * (mu*rho_R)."""
    total = 0.0
    for p in [p for p in range(2, R + 1) if is_prime(p)]:
        a = 0
        x = q
        while x % p == 0:
            x //= p
            a += 1
        if a == 0:
            continue
        t = x
        if mobius(t) == 0 or t % p == 0 or Pplus(t) > R:
            continue
        if R / p < t <= R:
            total += mobius(t) * log(p)
    return total


def beta_R(v, R):
    return mobius(v) if (v == 1 or min(p for p, _ in factor(v)) > R) else 0


def D_alpha_beta(n, R):
    return sum(alpha_R(q, R) * beta_R(n // q, R) for q in divisors(n))


def Lambda_by_mu_log(n):
    return sum(mobius(d) * log(n // d) for d in divisors(n))


def B1_direct(N, R):
    total = 0.0
    for x in range(1, N):
        total += Lambda_by_mu_log(x) * D_direct(N - x, R)
    return total


def B1_pivotal(N, R):
    total = 0.0
    primes = [p for p in range(2, R + 1) if is_prime(p)]
    for p in primes:
        P = p
        while P < N:
            for w in range(1, (N - 1) // P + 1):
                if mobius(w) == 0 or w % p == 0:
                    continue
                s = small_rad(w, R)
                if R / p < s <= R:
                    total += log(p) * mobius(w) * von_mangoldt(N - P * w)
            P *= p
    return total


def main():
    for R in [5, 7, 10, 15, 20]:
        for n in range(1, 400):
            a = D_direct(n, R)
            b = D_route123_formula(n, R)
            c = D_pivotal(n, R)
            d = D_alpha_beta(n, R)
            if max(abs(a-b), abs(a-c), abs(a-d)) > 1e-10:
                raise AssertionError((R, n, a, b, c, d, factor(n)))
        print(f"D identities OK for R={R}, n<400")

    for R in [5, 7, 10]:
        for N in range(20, 101, 2):
            a = B1_direct(N, R)
            b = B1_pivotal(N, R)
            if abs(a-b) > 1e-9:
                raise AssertionError((R, N, a, b))
        print(f"B1 pivotal reassembly OK for R={R}, even N<=100")


if __name__ == '__main__':
    main()
