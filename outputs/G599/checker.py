from math import gcd
from fractions import Fraction


def tau_trial(n: int) -> int:
    x = n
    p = 2
    ans = 1
    while p * p <= x:
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        if e:
            ans *= e + 1
        p += 1 if p == 2 else 2
    if x > 1:
        ans *= 2
    return ans


def affine_check(q0: int, a0: int, J: int, D: int) -> None:
    assert gcd(q0, a0) == 1
    max_ratio = 0.0
    for j1 in range(J):
        q1 = q0 + a0 * j1
        deg = 0
        for j2 in range(J):
            if j1 == j2:
                continue
            delta = abs(j2 - j1)
            q2 = q0 + a0 * j2
            assert gcd(q1, q2) == gcd(q1, delta)
            if gcd(q1, q2) >= D:
                deg += 1
        # Signed differences contribute at most 2J/g for a divisor g.
        bound = 2 * J * tau_trial(q1) / D
        assert deg <= bound + 1e-12
        max_ratio = max(max_ratio, deg / max(bound, 1.0))
    print(f"PASS affine gcd/degree: q0={q0}, a0={a0}, J={J}, D={D}, max_ratio={max_ratio:.4f}")


for case in [(101, 210, 80, 5), (211, 330, 100, 10), (1009, 2310, 120, 12)]:
    affine_check(*case)

# Blomer--Milicevic Corollary 2 exponent check.
theta = Fraction(7, 64)
nontrivial_progression_exponent = (1 - 4 * theta) / 3
assert nontrivial_progression_exponent == Fraction(3, 16)
# In strict M1, K <= Q^(1/6+o(1)), hence a0=Q/(Ke) >= Q^(5/6-o(1)).
actual_min_progression_exponent = Fraction(5, 6)
assert actual_min_progression_exponent > nontrivial_progression_exponent
assert actual_min_progression_exponent > Fraction(1, 3)  # even theta=0 is far too short.
print("PASS BM progression-scale ledger:", nontrivial_progression_exponent, "vs", actual_min_progression_exponent)

# Low-gcd CRT complement: the natural simultaneous CRT modulus satisfies
# lcm(d1,d2) >= Q^2 K^{-gamma-o(1)}.  This is a common residue-system modulus,
# not asserted to be the primitive conductor of an auxiliary product character.
# At maximal K=N^(1/12), Q=N^(1/2), sqrt(lcm)/K has
# N-exponent 1/2-(1+gamma/2)/12, positive for 0<gamma<1.
for gamma in [Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)]:
    exp = Fraction(1, 2) - (1 + gamma / 2) * Fraction(1, 12)
    assert exp > 0
    print("PASS CRT square-root gap gamma=", gamma, "N-exponent >=", exp)

print("ALL G599 DIAGNOSTIC CHECKS PASS")
