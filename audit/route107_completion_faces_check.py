from collections import defaultdict

MAXN = 180


def sieve(n):
    spf = list(range(n + 1))
    primes = []
    mu = [0] * (n + 1)
    mu[1] = 1
    for i in range(2, n + 1):
        if spf[i] == i:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            spf[i * p] = p
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return spf, mu


SPF, MU = sieve(MAXN)


def factor(n):
    out = []
    while n > 1:
        p = SPF[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out.append((p, e))
    return out


def logvec(n):
    v = defaultdict(int)
    for p, e in factor(n):
        v[p] += e
    return dict(v)


def lambda_vec(n):
    fs = factor(n)
    if len(fs) == 1:
        return {fs[0][0]: 1}
    return {}


def divisors(n):
    ds = [1]
    for p, e in factor(n):
        old = list(ds)
        mul = 1
        ext = []
        for _ in range(e):
            mul *= p
            ext.extend(d * mul for d in old)
        ds += ext
    return ds


def add_lin(dst, src, k=1):
    for p, a in src.items():
        dst[p] += k * a
        if dst[p] == 0:
            del dst[p]


def add_quad(dst, u, v, k=1):
    for p, a in u.items():
        for q, b in v.items():
            key = (p, q) if p <= q else (q, p)
            dst[key] += k * a * b
            if dst[key] == 0:
                del dst[key]


def A_vec(n, R):
    # A_R = mu_{<=R} * log
    out = defaultdict(int)
    for d in divisors(n):
        if d <= R:
            add_lin(out, logvec(n // d), MU[d])
    return dict(out)


def Q_vec(n, R):
    out = defaultdict(int)
    for d in divisors(n):
        if d > R:
            add_lin(out, logvec(n // d), MU[d])
    return dict(out)


def conv_quad(N, f, g):
    out = defaultdict(int)
    for x in range(1, N):
        add_quad(out, f(x), g(N - x))
    return dict(out)


def conv_lin_int(N, f, g):
    out = defaultdict(int)
    for x in range(1, N):
        add_lin(out, f(x), g(N - x))
    return dict(out)


def main():
    checks = 0
    for N in range(8, MAXN + 1, 2):
        for R in range(1, min(20, N - 1) + 1):
            lam = lambda n: lambda_vec(n)
            A = lambda n: A_vec(n, R)
            Q = lambda n: Q_vec(n, R)

            # Q = Lambda - A coefficientwise.
            for n in range(1, N):
                rhs = defaultdict(int)
                add_lin(rhs, lam(n), 1)
                add_lin(rhs, A(n), -1)
                assert Q(n) == dict(rhs), (N, R, n, Q(n), dict(rhs))

            # Ordinary completion: Q⊕Q = Λ⊕Λ - 2 Λ⊕A + A⊕A.
            lhs = conv_quad(N, Q, Q)
            rhs = defaultdict(int)
            for x in range(1, N):
                add_quad(rhs, lam(x), lam(N - x), 1)
                add_quad(rhs, lam(x), A(N - x), -1)
                add_quad(rhs, A(x), lam(N - x), -1)
                add_quad(rhs, A(x), A(N - x), 1)
            assert lhs == dict(rhs), (N, R, 'ordinary')

            # Full centered completion: Q⊕mu = Lambda⊕mu - A⊕mu.
            lhs_c = defaultdict(int)
            rhs_c = defaultdict(int)
            trunc = defaultdict(int)
            low_collar = defaultdict(int)
            for x in range(1, N):
                y = N - x
                add_lin(lhs_c, Q(x), MU[y])
                add_lin(rhs_c, lam(x), MU[y])
                add_lin(rhs_c, A(x), -MU[y])
                if y > R:
                    add_lin(trunc, Q(x), MU[y])
                else:
                    add_lin(low_collar, Q(x), MU[y])
            assert dict(lhs_c) == dict(rhs_c), (N, R, 'centered-full')
            chk = defaultdict(int)
            add_lin(chk, trunc, 1)
            add_lin(chk, low_collar, 1)
            assert dict(chk) == dict(lhs_c), (N, R, 'centered-trunc')
            checks += 1
    print(f'route107 completion-face formal checks: PASS ({checks} N,R pairs)')


if __name__ == '__main__':
    main()
