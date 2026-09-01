from fractions import Fraction
from itertools import product
from math import gcd


def factor_squarefree(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            n //= p
            assert n % p != 0
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def phi(n):
    out = n
    for p in factor_squarefree(n):
        out = out // p * (p - 1)
    return out


def phi_star_squarefree(n):
    if n == 1:
        return 1
    out = 1
    for p in factor_squarefree(n):
        out *= max(p - 2, 0)
    return out


def divisors_squarefree(n):
    ds = [1]
    for p in factor_squarefree(n):
        ds += [d * p for d in ds]
    return sorted(ds)


# 1. Exact two-delta/common-k reconstruction on a finite affine fibre.
N0 = 17
a0 = 5
q0 = 4
c0 = 2
B0 = 5
assert a0 * B0 - q0 * c0 == N0
for j1, j2 in [(1, 3), (2, 6), (-1, 4)]:
    q1 = q0 + a0 * j1
    q2 = q0 + a0 * j2
    B1 = B0 + c0 * j1
    B2 = B0 + c0 * j2
    Delta = j2 - j1
    assert q2 - q1 == a0 * Delta
    for k in range(-3, 4):
        r0 = c0 + a0 * k
        b1 = B1 + q1 * k
        b2 = B2 + q2 * k
        E1 = a0 * b1 - q1 * r0 - N0
        E2 = a0 * b2 - q2 * r0 - N0
        assert E1 == E2 == 0
        assert b2 - b1 == r0 * Delta
        assert q2 * b1 - q1 * b2 == N0 * Delta

# 2. Character-pair product map count for squarefree moduli.
# Local characters mod p are represented by exponents 0,...,p-2 in the cyclic character group.
q1, q2 = 15, 35
g = gcd(q1, q2)
L = q1 * q2 // g
assert (q1, q2, g, L) == (15, 35, 5, 105)
assert phi(q1) * phi(q2) == phi(g) * phi(L)

primes_L = factor_squarefree(L)
primes_q1 = set(factor_squarefree(q1))
primes_q2 = set(factor_squarefree(q2))

# Enumerate local exponent tuples for chi1, chi2 and count product characters / conductors.
chi1_states = list(product(*[range(p - 1) for p in sorted(primes_q1)]))
chi2_states = list(product(*[range(p - 1) for p in sorted(primes_q2)]))
keys_q1 = sorted(primes_q1)
keys_q2 = sorted(primes_q2)
preimages = {}
cond_counts = {}
for s1 in chi1_states:
    m1 = dict(zip(keys_q1, s1))
    for s2 in chi2_states:
        m2 = dict(zip(keys_q2, s2))
        prod_state = []
        cond = 1
        for p in primes_L:
            e = (m1.get(p, 0) + m2.get(p, 0)) % (p - 1)
            prod_state.append(e)
            if e != 0:
                cond *= p
        prod_state = tuple(prod_state)
        preimages[prod_state] = preimages.get(prod_state, 0) + 1
        cond_counts[cond] = cond_counts.get(cond, 0) + 1

assert len(preimages) == phi(L)
assert set(preimages.values()) == {phi(g)}
for d in divisors_squarefree(L):
    assert cond_counts.get(d, 0) == phi(g) * phi_star_squarefree(d)
assert sum(phi_star_squarefree(d) for d in divisors_squarefree(L)) == phi(L)
assert cond_counts[1] == phi(g)

# 3. Low-conductor mass inequality used in the audit.
for D in divisors_squarefree(L):
    lhs = sum(phi_star_squarefree(d) for d in divisors_squarefree(L) if d <= D)
    tauL = len(divisors_squarefree(L))
    assert lhs <= D * tauL
    assert phi(L) >= L / tauL
    assert Fraction(lhs, phi(L)) <= Fraction(D * tauL * tauL, L)

# 4. Fixed detector-modulus fibre has divisor-many a0 values from q2-q1=a0*Delta.
qdif = 2 * 3 * 5 * 7 * 11
pairs = []
for a in range(1, qdif + 1):
    if qdif % a == 0:
        Delta = qdif // a
        pairs.append((a, Delta))
assert len(pairs) == len(divisors_squarefree(qdif))

# 5. Burgess endpoint ledger, K=N^kappa, A=N^(1/2-kappa), L=N^(1+o(1)).
kappa = Fraction(1, 12)
Aexp = Fraction(1, 2) - kappa
E2 = -Aexp / 2 + Fraction(3, 16)
E3 = -Aexp / 3 + Fraction(1, 9)
assert E2 == Fraction(-1, 48)
assert E3 == Fraction(-1, 36)
# Relative nonprincipal error versus principal CRT density A/L.
assert E3 + 1 == Fraction(35, 36)
# r=3 is nontrivial only for interval length exponent > 1/3 when L~N.
nontrivial_threshold_r3 = Fraction(1, 3)
assert kappa < nontrivial_threshold_r3

print('CHECK=PASS')
print('two_delta_common_k=PASS')
print('product_character_map_kernel_phi_g=', phi(g))
print('product_character_target_count_phi_L=', phi(L))
print('principal_product_pair_count=', cond_counts[1])
print('burgess_relative_r2=', E2, 'r3=', E3)
print('burgess_vs_principal_gap_r3=', E3 + 1)
print('fixed_q_pair_a0_fibre_bound=tau(q2-q1)=N^o(1)')
