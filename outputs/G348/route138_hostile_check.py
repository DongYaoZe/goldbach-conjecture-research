from fractions import Fraction
from math import gcd

# Exact exponent ledger for Maynard Proposition 5.3 in the Route138 map.
def window(alpha,beta,eps):
    gamma=1-beta
    L=(12*alpha-4+10*eps)/5
    U1=gamma-2*alpha+1-eps  # from x^(2delta+eps) Q1 < F
    U2=1-gamma-eps          # from F < x^(1-eps)/Q1
    return L,U1,U2

def polygon(alpha,beta,eps):
    return (22*alpha+5*beta < 14-15*eps and
            12*alpha-5*beta < 4-15*eps)

# Projection equivalence for alpha >= 1/2: the two displayed polygon inequalities
# are exactly L<U1 and L<U2.
def projected(alpha,beta,eps):
    L,U1,U2=window(alpha,beta,eps)
    return L<U1 and L<U2

for A in [Fraction(1,2),Fraction(51,100),Fraction(52,100)]:
    for B in [Fraction(41,100),Fraction(1,2),Fraction(11,20),Fraction(59,100)]:
        e=Fraction(1,10000)
        assert polygon(A,B,e)==projected(A,B,e)

# At alpha=1/2 the literal fixed-epsilon interval is
# 2/5+3eps < beta < 3/5-3eps.
e=Fraction(1,1000)
a=Fraction(1,2)
for b in [Fraction(41,100),Fraction(11,20),Fraction(59,100)]:
    assert polygon(a,b,e) == (Fraction(2,5)+3*e < b < Fraction(3,5)-3*e)

# Clean exterior witness beyond the BC wall 10/19.
b=Fraction(11,20)
rho=Fraction(13,30)
gamma=1-b
L,U1,U2=window(a,b,e)
assert b > Fraction(10,19)
assert rho>L and rho<U1 and rho<U2 and 0<rho<a
# Direct source inequalities.
delta=a-Fraction(1,2)
assert 7*rho+12*(a-rho) < 4-10*e
assert 2*delta+e+rho < gamma
assert gamma < 1-rho-e

# The witness remains valid for every eps<1/60 exactly.
for ee in [Fraction(1,1000000), Fraction(1,1000), Fraction(1,61)]:
    L,U1,U2=window(a,b,ee)
    assert rho>L and rho<U1 and rho<U2

# kappa = mu*mu is divisor-bounded: exact finite sanity check.
def mobius(n):
    x=n; p=2; cnt=0
    while p*p<=x:
        if x%p==0:
            x//=p; cnt+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: cnt+=1
    return -1 if cnt%2 else 1

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def kappa(n):
    return sum(mobius(d)*mobius(n//d) for d in divisors(n))

def tau(n): return len(divisors(n))
for n in range(1,501):
    assert abs(kappa(n))<=tau(n)

# Fixed-N residue compatibility with Maynard's nested suprema.
for N0 in range(2,80):
    for q1 in range(2,15):
        for q2 in range(2,15):
            q=q1*q2
            if gcd(N0,q)==1:
                b1=N0%q1
                aa=N0%q
                assert gcd(b1,q1)==1
                assert gcd(aa,q)==1
                assert (aa-b1)%q1==0

# Exact centered decomposition on a sample primitive modulus.
N0=101; q=15
assert gcd(N0,q)==1
vals=[]
for m in range(2,15):
    for f in range(2,15):
        vals.append((m,f,kappa(m)*(f%5-2)))
actual=sum(w for m,f,w in vals if (m*f-N0)%q==0)
principal=Fraction(1,8)*sum(w for m,f,w in vals if gcd(m*f,q)==1)  # phi(15)=8
disc=Fraction(0)
for m,f,w in vals:
    disc += w*((1 if (m*f-N0)%q==0 else 0)-Fraction(1 if gcd(m*f,q)==1 else 0,8))
assert Fraction(actual)==disc+principal

print('G348 exact hostile checks: PASS')
print('literal alpha=1/2 Maynard interval: 2/5+3eps < beta < 3/5-3eps')
print('exterior witness: alpha=1/2, beta=11/20, rho=13/30 (valid for eps<1/60)')
print('BC wall comparison: 11/20 > 10/19')
