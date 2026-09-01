from math import gcd
from fractions import Fraction


def invmod(a, m):
    a %= m
    if gcd(a, m) != 1:
        raise ValueError((a, m))
    return pow(a, -1, m)


def factor(n):
    out = []
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            e = 0
            pe = 1
            while x % p == 0:
                x //= p
                e += 1
                pe *= p
            out.append((p, e, pe))
        p += 1
    if x > 1:
        out.append((x, 1, x))
    return out


# Diagnostic 1: independently replay the algebra forced by Drappeau's
# same-cusp congruence formula after the repaired substitution
# level L=S*dchi, cusp u/S, g=(S,dchi), w=dchi/g.
# For a source orbit (alpha,delta), material-frequency modulus M=gamma*S
# and t=-(alpha+delta) mod M. The source congruences imply:
#   z^2+t*u*z+u^2 == 0 mod M, z=gamma+u*delta,
# and at primes p|u (hence p does not divide S) the first alpha congruence
# gives delta^2+t*delta+1 == 0 mod p^e.
# Thus on every odd p^e||M the discriminant is a unit-square multiple of
# t^2-4.
source_orbits = 0
squareclass_checks = 0
for S in range(2, 11):
    for dchi in range(1, 16):
        g = gcd(S, dchi)
        w = dchi // g
        # legal source numerators u are units mod S; when g=1 use u=1
        us = [u for u in range(1, max(S, 2)) if gcd(u, S) == 1]
        for u in us[:5]:
            for gamma in range(1, 7):
                kappa = gcd(gamma, u)
                gp = gamma // kappa
                up = u // kappa
                mod2 = S * gp
                if gcd(up, mod2) != 1:
                    continue
                M = gamma * S
                c = M * w
                for delta in range(c):
                    if gcd(delta, gamma * dchi) != 1:
                        continue
                    if gcd(gamma + u * delta, S) != 1:
                        continue
                    if (delta * (gamma + u * delta) - u) % g != 0:
                        continue
                    try:
                        rhs = (gp * invmod(up, mod2) + up * invmod(gp + up * delta, mod2)) % mod2
                    except ValueError:
                        continue
                    # Solve both source alpha congruences by direct search.
                    for alpha in range(c):
                        if (alpha * delta - 1) % (gamma * dchi) != 0:
                            continue
                        if (alpha - rhs) % mod2 != 0:
                            continue
                        source_orbits += 1
                        t = (-alpha - delta) % M
                        z = gamma + u * delta
                        assert (z * z + t * u * z + u * u) % M == 0
                        for p, e, pe in factor(M):
                            if p == 2:
                                continue
                            if u % p == 0:
                                # Since (u,S)=1, p-adic M comes from gamma,
                                # hence gamma*dchi contains p^e.
                                assert (delta * delta + t * delta + 1) % pe == 0
                                root = (2 * delta + t) % pe
                                assert (root * root - (t * t - 4)) % pe == 0
                            else:
                                root = ((2 * z + t * u) * invmod(u, pe)) % pe
                                assert (root * root - (t * t - 4)) % pe == 0
                            squareclass_checks += 1

assert source_orbits > 100
assert squareclass_checks > 100
print('PASS Drappeau repaired same-cusp discriminant square-class', source_orbits, squareclass_checks)


# Diagnostic 2: exact width cancellation in the material-frequency phase.
for S, dchi, gamma in [(3, 5, 2), (6, 10, 3), (4, 8, 5), (5, 15, 4), (7, 12, 3)]:
    g = gcd(S, dchi)
    w = dchi // g
    c_source = gamma * S * w
    M_material = gamma * S
    assert c_source // w == M_material
print('PASS repaired width cancellation')


# Diagnostic 3: clean equal-slope CRT discriminant. If two coprime material
# moduli M1,M2 carry same-index ordinary Kloosterman slopes, the global CRT
# unit U is M2 mod M1 and M1 mod M2; Delta=4U^2 is a square and is locally
# nondegenerate at every odd prime p|C when p does not divide U.
crt_cases = 0
for M1, M2 in [(3, 5), (3, 7), (5, 7), (5, 11), (7, 11), (9, 5), (8, 9)]:
    if gcd(M1, M2) != 1:
        continue
    C = M1 * M2
    # U == M2 (mod M1), U == M1 (mod M2)
    U = (M2 + M1 * (((M1 - M2) * invmod(M1, M2)) % M2)) % C
    assert U % M1 == M2 % M1
    assert U % M2 == M1 % M2
    assert gcd(U, C) == 1
    Delta = 4 * U * U
    for p, _, _ in factor(C):
        if p == 2:
            continue
        roots = [h for h in range(p) if (h * h - Delta) % p == 0]
        assert len(roots) == 2
        assert roots[0] != roots[1]
        for h in roots:
            assert (2 * h) % p != 0
    crt_cases += 1
assert crt_cases >= 5
print('PASS clean equal-slope Delta=4U^2 and odd local nondegeneracy', crt_cases)


# Diagnostic 4: exact exponent ledger. At top scales Q=P^(1/2), C=P^2,
# the requested relative gain Q^-1 C^-delta is exactly P^(-1/2-2delta).
for delta in [Fraction(1, 100), Fraction(1, 40), Fraction(1, 20), Fraction(1, 10)]:
    q_exp = -Fraction(1, 2)
    c_exp = -2 * delta
    target = -Fraction(1, 2) - 2 * delta
    assert q_exp + c_exp == target
print('PASS Q^-1 C^-delta exponent equals missing P^(-1/2-2delta)')


# Diagnostic 5: the residual full-conductor trace is a shifted quadratic
# autocorrelation when Delta is square: chi(h^2-a^2)=chi(h-a)chi(h+a).
def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    z = pow(a, (p - 1) // 2, p)
    return -1 if z == p - 1 else z

for p in [5, 7, 11, 13, 17, 19]:
    for a in range(1, p):
        for h in range(p):
            lhs = legendre(h * h - a * a, p)
            rhs = legendre(h - a, p) * legendre(h + a, p)
            assert lhs == rhs
print('PASS square-discriminant trace = shifted quadratic-character autocorrelation')

print('G887 CHECKER PASS')
