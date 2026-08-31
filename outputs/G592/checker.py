from fractions import Fraction
from math import gcd

# Exact exponent checks on representative rational beta values.
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    assert lam > 0
    assert nu > lam, (beta, lam, nu)

# Combinatorial identity: for squarefree r = product of selected primes,
# gcd(delta,r)>1 iff at least one selected prime divides delta.
sets = [
    [3,5], [5,7,11], [7,13,17,19], [11,23,29]
]
checks = 0
for ps in sets:
    r = 1
    for p in ps:
        r *= p
    for delta in range(-500,501):
        if delta == 0:
            continue
        lhs = gcd(abs(delta), r) > 1
        rhs = any(delta % p == 0 for p in ps)
        assert lhs == rhs
        checks += 1

# If u=(r,A)>1 on a prescribed-prime residual, u contains a selected prime.
for ps in sets:
    r=1
    for p in ps:r*=p
    for A in range(1,300):
        u=gcd(r,A)
        if u>1:
            assert any(u%p==0 for p in ps)

print('ALL G592 EXACT CHECKS PASSED')
print('gcd-factorization checks:', checks)
print('endpoint exponent checks: lambda < nu throughout tested closure endpoints')
