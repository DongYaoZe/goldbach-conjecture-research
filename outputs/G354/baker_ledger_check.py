from fractions import Fraction as F
from math import gcd


def mobius(n):
    if n == 1:
        return 1
    x = n
    s = 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            s += 1
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        s += 1
    return -1 if s % 2 else 1


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def kappa(n):
    return sum(mobius(d) * mobius(n // d) for d in divisors(n))


def prime_divisors(n):
    out = []
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            out.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        out.append(x)
    return out


def is_prime(n):
    if n < 2:
        return False
    p = 2
    while p * p <= n:
        if n % p == 0:
            return False
        p += 1
    return True


# 1. Cube-free/squarefree prime-peel identity.
checked_u = 0
for u in range(2, 500):
    ps = prime_divisors(u)
    if not ps:
        continue
    if any(u % (p * p) == 0 for p in ps):
        continue  # prime-peel identity is for squarefree u
    lhs_num = kappa(u)
    # Avoid floating logs: the identity is coefficientwise because
    # kappa(u/p) = -kappa(u)/2 for each p|u.
    for p in ps:
        assert 2 * kappa(u // p) == -lhs_num
    checked_u += 1

# 2. Exact phase descent e_{a0}(K pbar) = e_q((K/d) pbar), q=a0/d.
phase_cases = 0
for a0 in range(2, 90):
    for K in range(1, 2 * a0 + 1):
        d = gcd(K, a0)
        q = a0 // d
        K1 = K // d
        assert gcd(K1, q) == 1
        for p in range(2, 50):
            if not is_prime(p) or gcd(p, a0) != 1:
                continue
            inv_a0 = pow(p, -1, a0)
            inv_q = 0 if q == 1 else pow(p, -1, q)
            lhs = F((K * inv_a0) % a0, a0)
            rhs = F(0, 1) if q == 1 else F((K1 * inv_q) % q, q)
            diff = lhs - rhs
            assert diff.denominator == 1
            phase_cases += 1

# 3. Independent exponent algebra, including primitive descent scale sigma.
a = F(7, 13)
b = F(15, 26)
delta = F(1, 37)
eta = F(1, 41)
nu = F(1, 43)
rho = F(1, 47)
sigma = F(1, 53)
tau = b - delta - eta - 2 * nu - rho
Q = a - delta - sigma

E1_direct = nu + rho + F(11, 10) * Q + F(4, 5) * tau
E1_formula = (F(11, 10) * a + F(4, 5) * b - F(19, 10) * delta
              - F(4, 5) * eta - F(3, 5) * nu + F(1, 5) * rho
              - F(11, 10) * sigma)
assert E1_direct == E1_formula

E2_direct = nu + rho + Q + F(11, 12) * tau
E2_formula = (a + F(11, 12) * b - F(23, 12) * delta
              - F(11, 12) * eta - F(5, 6) * nu + F(1, 12) * rho
              - sigma)
assert E2_direct == E2_formula

# Optimize at the largest Baker prime scale P~Q, so tau=Q.
rho_opt = b - delta - eta - 2 * nu - Q
E1_opt = E1_formula.subs if False else (nu + rho_opt + F(19, 10) * Q)
E2_opt = nu + rho_opt + F(23, 12) * Q
E1_opt_formula = (b + F(9, 10) * a - F(19, 10) * delta
                  - eta - nu - F(9, 10) * sigma)
E2_opt_formula = (b + F(11, 12) * a - F(23, 12) * delta
                  - eta - nu - F(11, 12) * sigma)
assert E1_opt == E1_opt_formula
assert E2_opt == E2_opt_formula

# 4. Square-root primitive boundary.
a0 = F(1, 2)
beta_E1 = 1 - F(9, 10) * a0
beta_E2 = 1 - F(11, 12) * a0
assert beta_E1 == F(11, 20)
assert beta_E2 == F(13, 24)
assert beta_E2 < beta_E1

print(f"squarefree prime-peel checks: {checked_u}")
print(f"exact primitive-phase descent cases: {phase_cases}")
print("generic descended E_B1 algebra: PASS")
print("generic descended E_B2 algebra: PASS")
print("optimized P~Q exponents: PASS")
print(f"alpha=1/2 thresholds: E1 beta<{beta_E1}, E2 beta<{beta_E2}")
print("binding boundary = 13/24; positive descent sigma improves both optimized exponents")
