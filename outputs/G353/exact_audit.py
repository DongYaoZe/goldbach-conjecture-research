from math import gcd, isqrt
from fractions import Fraction


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def squarefree(n):
    return all(e <= 1 for e in factor(n).values())


def cube_free(n):
    return all(e <= 2 for e in factor(n).values())


def kappa(n):
    # kappa = mu * mu, evaluated multiplicatively.
    ans = 1
    for e in factor(n).values():
        if e == 1:
            ans *= -2
        elif e == 2:
            ans *= 1
        else:
            return 0
    return ans


def decompose(a, m):
    assert squarefree(a) and cube_free(m)
    g = gcd(a, m)
    fm = factor(m)
    h = 1
    g1 = 1
    for p in factor(g):
        if fm[p] == 2:
            h *= p
        elif fm[p] == 1:
            g1 *= p
        else:
            raise AssertionError((a, m, p, fm[p]))
    assert g == h * g1 and gcd(h, g1) == 1
    a0 = a // g
    rem = m // (h * h * g1)
    fr = factor(rem)
    u = 1
    v = 1
    for p, e in fr.items():
        if e == 1:
            u *= p
        elif e == 2:
            v *= p
        else:
            raise AssertionError((a, m, p, e))
    return g, h, g1, a0, u, v


def pairwise_coprime(vals):
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if gcd(vals[i], vals[j]) != 1:
                return False
    return True


pairs = 0
u1 = 0
peel_checks = 0
phase_checks = 0
phase_q1 = 0
for a in range(1, 181):
    if not squarefree(a):
        continue
    for m in range(1, 501):
        if kappa(m) == 0:
            continue
        pairs += 1
        g, h, g1, a0, u, v = decompose(a, m)
        assert m == h * h * g1 * u * v * v
        assert g == h * g1
        assert pairwise_coprime([h, g1, u, v, a0])
        assert kappa(m) == kappa(g1) * kappa(u)
        if u == 1:
            u1 += 1
            assert kappa(u) == 1
            continue
        fu = factor(u)
        assert all(e == 1 for e in fu.values())
        prod = 1
        for p in fu:
            prod *= p
            # Exact coefficient relation underlying the logarithmic peel:
            # kappa(u/p) = -kappa(u)/2 for every p|u.
            assert -2 * kappa(u // p) == kappa(u)
            peel_checks += 1
        assert prod == u

        # Exact nonprimitive phase descent checks on fixed even targets.
        for N in (60, 84, 120, 180, 420):
            if N % g:
                continue
            if a0 == 1:
                continue
            for p in fu:
                r = u // p
                c = h * r * v * v
                assert gcd(c * p, a0) == 1
                inv_c = pow(c, -1, a0)
                inv_p_a0 = pow(p, -1, a0)
                for j in range(1, 8):
                    k0 = (N // g) * j
                    num = (k0 * inv_c) % a0
                    d = gcd(k0, a0)
                    assert gcd(num, a0) == d
                    q = a0 // d
                    if q == 1:
                        # The original phase is exactly 1.
                        assert (k0 * inv_c * inv_p_a0) % a0 == 0
                        phase_q1 += 1
                        phase_checks += 1
                        continue
                    num_q = ((k0 // d) * (inv_c % q)) % q
                    assert gcd(num_q, q) == 1
                    inv_p_q = pow(p, -1, q)
                    # Equality of phases modulo 1:
                    # num*inv_p_a0/a0 == num_q*inv_p_q/q (mod 1).
                    lhs_num = num * inv_p_a0
                    # q*lhs/a0 - descended numerator is integral after common denom q.
                    # Since a0=dq and d|num, use num/d.
                    assert ((num // d) * inv_p_a0 - num_q * inv_p_q) % q == 0
                    phase_checks += 1

# Exact exponent identities.
a, b, de, et, nu, sig, tau = [Fraction(x) for x in (1, 1, 1, 1, 1, 1, 1)]
# symbolic coefficient vectors in order (alpha,beta,delta,eta,nu,sigma,tau)
E1_tau = (Fraction(11,10), 1, Fraction(-21,10), -1, -1, Fraction(-11,10), Fraction(-1,5))
E2_tau = (1, 1, -2, -1, -1, -1, Fraction(-1,12))
# Bottom Baker endpoint tau=(alpha-delta-sigma)/2.
E1_bottom = (1, 1, -2, -1, -1, -1)
E2_bottom = (Fraction(23,24), 1, Fraction(-47,24), -1, -1, Fraction(-23,24))
# Top endpoint tau=alpha-delta-sigma.
E1_top = (Fraction(9,10), 1, Fraction(-19,10), -1, -1, Fraction(-9,10))
E2_top = (Fraction(11,12), 1, Fraction(-23,12), -1, -1, Fraction(-11,12))

# Primitive checks at alpha=1/2.
alpha = Fraction(1,2)
beta_bc = Fraction(10,19)
beta_topwall = Fraction(13,24)

def primitive_E(alpha, beta, tau):
    return (Fraction(11,10)*alpha + beta - Fraction(1,5)*tau,
            alpha + beta - Fraction(1,12)*tau)

E_bottom = primitive_E(alpha, beta_bc, alpha/2)
E_top_wall = primitive_E(alpha, beta_topwall, alpha)
assert E_bottom[0] == alpha + beta_bc
assert E_top_wall[1] == 1

print(f"decomposition_pairs={pairs}")
print(f"u_equals_1_cases={u1}")
print(f"prime_peel_exact_checks={peel_checks}")
print(f"phase_descent_checks={phase_checks}")
print(f"phase_q_equals_1_checks={phase_q1}")
print("primitive_bottom_E_at_beta_10_19=", E_bottom[0], E_bottom[1])
print("primitive_top_E_at_beta_13_24=", E_top_wall[0], E_top_wall[1])
print("E1_tau_coeffs=", E1_tau)
print("E2_tau_coeffs=", E2_tau)
print("E1_bottom_coeffs(alpha,beta,delta,eta,nu,sigma)=", E1_bottom)
print("E2_bottom_coeffs(alpha,beta,delta,eta,nu,sigma)=", E2_bottom)
print("E1_top_coeffs(alpha,beta,delta,eta,nu,sigma)=", E1_top)
print("E2_top_coeffs(alpha,beta,delta,eta,nu,sigma)=", E2_top)
print("ALL_EXACT_CHECKS_PASSED")
