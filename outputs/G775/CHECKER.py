from fractions import Fraction
from itertools import combinations_with_replacement


def lam(beta):
    return 2*beta - 1

def nu(beta):
    return Fraction(3,2) - 2*beta

def E1(beta, theta):
    return beta + Fraction(1,4) + theta/Fraction(2,1)

def E2(beta, theta):
    return beta/Fraction(2,1) + Fraction(3,4) - theta/Fraction(4,1)

def EI0(beta):
    # Type-I limiting exponent eta=0
    return Fraction(7,2)*beta - 1

# Core symbolic identities checked on arbitrary rational samples.
for beta in [Fraction(9,16), Fraction(113,200), Fraction(4,7), Fraction(7,12)]:
    l = lam(beta)
    v = nu(beta)
    assert l + v == Fraction(1,2)
    assert 1 - E1(beta, l) == (v-l)/2
    assert 1 - E2(beta, l) == 0
    assert 1 - E1(beta, v) == 0
    assert 1 - E2(beta, v) == (v-l)/4

# Type-II upper smaller-factor geometry: theta <= lambda + nu/2.
b = Fraction(4,7)
mu = nu(b)/2 - lam(b)
assert mu == Fraction(1,28) and mu > 0
assert 1 - E1(b, lam(b)+nu(b)/2) == mu/2

# Type-I fixed-power frontier.
assert EI0(Fraction(4,7)) == 1
assert EI0(Fraction(9,16)) == Fraction(31,32)
assert EI0(Fraction(7,12)) == Fraction(25,24)
assert 1 - EI0(Fraction(113,200)) > 0  # sample strictly below 4/7
assert 1 - EI0(Fraction(29,50)) < 0    # sample above 4/7

# Prime-power branch from G721.
def Epp(beta):
    return 2*beta - Fraction(1,4)
assert Epp(Fraction(4,7)) == Fraction(25,28)
assert Epp(Fraction(7,12)) == Fraction(11,12)

# Diagnostic scale-cell count: nondecreasing 7-tuples of integer dyadic indices
# with sum restricted to a fixed O(1)-width band grows no faster than O(K^6).
# This finite check is illustrative only; the proof in RESULT.md is combinatorial.
for K in [8, 10, 12, 14]:
    target = 4*K  # arbitrary interior sum center for the toy check
    count = 0
    for ks in combinations_with_replacement(range(1, K+1), 7):
        if target-3 <= sum(ks) <= target+4:  # 8 possible sums
            count += 1
    assert count <= 8*(K+1)**6
    print(f'K={K} admissible_toy_cells={count} upper={8*(K+1)**6}')

print('lambda+nu identity: PASS')
print('Type-II safe-window identities: PASS')
print('Type-I frontier beta=4/7: PASS')
print('prime-power exponents: PASS')
print('O(K^6) toy entropy diagnostic: PASS')
print('ALL_G775_DIAGNOSTICS_PASSED')
