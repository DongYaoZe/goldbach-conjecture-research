from fractions import Fraction
from math import gcd, lcm

# G680 source-normalization sanity: [Sv,S^2] = S^2*v/(S,v), width = v/(S,v).
for S in range(1,80):
    for v in range(1,80):
        g=gcd(S,v)
        w=v//g
        assert lcm(S*v,S*S)==S*S*w
        assert (S*v)//gcd(S*S,S*v)==w

# G680 local exponent table.
for e in range(0,9):
    for a in range(0,9):
        for f in range(0,9):
            vexp=max(e-a-f,0)
            hexp=f if vexp>0 else 0
            Sexp=a+hexp
            Lexp=Sexp+vexp
            expected=e if a+f<e else a
            assert Lexp==expected
            gexp=min(Sexp,vexp)
            wexp=vexp-gexp
            if a+f<e:
                assert gexp==min(a+f,e-a-f)
                assert wexp==max(e-2*a-2*f,0)

# Pascadi--Thorner short-sum GL_n large-sieve calibration, n=4.
# If length X=P, family size M=P^mu, analytic conductor Q=P^kappa,
# integer Holder parameter h gives saving min(mu/h, 1-4*kappa/h)
# relative to the trivial P*M scale. Continuous optimum is mu/(4*kappa+mu).
def gain(mu,kappa,h):
    return min(mu/Fraction(h), Fraction(1)-4*kappa/Fraction(h))

def continuous_gain(mu,kappa):
    return mu/(4*kappa+mu)

for mu_num in range(1,9):
    for kap_num in range(1,7):
        mu=Fraction(mu_num,2)
        kap=Fraction(kap_num,2)
        cg=continuous_gain(mu,kap)
        best=max(gain(mu,kap,h) for h in range(1,100))
        assert best <= cg
        assert cg-best < Fraction(1,4)

# Necessary density/conductor condition for I30 target gamma > 1/2+2delta.
# mu/(4kappa+mu) > gamma iff mu > 4kappa*(1+4delta)/(1-4delta).
for dnum in range(1,6):
    delta=Fraction(dnum,100)
    gamma=Fraction(1,2)+2*delta
    ratio=(1+4*delta)/(1-4*delta)
    for kap in [Fraction(1),Fraction(2),Fraction(3)]:
        threshold=4*kap*ratio
        for offset in [Fraction(-1,10), Fraction(1,10)]:
            mu=threshold+offset
            lhs=continuous_gain(mu,kap)
            assert (lhs>gamma)==(mu>threshold)

# Generic squarefree full-newform benchmark described in RESULT:
# fixed common geometry: pair-family size exponent mu=2, GL4 tensor conductor kappa=3.
assert continuous_gain(Fraction(2),Fraction(3)) == Fraction(1,7)

# At unramified p with trivial central characters, the pointwise product of GL2
# p^2 coefficients differs by exactly 1 from the standard GL4 tensor coefficient.
# Let a=lambda_f(p), b=lambda_g(p).
for a in range(-5,6):
    for b in range(-5,6):
        prod=(a*a-1)*(b*b-1)
        tensor=a*a*b*b-a*a-b*b+2
        assert tensor-prod==1

print('G697 AUDIT CHECK PASS')
print('PT continuous gain formula: gamma = mu/(4*kappa+mu)')
print('I30 necessary condition: mu > 4*kappa*(1+4*delta)/(1-4*delta)')
print('generic squarefree fixed-geometry benchmark: mu=2, kappa=3, gamma=1/7')
print('G680 cusp-width/local-level identities: PASS')
print('unramified p^2 tensor/product correction: PASS')
