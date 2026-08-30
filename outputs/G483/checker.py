from fractions import Fraction
from math import gcd

# Exact exponent identities used by Route205/G483.
def E1(beta, theta):
    return beta + Fraction(1,4) + theta/Fraction(2,1)

def E2(beta, theta):
    return beta/Fraction(2,1) + Fraction(3,4) - theta/Fraction(4,1)

def lam(beta):
    return 2*beta - 1

def nu(beta):
    return Fraction(3,2) - 2*beta

def theta_star(beta):
    return 2*(1-beta)/3

def delta_star(beta):
    return (5-8*beta)/12

samples = [Fraction(9,16), Fraction(23,40), Fraction(7,12)]
for beta in samples:
    th = theta_star(beta)
    d = delta_star(beta)
    assert 1-E1(beta,th) == d
    assert 1-E2(beta,th) == d
    print('beta', beta, 'lambda', lam(beta), 'nu', nu(beta),
          'theta*', th, 'E*', E1(beta,th), 'delta*', d)

# Boundary identities.
for beta in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    assert E2(beta, lam(beta)) == 1
    assert E1(beta, nu(beta)) == 1

# Source proof's nontrivial branch LM^2 <= R^2 is automatic in Route205:
# exponent(LM^2)=1-theta, exponent(R^2)=2 beta.
# Since theta > lambda = 2 beta - 1, 1-theta < 2-2 beta.
# For beta > 1/2, 2-2 beta < 2 beta.
for beta in [Fraction(9,16)+Fraction(1,1000), Fraction(23,40), Fraction(7,12)-Fraction(1,1000)]:
    th=(lam(beta)+nu(beta))/2
    assert 1-th < 2*beta

# Additive reciprocity sanity check:
# bar(n)/q + bar(q)/n == 1/(qn) mod 1.
def inv(a,m):
    return pow(a,-1,m)
checks=0
for q in range(2,40):
    for n in range(2,40):
        if gcd(q,n)!=1:
            continue
        lhs_num = inv(n,q)*n + inv(q,n)*q - 1
        assert lhs_num % (q*n) == 0
        for K in (-7,-1,1,5,17):
            # Congruence form of K*bar(n)/q = -K*bar(q)/n + K/(qn) (mod 1)
            num = K*inv(n,q)*n + K*inv(q,n)*q - K
            assert num % (q*n) == 0
        checks += 1
print('reciprocity_pairs_checked', checks)
print('PASS')
