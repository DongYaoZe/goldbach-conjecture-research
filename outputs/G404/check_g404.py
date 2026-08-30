from collections import defaultdict
from fractions import Fraction as F
from math import gcd


def mobius(n: int) -> int:
    x = n
    mu = 1
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            mu = -mu
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        mu = -mu
    return mu


def kappa(n: int) -> int:
    return sum(mobius(d) * mobius(n // d) for d in range(1, n + 1) if n % d == 0)


# 1. Exact algebra check for absorbing r into one Heath--Brown Type-II factor.
# Compare coefficient dictionaries by reciprocal phase residue, so no floating-point
# exponential evaluation is involved.
for q in (17, 19, 23, 29):
    for A in (1, 2, 5):
        if gcd(A, q) != 1:
            continue
        Rs = range(2, 8)
        Ms = range(3, 9)
        Ns = range(5, 12)
        a_m = {m: (-1) ** m * (m % 3 + 1) for m in Ms}
        b_n = {n: (-1) ** (n + 1) * (n % 2 + 1) for n in Ns}

        left = defaultdict(int)
        for r in Rs:
            kr = kappa(r)
            if kr == 0:
                continue
            for m in Ms:
                for n in Ns:
                    if gcd(r * m * n, q) != 1:
                        continue
                    phase = A * pow(r * m * n, -1, q) % q
                    left[phase] += kr * a_m[m] * b_n[n]

        c_u = defaultdict(int)
        for r in Rs:
            kr = kappa(r)
            if kr == 0:
                continue
            for m in Ms:
                c_u[r * m] += kr * a_m[m]

        right = defaultdict(int)
        for u, cu in c_u.items():
            for n in Ns:
                if gcd(u * n, q) != 1:
                    continue
                phase = A * pow(u * n, -1, q) % q
                right[phase] += cu * b_n[n]

        assert dict(left) == dict(right)


# 2. Exact landmark values for the four Baker-energy terms at the limiting
# collar boundary beta -> 13/24.
beta_star = F(13, 24)
assert F(9, 16) + F(3, 4) * beta_star == F(31, 32)
assert F(7, 16) + beta_star == F(47, 48)
assert F(1, 2) + F(3, 4) * beta_star + F(1, 6) * F(1, 2) == F(95, 96)
assert F(1, 2) + beta_star - F(1, 8) * F(11, 24) == F(63, 64)


# 3. Uniform residual-gain envelope.
sigma = F(11, 48)
assert 1 - sigma == F(37, 48)
assert sigma > F(1, 24)

# The four monomial comparisons against Q P^(11/12) R^(37/48) reduce to:
# beta + 7 tau >= 3,
# R^(-1/48) <= 1,
# 13 tau >= 11 beta,
# 11 beta - 7 tau <= 3.
# Verify them exactly on the full collar using endpoint monotonicity identities.
# tau >= 1-beta and beta <= 13/24 imply each of the following margins.
assert 4 - 6 * beta_star > 0                # beta+7(1-beta)-3
assert 13 - 24 * beta_star == 0             # 13(1-beta)-11 beta
assert 10 - 18 * beta_star > 0              # 3-11 beta+7(1-beta)


# 4. Rational hostile scan over the open collar, including internal HB factor eta.
mins = []
for den in range(200, 401):
    for num in range(1, den):
        beta = F(num, den)
        if not (F(7, 13) < beta < F(13, 24)):
            continue
        tau_lo = 1 - beta
        tau_hi = 12 * beta - 6
        for k in range(18):
            tau = tau_lo + (tau_hi - tau_lo) * F(k, 17)
            rho = beta - tau
            assert rho > 0

            req = (12 * beta - 6 - tau) / (12 * rho)
            assert req < F(1, 24)

            # Type-I terms and prime-power error.
            E_I1 = F(11, 20) + beta - tau / 5
            E_I2 = F(9, 16) + beta - tau / 4
            E_pp = F(1, 2) + beta - tau / 2
            assert E_I1 < 1
            assert E_I2 < 1
            assert E_pp < 1

            for j in range(18):
                eta = tau / 2 + (F(2, 3) * tau - tau / 2) * F(j, 17)
                E_A = F(9, 16) + F(3, 4) * beta
                E_B = F(1, 2) + F(3, 4) * beta + eta / 4
                E_C = F(1, 2) + beta - eta / 4
                E_D = F(7, 16) + beta
                E_star = F(1, 2) + F(37, 48) * beta + F(7, 48) * tau
                B2 = F(1, 2) + beta - tau / 12
                assert E_star == B2 - sigma * rho
                for E in (E_A, E_B, E_C, E_D):
                    assert E < 1
                    assert E <= E_star
                    mins.append(((B2 - E) / rho, beta, tau, eta, E))

m = min(mins, key=lambda x: x[0])
print("exact absorption identity: PASS")
print("sampled minimum effective sigma:", m[0], float(m[0]))
print("uniform certified sigma:", sigma, float(sigma))
print("G396 required limiting sigma:", F(1, 24), float(F(1, 24)))
print("limiting energy landmarks: 31/32, 95/96, 63/64, 47/48")
print("G404 checks passed")
