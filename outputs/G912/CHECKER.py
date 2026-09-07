from fractions import Fraction as F
from itertools import combinations_with_replacement


def geom(beta):
    lam = 2 * beta - 1
    nu = F(3, 2) - 2 * beta
    return lam, nu


samples = [F(113, 200), F(17, 30), F(57, 100)]
for beta in samples:
    assert F(9, 16) < beta < F(4, 7)
    lam, nu = geom(beta)
    gap_i = 2 - F(7, 2) * beta
    eta = min(nu / 6, gap_i / 4)
    assert eta > 0
    for delta in (eta, nu / 2):
        theta = lam + delta
        e1 = beta + F(1, 4) + theta / 2
        e2 = beta / 2 + F(3, 4) - theta / 4
        assert 1 - e1 == (nu - theta) / 2
        assert 1 - e2 == delta / 4
        assert e1 < 1 and e2 < 1
    e_i = F(7, 2) * beta - 1 + eta
    assert e_i < 1

beta = F(4, 7)
assert F(7, 2) * beta - 1 == 1
for beta in (F(23, 40), F(7, 12) - F(1, 1000)):
    assert beta > F(4, 7)
    assert F(7, 2) * beta - 1 > 1

u = F(8, 5)
e_i = u + 3
e_ii = 5 - u / 4
assert e_i == e_ii == F(23, 5)

for K in (8, 12, 16, 20):
    target = 4 * K
    allowed = set(range(target - 3, target + 4))
    count = 0
    for ks in combinations_with_replacement(range(K + 1), 7):
        if sum(ks) in allowed:
            count += 1
    assert count <= 7 * (K + 1) ** 6

print('G912_DIAGNOSTICS_PASS')
print('typeI_frontier_beta=4/7')
print('endpoint_unrestricted_log_optimum_u=8/5')
print('endpoint_unrestricted_log_exponent=23/5')
print('canonical_entropy_toy=PASS')
