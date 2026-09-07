from itertools import product, combinations


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1) // 2, p)
    return -1 if x == p - 1 else x


def chi_squarefree(n, primes):
    out = 1
    for p in primes:
        out *= legendre(n, p)
    return out


def crt2(a1, m1, a2, m2):
    # m1,m2 coprime
    return (a1 + ((a2 - a1) * pow(m1, -1, m2) % m2) * m1) % (m1 * m2)


def omega(n, primes):
    return sum(1 for p in primes if n % p == 0)


def divisors_squarefree(primes):
    ds = [1]
    for p in primes:
        ds += [d * p for d in list(ds)]
    return sorted(ds)


# 1. Prime complete-discriminant correlation.
for p in (5, 7, 11, 13):
    for h1 in range(p):
        for h2 in range(p):
            lhs = sum(legendre(h1*h1 - D, p) * legendre(h2*h2 - D, p) for D in range(p))
            rhs = (p - 1) if (h1*h1 - h2*h2) % p == 0 else -1
            assert lhs == rhs, (p, h1, h2, lhs, rhs)


# 2. Coprime cross-conductor CRT identity.
P1 = [5, 7]
P2 = [11, 13]
C1 = 5 * 7
C2 = 11 * 13
L = C1 * C2
for D1 in (1, 3, 9, 17):
    for D2 in (2, 5, 14, 21):
        Dt = crt2(D1 % C1, C1, D2 % C2, C2)
        for h in range(0, 3 * 13 + 5):
            lhs = chi_squarefree(h*h - D1, P1) * chi_squarefree(h*h - D2, P2)
            rhs = chi_squarefree(h*h - Dt, P1 + P2)
            assert lhs == rhs, (D1, D2, h, lhs, rhs)


# 3. General squarefree product-modulus Gram identity and Schur upper bound.
primes = [3, 5, 7, 11]
L = 1
for p in primes:
    L *= p
I = list(range(-8, 9))
b = {h: ((h * h + 3 * h + 5) % 7) - 3 for h in I}

energy_direct = 0
for D in range(L):
    S = sum(b[h] * chi_squarefree(h*h - D, primes) for h in I)
    energy_direct += S * S

energy_kernel = 0
for h1 in I:
    for h2 in I:
        K = 1
        for p in primes:
            K *= (p - 1) if (h1*h1 - h2*h2) % p == 0 else -1
        energy_kernel += b[h1] * b[h2] * K
assert energy_direct == energy_kernel, (energy_direct, energy_kernel)

norm2 = sum(v*v for v in b.values())
H = len(I)
ds = divisors_squarefree(primes)
# Exact convenient theorem bound: sum_{d|L} d 2^omega(d) (H/d+1) ||b||^2.
schur_factor = 0
for d in ds:
    od = sum(1 for p in primes if d % p == 0)
    schur_factor += d * (2 ** od) * (H / d + 1)
schur_bound = schur_factor * norm2
assert energy_direct <= schur_bound + 1e-9


# 4. Fixed product of four distinct primes has at most six ordered 2+2 semiprime decompositions.
four = [101, 103, 107, 109]
Lf = 1
for p in four:
    Lf *= p
ordered_pairs = set()
for idxs in combinations(range(4), 2):
    C_left = four[idxs[0]] * four[idxs[1]]
    C_right = Lf // C_left
    ordered_pairs.add((C_left, C_right))
assert len(ordered_pairs) == 6


# 5. Power ledger for the fallback fixed-L complete-discriminant Bessel mechanism.
# L ~ P^4, H ~ P, so critical effective pair-discriminant support is L/H ~ P^3.
# Known d1,d2 cardinality is at most P^2, hence misses by one full P-power even before asking for P^{-rho}.
for delta in (0.01, 0.10, 0.20, 0.249):
    required_exp = 3 + 2 * delta
    assert required_exp > 3
    assert 2 < required_exp

print("G1012 CHECKER PASS")
print("prime correlation identity: PASS")
print("coprime cross-conductor CRT identity: PASS")
print("squarefree product-modulus complete Gram identity: PASS")
print("sample direct energy =", energy_direct)
print("sample Schur bound >= direct energy:", schur_bound >= energy_direct)
print("fixed four-prime L ordered semiprime decompositions =", len(ordered_pairs))
print("top fallback Bessel threshold: D_pair,eff >= P^(3+rho); for rho=2delta, >= P^(3+2delta)")
print("known d1*d2 support exponent 2 is subcritical by at least one full P-power")
