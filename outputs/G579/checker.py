from fractions import Fraction
from math import gcd, prod, pi
import cmath


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    out = n
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            out = out // p * (p - 1)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        out = out // x * (x - 1)
    return out


def is_squarefree(n):
    p = 2
    x = n
    while p * p <= x:
        if x % (p * p) == 0:
            return False
        p += 1
    return True


def phi_star_squarefree(n):
    if n == 1:
        return 1
    assert is_squarefree(n)
    ans = 1
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            ans *= p - 2
            x //= p
        p += 1
    if x > 1:
        ans *= x - 2
    return ans


def conductor_weight(q, d):
    assert q % d == 0 and is_squarefree(q)
    return Fraction(d * phi_star_squarefree(d), phi(q) ** 2)

# 1. Exact positive partition and pointwise S envelope.
partition_cases = 0
for q in range(3, 400):
    if not is_squarefree(q):
        continue
    ws = {d: conductor_weight(q, d) for d in divisors(q)}
    assert sum(ws.values(), Fraction(0)) == 1
    for d, w in ws.items():
        S = q // d
        # exact strong form used before replacing phi(S) by S^{1-o(1)}
        assert w <= Fraction(1, phi(S) ** 2)
        partition_cases += 1

# 2. Determinant gcd and conductor coordinates commute on maintained (N,q)=1 root.
#    Each physical determinant tuple has a unique e=(a,r), e|N; every d|q
#    leaves e untouched, and e is automatically coprime to q,d,S.
commute_cases = 0
for N in range(20, 81, 2):
    for q in range(3, 40):
        if not is_squarefree(q) or gcd(N, q) != 1:
            continue
        for a in range(2, 30):
            for r in range(1, 30):
                num = N + q * r
                if num % a:
                    continue
                b = num // a
                if b <= 0:
                    continue
                e = gcd(a, r)
                assert N % e == 0
                assert gcd(e, q) == 1
                total = Fraction(0)
                for d in divisors(q):
                    S = q // d
                    assert gcd(e, d) == 1 and gcd(e, S) == 1
                    total += conductor_weight(q, d)
                    commute_cases += 1
                assert total == 1

# 3. Exact scale ledgers for Route244 e-fibres.
# A=Q/K, outer count AR/e^2, J=Ke -> physical QR/e and trivial M=ARK^2.
for Q in (10**6, 10**8):
    for K in (10, 100):
        if Q % K:
            continue
        A = Q // K
        for R in (Q // 10, Q):
            for e in (1, 2, 5):
                outer = Fraction(A * R, e * e)
                J = K * e
                point_mass = outer * J
                assert point_mass == Fraction(Q * R, e)
                trivial_M = outer * J * J
                assert trivial_M == A * R * K * K

# 4. Critical collar exponent ledger.
# R=Q K^{-sigma}, S=K^rho, e=K^eta -> ratio K^{-(sigma+2rho+eta)}.
for sigma in (Fraction(0), Fraction(1, 10), Fraction(1, 3)):
    for rho in (Fraction(0), Fraction(1, 20), Fraction(1, 4)):
        for eta in (Fraction(0), Fraction(1, 30), Fraction(1, 5)):
            exponent = sigma + 2 * rho + eta
            assert exponent >= 0
            if exponent == 0:
                assert sigma == rho == eta == 0

# 5. Full-conductor survivor is far above old low-conductor frontier and the affine box.
# beta in (4/7,7/12), h_exp=beta-1/2, kappa<=h_exp.
# d exponent is 1/2-o(1); D_lin exponent = 2(1-beta)/3.
# even at kappa=h_exp, d/(K^2) has exponent >=1/3, strictly.
for num in range(401, 408):
    beta = Fraction(num, 700)  # samples around strip; filter exact
    if not (Fraction(4, 7) < beta < Fraction(7, 12)):
        continue
    h_exp = beta - Fraction(1, 2)
    assert h_exp < Fraction(1, 12)
    gap_box = Fraction(1, 2) - 2 * h_exp
    assert gap_box > Fraction(1, 3)
    dlin_exp = Fraction(2, 3) * (1 - beta)
    gap_low = Fraction(1, 2) - dlin_exp
    assert gap_low > Fraction(3, 14)  # strict strip lower limit gives 3/14

# 6. Prime-modulus full-conductor root-number reassembly identity.
def chars_mod_prime(p):
    # primitive root by brute force
    phi_p = p - 1
    primitive = None
    for g in range(2, p):
        if len({pow(g, k, p) for k in range(phi_p)}) == phi_p:
            primitive = g
            break
    assert primitive is not None
    log = {}
    x = 1
    for k in range(phi_p):
        log[x] = k
        x = (x * primitive) % p
    chars = []
    for m in range(phi_p):
        vals = {0: 0j}
        for x in range(1, p):
            vals[x] = cmath.exp(2j * pi * m * log[x] / phi_p)
        chars.append(vals)
    return chars

root_checks = 0
for p in (5, 7, 11, 13):
    chars = chars_mod_prime(p)
    for A in range(1, p):
        for B in range(1, p):
            lhs_sum = 0j
            # nonprincipal characters are exactly primitive for prime p
            for vals in chars[1:]:
                tau = sum(vals[x] * cmath.exp(2j * pi * x / p) for x in range(1, p))
                lhs_sum += tau * vals[A].conjugate() * vals[B]
            lhs = -lhs_sum / (p - 1)
            invB = pow(B, -1, p)
            rhs = -cmath.exp(2j * pi * ((A * invB) % p) / p) - 1 / (p - 1)
            assert abs(lhs - rhs) < 1e-9
            root_checks += 1

print(f"conductor partition/envelope cases: {partition_cases}")
print(f"joint e/S determinant-coordinate checks: {commute_cases}")
print(f"prime full-conductor root-number identities: {root_checks}")
print("ALL ASSERTIONS PASSED")
