from math import gcd
from collections import defaultdict


def crt2(a, m, b, n):
    assert gcd(m, n) == 1
    return (a + m * (((b - a) * pow(m, -1, n)) % n)) % (m * n)


# 1. General cell: changing integer representatives of A,B leaves delta mod C invariant.
rep_cases = 0
for C in range(5, 80, 2):
    for A in range(1, min(C, 9)):
        for B in range(1, min(C, 9)):
            for t in (-3, -1, 0, 2):
                for u in (-2, 0, 1, 4):
                    lhs = (4 * A * B) % C
                    rhs = (4 * (A + t * C) * (B + u * C)) % C
                    assert lhs == rhs
                    rep_cases += 1
print('PASS residue-class invariance cases=', rep_cases)

# 2. Equal-slope CRT corridor: U is exactly M1+M2 modulo C.
equal_cases = 0
for M1 in range(3, 40):
    for M2 in range(3, 40):
        if gcd(M1, M2) != 1:
            continue
        C = M1 * M2
        U = crt2(M2 % M1, M1, M1 % M2, M2)
        assert U == (M1 + M2) % C
        assert M1 + M2 < C
        assert U == M1 + M2
        D = 4 * U * U
        assert D == 4 * (M1 + M2) ** 2
        equal_cases += 1
print('PASS equal-slope canonical lift cases=', equal_cases)

# 3. Ordered fiber of (M1,M2)->(C,D) is at most two.
fib = defaultdict(list)
for M1 in range(3, 70):
    for M2 in range(3, 70):
        if gcd(M1, M2) != 1:
            continue
        C = M1 * M2
        D = 4 * (M1 + M2) ** 2
        fib[(C, D)].append((M1, M2))
max_fiber = max(map(len, fib.values()))
assert max_fiber <= 2
print('PASS (C,D) ordered fiber max=', max_fiber)

# 4. Fixed-D (= fixed sum) has only one-dimensional conductor support.
P = 200
S = 3 * P
conductors = set()
pairs = 0
for M1 in range(P, 2 * P + 1):
    M2 = S - M1
    if P <= M2 <= 2 * P and gcd(M1, M2) == 1:
        pairs += 1
        conductors.add(M1 * M2)
assert len(conductors) <= P + 1
assert pairs <= 2 * len(conductors)
print('PASS fixed-D support: pairs=', pairs, 'distinct conductors=', len(conductors), '<= O(P)')

# 5. Congruence data alone can encode a CRT lift at product-modulus scale.
C1, C2 = 1009, 1013
L = C1 * C2
# Find a unit T near L/2; its residue pair is perfectly clean but the least absolute lift is ~L/2.
T = L // 2
while gcd(T, L) != 1:
    T += 1
r1, r2 = T % C1, T % C2
R = crt2(r1, C1, r2, C2)
assert R == T % L
least_abs = min(R, L - R)
assert least_abs > L // 3
assert gcd(r1, C1) == gcd(r2, C2) == 1
print('PASS CRT large-lift witness: L=', L, 'least_abs=', least_abs, 'ratio=', least_abs / L)

# 6. G951 exponent ledger. If |D|~P^rho with rho>2, N_D~P^rho.
# Required effective conductor exponent for a P^{-2 eta} gain is max(2,rho)-1+2eta.
def required_support_exponent(rho, eta):
    return max(2.0, rho) - 1.0 + 2.0 * eta

eta = 0.03
assert required_support_exponent(2.0, eta) > 1.0
assert required_support_exponent(4.0, eta) > 3.0
assert required_support_exponent(4.0, eta) > 2.0  # impossible since C<=P^2 gives at most P^2 conductors
print('PASS exponent ledger: rho=2 requires E exponent', required_support_exponent(2.0, eta))
print('PASS exponent ledger: rho=4 requires E exponent', required_support_exponent(4.0, eta), '> 2 impossible')

print('G1009 CHECKER PASS')
