import cmath
import math


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % d for d in range(2, int(x ** 0.5) + 1)):
            out.append(x)
    return out


def primitive_root(p):
    phi = p - 1
    fac = []
    t = phi
    d = 2
    while d * d <= t:
        if t % d == 0:
            fac.append(d)
            while t % d == 0:
                t //= d
        d += 1
    if t > 1:
        fac.append(t)
    for g in range(2, p):
        if all(pow(g, phi // r, p) != 1 for r in fac):
            return g
    raise RuntimeError('no primitive root')


def char_table(p, k):
    g = primitive_root(p)
    tab = {1: 1 + 0j}
    x = 1
    zeta = cmath.exp(2j * math.pi * k / (p - 1))
    val = 1 + 0j
    for _ in range(p - 1):
        tab[x] = val
        x = (x * g) % p
        val *= zeta
    return tab


def e_mod(a, m):
    return cmath.exp(2j * math.pi * (a % m) / m)


def gauss_conj_char(p, tab):
    # tau(conj chi) = sum_u conj(chi(u)) e_p(u)
    return sum(tab[u].conjugate() * e_mod(u, p) for u in range(1, p))


def K(p, N, x):
    return e_mod(-N * x, p) + 1 / (p - 1)


def crt_pair(xp, xq, p, q):
    # u = xp mod p, xq mod q
    return (xp + p * (((xq - xp) * pow(p, -1, q)) % q)) % (p * q)


def ramanujan_direct(d, m):
    return sum(e_mod(a * m, d) for a in range(d) if math.gcd(a, d) == 1)


# 1. Exact one-modulus nonprincipal Gauss/root-number reassembly.
char_cases = 0
max_char_err = 0.0
for p in [5, 7, 11, 13, 17, 19]:
    for N in [1, 2, 3, 5, 8]:
        if N % p == 0:
            continue
        tabs = [char_table(p, k) for k in range(p - 1)]
        taus = [gauss_conj_char(p, tab) for tab in tabs]
        for x in range(1, p):
            lhs = sum(taus[k] * tabs[k][(-N * x) % p] for k in range(1, p - 1)) / (p - 1)
            rhs = K(p, N, x)
            err = abs(lhs - rhs)
            max_char_err = max(max_char_err, err)
            assert err < 2e-10, (p, N, x, lhs, rhs, err)
            char_cases += 1
print('one-modulus Gauss/root-number cases', char_cases, 'maxerr', f'{max_char_err:.3e}')

# 2. Distinct-modulus CRT additive and full centered-kernel identities.
crt_cases = 0
max_crt_err = 0.0
ps = [5, 7, 11, 13, 17]
for i, p in enumerate(ps):
    for q in ps[i + 1:]:
        c = p * q
        for N in [1, 2, 3, 4]:
            if math.gcd(N, c) != 1:
                continue
            for xp in range(1, p):
                for xq in range(1, q):
                    u = crt_pair(xp, xq, p, q)
                    lhs_add = e_mod(-N * xp, p) * e_mod(N * xq, q)
                    rhs_add = e_mod(N * (p - q) * u, c)
                    err = abs(lhs_add - rhs_add)
                    max_crt_err = max(max_crt_err, err)
                    assert err < 2e-10, (p, q, N, xp, xq, err)

                    lhs_full = K(p, N, xp) * K(q, N, xq).conjugate()
                    rhs_full = (
                        rhs_add
                        + e_mod(-N * u, p) / (q - 1)
                        + e_mod(N * u, q) / (p - 1)
                        + 1 / ((p - 1) * (q - 1))
                    )
                    err2 = abs(lhs_full - rhs_full)
                    max_crt_err = max(max_crt_err, err2)
                    assert err2 < 2e-10, (p, q, N, xp, xq, err2)
                    crt_cases += 1
print('distinct-modulus CRT kernel cases', crt_cases, 'maxerr', f'{max_crt_err:.3e}')

# 3. Complete additive-additive CRT term is a Ramanujan sum.
ram_cases = 0
max_ram_err = 0.0
for i, p in enumerate(ps):
    for q in ps[i + 1:]:
        c = p * q
        for N in [1, 2, 3, 4]:
            if math.gcd(N, c) != 1:
                continue
            lhs = sum(e_mod(N * (p - q) * u, c) for u in range(c) if math.gcd(u, c) == 1)
            rhs = ramanujan_direct(c, N * (p - q))
            err = abs(lhs - rhs)
            max_ram_err = max(max_ram_err, err)
            assert err < 2e-10
            ram_cases += 1
print('complete CRT/Ramanujan cases', ram_cases, 'maxerr', f'{max_ram_err:.3e}')

# 4. Low Ramanujan modes are coherent in the hard prime: c_d(c0*n)=c_d(c0) if (d,n)=1.
coh_cases = 0
max_coh_err = 0.0
for d in range(2, 30):
    for c0 in range(-7, 8):
        if c0 == 0:
            continue
        for n in primes_upto(43):
            if math.gcd(d, n) != 1:
                continue
            lhs = ramanujan_direct(d, c0 * n)
            rhs = ramanujan_direct(d, c0)
            # NOTE: this equality is not true for arbitrary d merely from (d,n)=1;
            # multiplication by n permutes unit additive frequencies only after changing the summation variable.
            # For Ramanujan sums c_d(m) depends on gcd(d,m), so gcd(d,c0*n)=gcd(d,c0).
            err = abs(lhs - rhs)
            max_coh_err = max(max_coh_err, err)
            assert err < 2e-10, (d, c0, n, lhs, rhs, err)
            coh_cases += 1
print('low-mode coherence cases', coh_cases, 'maxerr', f'{max_coh_err:.3e}')

# 5. Scale calibration only: product of two P-sized moduli has square root P in exponent language.
for beta_num in range(9 * 24 + 1, 14 * 24):
    beta = beta_num / (16 * 24)  # harmless dense rational-like scan in U1 vicinity
    # exponent(c)=2 beta, exponent(sqrt(c))=beta
    assert abs((2 * beta) / 2 - beta) < 1e-15
print('critical-scale identity sqrt(P^2)=P: PASS')

print('ALL G726 CHECKS PASS')
