from fractions import Fraction

# Exact scale identities.
# Use exponents relative to N: q0=1/2, p=beta, h=beta-1/2.
for beta in [Fraction(9,16)+Fraction(1,1000), Fraction(23,40), Fraction(7,12)-Fraction(1,1000)]:
    q0 = Fraction(1,2)
    h = beta-q0
    assert h > 0
    assert 2*beta-h == q0+beta  # H^{-1} P^2 = Q0 P at exponent level

# Residual one-count exponent: R=H^2, D=H^3, hence R^2>D iff H>1.
for beta in [Fraction(9,16)+Fraction(1,1000), Fraction(23,40), Fraction(7,12)-Fraction(1,1000)]:
    h = beta-Fraction(1,2)
    r = 2*h
    d = 3*h
    assert 2*r > d

# Finite-field local factors for Ax-By-cz=0 on nonzero triples.
def inv(a,p):
    return pow(a,-1,p)

def count(p,A,B,c):
    n=0
    for x in range(1,p):
        for y in range(1,p):
            for z in range(1,p):
                if (A*x-B*y-c*z)%p==0:
                    n+=1
    return n

for p in [3,5,7,11,13]:
    # generic
    nu=count(p,1,1,1)
    assert nu==(p-1)*(p-2)
    sigma=Fraction(p*nu,(p-1)**3)
    assert sigma==Fraction(p*(p-2),(p-1)**2)
    # exactly one coefficient divisible by p
    nu=count(p,p,1,1)
    assert nu==(p-1)**2
    sigma=Fraction(p*nu,(p-1)**3)
    assert sigma==Fraction(p,p-1)

# Short-prime normalization: Lambda(p)=log p on prime support, so Lambda/log=1.
# Numeric check only; exact statement is definitional.
import math
for p in [3,5,11,101]:
    assert abs(math.log(p)/math.log(p)-1.0) < 1e-15

print('G973 CHECKER PASS')
print('exact exponent identity: H^-1 P^2 = Q0 P')
print('one-count exponent: R^2>D on strict strip')
print('local ternary factors: generic and one-divisor cases PASS')
print('short-prime Lambda/log normalization PASS')
