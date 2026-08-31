from fractions import Fraction as F

# Exact-rational source-range/exponent checks for G523.

def ceiling(beta):
    beta = F(beta)
    return (4 - 7 * beta) / 2

def f1(beta, rho):
    beta, rho = F(beta), F(rho)
    return F(7, 6) * beta + F(1, 3) + rho / 3

def f2(beta, rho):
    beta, rho = F(beta), F(rho)
    return beta / 2 + F(11, 16) - rho / 8

def f3(beta, rho):
    return F(1, 2)

def prime_power(beta, rho):
    beta, rho = F(beta), F(rho)
    return beta + F(1, 4) + rho / 2

def xexp(rho):
    return F(1, 2) - F(rho)

def uexp(beta, rho):
    # U = Q^{-1/3} X^{2/3}
    return (2 * xexp(rho) - beta) / 3

b0 = F(9, 16)
b1 = F(4, 7)

# Lower corner and strict right wall.
assert f1(b0, 0) == F(95, 96)
assert f2(b0, 0) == F(31, 32)
assert ceiling(b0) == F(1, 32)
assert f1(b1, 0) == 1

# The second branch is uniformly subcritical throughout the target polygon.
assert f2(b1, 0) == F(109, 112)

# Prime-power restoration is uniformly subcritical; the worst boundary value
# occurs at the lower beta wall when rho is put at its candidate ceiling.
assert prime_power(b0, ceiling(b0)) == F(53, 64)

# Route213 ambient ceiling rho <= 2 beta - 1 is weaker than G503's candidate
# ceiling throughout beta > 9/16.
assert 2 * b0 - 1 - ceiling(b0) == F(3, 32)

# Irving source lower range X >= Q^{1/2} follows with a positive margin from
# rho < (4-7 beta)/2: (1-beta)/2 - ceiling(beta) = 3 beta - 3/2.
assert 3 * b0 - F(3, 2) == F(3, 16)

# In the Route213 target, X <= Q already at rho=0 because beta>1/2, so the
# source cutoff U=Q^{-1/3}X^{2/3} is the active branch of min(X^{1/3},...).
assert b0 - F(1, 2) == F(1, 16)

# Separating cell used by G503 versus G486.
b = F(113, 200)
r = F(1, 100)
old_j1 = F(7, 6) * b + F(1, 3) + r
assert f1(b, r) == F(239, 240)
assert old_j1 == F(401, 400)

print('G523 exact checks: PASS')
print('lower corner:', f1(b0, 0), f2(b0, 0), 'rho ceiling', ceiling(b0))
print('right wall F1:', f1(b1, 0))
print('F2 worst:', f2(b1, 0))
print('prime-power boundary lower wall:', prime_power(b0, ceiling(b0)))
print('separator new/old:', f1(b, r), old_j1)
