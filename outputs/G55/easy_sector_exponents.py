from fractions import Fraction as F
# Easy-sector exponent checks for G55.
# x exponent model: Q=x^(1/2), S=x^nu, M=x^(1-nu), target second moment T0=M*S^2=x^(1+nu).
for nu in [F(1,100),F(1,200),F(0)]:
    target=1+nu
    # s diagonal T ~ M*S = x (plus exact ms=a diagonal of same exponent), gap vs T0
    diag=F(1)
    # q1,q2 share one balanced prime: hard-mean / mean-mean T <= M Q^(-1/2) S^2 + Q^(1/2) S^2
    shared1=(1-nu)-F(1,4)+2*nu # M Q^-1/2 S^2
    shared2=F(1,4)+2*nu       # Q^1/2 S^2
    # coprime cross-term floor errors: Q*S^2 and S^2
    cross=F(1,2)+2*nu
    mm=2*nu
    print('nu',nu,'target',target)
    print(' sdiag exponent/gap',diag,diag-target)
    print(' shared exponents/gaps',shared1,shared1-target,shared2,shared2-target)
    print(' centered cross floor error exponents/gaps',cross,cross-target,mm,mm-target)
