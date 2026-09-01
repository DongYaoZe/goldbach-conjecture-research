from fractions import Fraction

# G857 diagnostics only. Infinite analytic statements are proved in RESULT.md.

samples = [Fraction(113,200), Fraction(17,30), Fraction(57,100)]
lo = Fraction(9,16)
hi = Fraction(4,7)

for beta in samples:
    assert lo < beta < hi
    lam = 2*beta - 1
    nu = Fraction(3,2) - 2*beta
    h_exp = beta - Fraction(1,2)

    # Every physical reciprocal factor and material frequency is below hard n~N^beta.
    assert Fraction(1,2) < beta          # r*s*m ~ Q0=N^(1/2) < n
    assert lam < beta                    # residual scale
    assert nu < beta                     # giant-prime scale
    assert h_exp < beta                  # material frequency scale

    # Fixed-power Type-II interior window survives after the interface repair.
    assert nu/Fraction(2,1) - lam > 0    # beta<7/12

    # Choose a legal fixed Vaughan eta strictly inside both margins.
    typeI_room = 2 - Fraction(7,2)*beta
    eta = min(nu/Fraction(6,1), typeI_room/Fraction(2,1))
    assert eta > 0

    typeI_exp = Fraction(7,2)*beta - 1 + eta
    assert typeI_exp < 1

    delta = eta
    theta = lam + delta
    E1 = beta + Fraction(1,4) + theta/Fraction(2,1)
    E2 = beta/Fraction(2,1) + Fraction(3,4) - theta/Fraction(4,1)
    assert 1 - E1 == (nu-theta)/2
    assert 1 - E2 == delta/4
    assert E1 < 1 and E2 < 1

# Exact limiting Type-I frontier.
beta_frontier = Fraction(4,7)
assert Fraction(7,2)*beta_frontier - 1 == 1

# Material weighted variation: C^12 decay, four Abel variables,
# plus Irving's square-root conductor factor.
material_exp = Fraction(-12,1) + 4 + Fraction(1,2)
assert material_exp == Fraction(-15,2)
assert material_exp < -1

# Finite exact diagnostic for the one-dimensional Abel identity used iteratively.
def abel_check(a, f):
    assert len(a) == len(f) and len(a) >= 1
    n = len(a)
    prefix = []
    s = Fraction(0)
    for x in a:
        s += x
        prefix.append(s)
    lhs = sum((a[i]*f[i] for i in range(n)), Fraction(0))
    rhs = prefix[-1]*f[-1]
    for i in range(n-1):
        rhs -= prefix[i]*(f[i+1]-f[i])
    assert lhs == rhs

abel_check(
    [Fraction(2,3), Fraction(-5,7), Fraction(11,13), Fraction(3,5)],
    [Fraction(7,11), Fraction(4,9), Fraction(-2,5), Fraction(8,7)],
)

print('G857_DIAGNOSTICS_PASS')
print('typeI_frontier_beta=', beta_frontier)
print('material_weight_exponent=', material_exp)
print('strict_blind_provisional_sha256=bc66324ba8f2c472d00b963d430f719dccc4da9256c303be9f32a6dac650a95d')
