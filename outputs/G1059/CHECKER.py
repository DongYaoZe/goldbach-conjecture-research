from fractions import Fraction

# Finite algebraic diagnostics only; not a proof of any asymptotic theorem.

def burgess_endpoint_defect(r: int) -> Fraction:
    return -Fraction(1, 4*r) + Fraction(r+1, 4*r*r)

for r in range(2, 101):
    assert burgess_endpoint_defect(r) == Fraction(1, 4*r*r)
    assert burgess_endpoint_defect(r) > 0

# Granville--Soundararajan Theorem 1.4 has N <= (log x)^(1/100).
# On x ~ q^(1/4), this caps the directly forced cancellation at (log q)^(-1/100).
# The post-blind G1001 proposal N ~ ell^(1/8), ell=loglog N_target,
# is not source-legal uniformly if log q can be as small as ell^a with a<12.5.
for a_num in [2, 3, 4, 6, 10, 12]:
    a = Fraction(a_num, 1)
    assert a * Fraction(1, 100) < Fraction(1, 8)

# Under the actual G939 corridor log q << ell^4, the blind GS disk at the
# amplitude ceiling has radius exponent -23/25 in log q, while the coarse
# BGTZ exclusion radius is at least exponent -3/4; -23/25 is strictly smaller.
assert -Fraction(23, 25) < -Fraction(3, 4)

print('G1059 DIAGNOSTIC CHECK PASS')
print('burgess_endpoint_defect_checks', 99)
print('g1001_source_range_counterchecks', 6)
print('gs_vs_dh_exponent_check', 1)
print('finite checks are diagnostic only')
