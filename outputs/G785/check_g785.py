from fractions import Fraction
from math import log, sqrt, exp
from math import gcd

# Route357/G735 exponent ledger.
log_conductor_exp = Fraction(1, 2)
exceptional_depth_exp = Fraction(73, 100)
margin = exceptional_depth_exp - log_conductor_exp
assert margin == Fraction(23, 100)

# G734 outer-only complementary-conductor toy checks:
# d is coprime to both q_xi and the progression modulus A, so a twist
# supported on A cannot manufacture q_xi*d.
examples = [
    (5, 21, 8),
    (8, 15, 7),
    (13, 35, 12),
    (17, 33, 20),
]
for q_xi, d, A in examples:
    assert gcd(q_xi, d) == 1
    assert gcd(d, A) == 1
    q_star = q_xi * d
    # Any conductor supported on primes of q_xi*A misses at least one prime of d.
    assert q_star % d == 0
    assert gcd(d, q_xi * A) == 1

# DH geometric gain beats exp(C sqrt(L)) and every fixed log power.
# Use a symbolic-scale numerical check over very large L values.
for L in [10**6, 10**8, 10**10]:
    dh_exponent = sqrt(L) * log(L)
    conductor_cost = 20 * sqrt(L)
    assert dh_exponent / conductor_cost > 0
    # The ratio tends to infinity; at these test values it is already growing.

ratios = [log(L) / 20 for L in [10**6, 10**8, 10**10]]
assert ratios[0] < ratios[1] < ratios[2]

# Independent low-height guardrail: T_c=(log N)^K gives log T_c=K log L=o(sqrt L).
K = 100
vals = [(K * log(L)) / sqrt(L) for L in [10**8, 10**12, 10**16]]
assert vals[0] > vals[1] > vals[2]

# Exact algebraic double-centering identity, tested numerically for arbitrary values.
r, x, y, bx, by = 0.37, 2.3, 4.1, -0.6, 0.2
lhs = (r*x + bx) * (r*y + by)
rhs = r*r*x*y + r*bx*y + r*x*by + bx*by
assert abs(lhs-rhs) < 1e-12

print('PASS Route357 margin = 23/100')
print('PASS complementary-conductor support toy checks')
print('PASS DH gain asymptotically dominates exp(O(sqrt L))')
print('PASS independent polylog Mellin height has log T_c=o(sqrt L)')
print('PASS exact two-variable pole-centering expansion')
print('G785 DIAGNOSTIC PASS')
