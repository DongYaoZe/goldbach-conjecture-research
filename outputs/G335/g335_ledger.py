from fractions import Fraction
from math import isqrt

def mobius(n):
    m=n; mu=1; p=2
    while p*p<=m:
        if m%p==0:
            m//=p; mu=-mu
            if m%p==0: return 0
            while m%p==0: m//=p
        p+=1
    if m>1: mu=-mu
    return mu

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def kappa(n):
    return sum(mobius(d)*mobius(n//d) for d in divisors(n))

# Exact finite product-collapse identity for arbitrary integer test kernel F(m).
for X in range(2,80):
    F={m: ((17*m*m+11*m+5)%101)-50 for m in range(1,X+1)}
    lhs=sum(mobius(r)*mobius(s)*F[r*s]
            for r in range(1,X+1) for s in range(1,X+1) if r*s<=X)
    rhs=sum(kappa(m)*F[m] for m in range(1,X+1))
    assert lhs==rhs,(X,lhs,rhs)

alpha=Fraction(1,2); beta=Fraction(10,19)
S=alpha+beta; u=max(alpha,beta)
E1=Fraction(3,20)+Fraction(7,10)*S+Fraction(1,4)*u
E2=Fraction(7,8)*S+Fraction(1,8)*u
assert E1==1
assert E2==Fraction(293,304)

# Standard global character-large-sieve benchmark after the Poisson prefactor.
# Q=N^alpha, X=N^beta, H=N^(alpha+beta-1); when Q^2 dominates X,H:
LS_post=alpha+Fraction(1,2)
LS_pre=LS_post+(alpha+beta-1)
required_pre=(alpha+beta) # H*N before an extra saving
assert LS_post==1
assert LS_pre==required_pre==beta+Fraction(1,2)

# Cruder fixed-modulus Parseval/orthogonality benchmark in X>Q geometry.
parseval_post=(alpha+beta+1)/2
assert parseval_post==Fraction(77,76)

# BC E1 just outside the wall beta=10/19+delta worsens by 19 delta / 20.
d=Fraction(1,1000)
E1_out=Fraction(3,20)+Fraction(7,10)*(alpha+beta+d)+Fraction(1,4)*(beta+d)
assert E1_out-1==Fraction(19,20)*d

print('product-collapse finite checks: PASS (X<80)')
print('BC wall E1=',E1,'E2=',E2)
print('global-LS post exponent=',LS_post,'pre exponent=',LS_pre)
print('fixed-modulus Parseval post exponent=',parseval_post)
print('BC E1 slope outside wall=',Fraction(19,20))
