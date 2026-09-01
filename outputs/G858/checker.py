from fractions import Fraction
import random


def abel_sum(a, z):
    # Exact discrete summation by parts:
    # sum z_j a_j = z_B A_B + sum_{j<A_B}(z_j-z_{j+1}) A_j.
    A=[]
    s=Fraction(0)
    for x in a:
        s += x
        A.append(s)
    rhs = z[-1]*A[-1]
    for j in range(len(a)-1):
        rhs += (z[j]-z[j+1])*A[j]
    lhs = sum((z[j]*a[j] for j in range(len(a))), Fraction(0))
    return lhs, rhs

# 1. G721/G747/G815 exponent identities on representative compact-interior beta values.
samples = [Fraction(113,200), Fraction(17,30), Fraction(199,350)]
for beta in samples:
    assert Fraction(9,16) < beta < Fraction(4,7)
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    # Pick a positive Vaughan exponent safely below both Type-I frontier and nu/3.
    eta = min((2-Fraction(7,2)*beta)/4, nu/12)
    assert eta > 0
    # A genuine Type-II synthetic exponent delta=eta gives theta=lambda+delta.
    delta = eta
    theta = lam + delta
    E1 = beta + Fraction(1,4) + theta/2
    E2 = beta/2 + Fraction(3,4) - theta/4
    assert 1-E1 == (nu-theta)/2
    assert 1-E2 == delta/4
    assert E1 < 1 and E2 < 1
    EI = Fraction(7,2)*beta - 1 + eta
    assert EI < 1

# 2. Exact Type-I limiting frontier.
assert Fraction(7,2)*Fraction(4,7)-1 == 1
assert Fraction(7,2)*Fraction(9,16)-1 < 1

# 3. Equality scale of the reciprocity smooth phase: N H /(Q0 P) has exponent zero.
for beta in samples:
    exponent = Fraction(1,1) + (beta-Fraction(1,2)) - Fraction(1,2) - beta
    assert exponent == 0

# 4. Material restoration exponent after four normalized derivatives + Irving conductor sqrt.
material_exponent = -12 + 4 + Fraction(1,2)
assert material_exponent == Fraction(-15,2)
assert material_exponent < -1

# 5. Exact discrete Abel identity on randomized rational data.
rng = random.Random(858)
for n in range(2,30):
    for _ in range(20):
        a=[Fraction(rng.randint(-7,7), rng.randint(1,5)) for _ in range(n)]
        z=[Fraction(rng.randint(-7,7), rng.randint(1,5)) for _ in range(n)]
        lhs,rhs=abel_sum(a,z)
        assert lhs == rhs

print('G858_DIAGNOSTICS_PASS')
print('typeI_frontier_beta=', Fraction(4,7))
print('material_weight_exponent=', material_exponent)
print('abel_random_cases=', sum(20 for _ in range(2,30)))
