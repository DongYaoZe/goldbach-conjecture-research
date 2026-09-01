import math


def mobius_table(n):
    mu = [0] * (n + 1)
    mu[1] = 1
    lp = [0] * (n + 1)
    primes = []
    for x in range(2, n + 1):
        if lp[x] == 0:
            lp[x] = x
            primes.append(x)
            mu[x] = -1
        for p in primes:
            if p * x > n:
                break
            lp[p * x] = p
            if p == lp[x]:
                mu[p * x] = 0
                break
            mu[p * x] = -mu[x]
    return mu


def lambda_from_mu(n, mu):
    out = [0.0] * (n + 1)
    for m in range(1, n + 1):
        out[m] = -sum(mu[d] * math.log(d) for d in range(1, m + 1) if m % d == 0)
    return out


def incidence_formula(N, d, e):
    g = math.gcd(d, e)
    if N % g:
        return 0
    a, b, M = d // g, e // g, N // g
    assert math.gcd(a, b) == 1
    T = (M - 1) // a
    if T <= 0:
        return 0
    residue = (M * pow(a, -1, b)) % b if b > 1 else 0
    if b == 1:
        return T
    if residue == 0:
        return T // b
    if T < residue:
        return 0
    return 1 + (T - residue) // b


def incidence_bruteforce(N, d, e):
    return sum(1 for n in range(1, N) if n % d == 0 and (N - n) % e == 0)


def check(N):
    mu = mobius_table(N)
    lam = lambda_from_mu(N, mu)
    direct = sum(lam[n] * lam[N - n] for n in range(1, N))
    expanded = 0.0
    for d in range(1, N):
        for e in range(1, N):
            c1 = incidence_formula(N, d, e)
            c2 = incidence_bruteforce(N, d, e)
            assert c1 == c2, (N, d, e, c1, c2)
            expanded += mu[d] * mu[e] * math.log(d) * math.log(e) * c1
    err = abs(direct - expanded)
    assert err < 1e-8 * max(1.0, abs(direct)), (N, direct, expanded, err)
    return direct, expanded, err


if __name__ == '__main__':
    for N in (30, 60, 100, 120):
        direct, expanded, err = check(N)
        print(f'N={N} direct={direct:.12f} expanded={expanded:.12f} abs_error={err:.3e}')
    print('GCD_INCIDENCE_DIAGNOSTIC=PASS')
