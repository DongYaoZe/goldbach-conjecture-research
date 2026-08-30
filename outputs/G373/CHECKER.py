from math import prod


def factor(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return sorted(ds)


def smooth(n, R):
    return all(p <= R for p in factor(n))


def rough(n, R):
    return all(p > R for p in factor(n))


def cR(q, R):
    if not smooth(q, R):
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def direct_c_log_coeff(q, R):
    """Integer coefficients of log p in c_R(q) log q."""
    c = cR(q, R)
    return {p: c * e for p, e in factor(q).items() if c * e}


def pivotal_c_log_coeff(q, R):
    """Coefficients from sum_{p^e v h=q} log p mu(v), h R-smooth."""
    out = {}
    fq = factor(q)
    for p, ep in fq.items():
        if p > R:
            continue
        for e in range(1, ep + 1):
            pe = p**e
            if q % pe:
                continue
            rem = q // pe
            for v in divisors(rem):
                if not (R / p < v <= R):
                    continue
                if v % p == 0 or mu(v) == 0:
                    continue
                h = rem // v
                if smooth(h, R):
                    out[p] = out.get(p, 0) + mu(v)
    return {p: a for p, a in out.items() if a}


def direct_D_coeff(y, R):
    out = {}
    for q in divisors(y):
        c = cR(q, R)
        m = mu(y // q)
        if not c or not m:
            continue
        for p, e in factor(q).items():
            out[p] = out.get(p, 0) + c * m * e
    return {p: a for p, a in out.items() if a}


def pivotal_D_coeff(y, R):
    """Coefficients from p^e v z=y with z R-rough."""
    out = {}
    fy = factor(y)
    for p, ep in fy.items():
        if p > R:
            continue
        pe = p**ep  # full p-adic valuation in the pivotal factor
        rem = y // pe
        for v in divisors(rem):
            if not (R / p < v <= R):
                continue
            if v % p == 0 or mu(v) == 0:
                continue
            z = rem // v
            if rough(z, R) and mu(z) != 0:
                out[p] = out.get(p, 0) + mu(v) * mu(z)
    return {p: a for p, a in out.items() if a}


def check_reparam(N, R):
    """Check the d|m rough sign/equation reparametrization term-by-term.

    We ignore the Route127 projector here; its only role is an interval cutoff in v.
    Each original tuple maps to m=d*r, d|N, k=N/d-p^e*v*h*r,
    with mu(d)mu(m)=mu(r).
    """
    for d in range(1, N + 1):
        if mu(d) == 0:
            continue
        for m in range(1, N + 1):
            if mu(m) == 0 or not rough(m, R) or m % d:
                continue
            r = m // d
            if not rough(d, R) or mu(r) == 0 or __import__('math').gcd(d, r) != 1:
                return False, ('structure', N, R, d, m, r)
            if mu(d) * mu(m) != mu(r):
                return False, ('sign', N, R, d, m, r)
            # Equation equivalence is symbolic once q=p^e*v*h:
            # dk+q*m=N  <=> d(k+q*r)=N.
            for q in range(1, min(N, 100)):
                rem = N - q * m
                if rem <= 0 or rem % d:
                    continue
                k = rem // d
                if d * k + q * m != N:
                    return False, ('equation-left', N, R, d, m, q, k)
                if N % d or k != N // d - q * r:
                    return False, ('equation-right', N, R, d, m, q, k)
    return True, None


def main():
    for R in (3, 5, 7, 10, 12, 17):
        for q in range(1, 1500):
            a = direct_c_log_coeff(q, R)
            b = pivotal_c_log_coeff(q, R)
            assert a == b, ('c_log', R, q, a, b)
        for y in range(1, 1500):
            a = direct_D_coeff(y, R)
            b = pivotal_D_coeff(y, R)
            assert a == b, ('D', R, y, a, b)
        for N in range(20, 90, 2):
            ok, info = check_reparam(N, R)
            assert ok, info
        print(f'R={R}: c_R log identity, D_R pivotal identity, and d|m reparametrization PASS')
    print('ALL CHECKS PASS')


if __name__ == '__main__':
    main()
