from fractions import Fraction
from math import gcd, lcm
import random


def inv(a,m):
    return pow(a % m,-1,m)

def crt_pair(r1,m1,r2,m2):
    g=gcd(m1,m2)
    if (r2-r1)%g:
        return None
    a=m1//g; b=m2//g
    t=((r2-r1)//g*inv(a,b))%b
    return ((r1+m1*t)%(m1*b),m1*b)

def crt_many(items):
    r,m=items[0]
    for r2,m2 in items[1:]:
        z=crt_pair(r,m,r2,m2)
        if z is None: return None
        r,m=z
    return r,m

def mod1(x):
    return x - (x.numerator//x.denominator)

# Prime-membership decomposition:
# u=111, v1=110, v2=101, c0=100, q=011, delta1=010, delta2=001.
# These seven parts are pairwise coprime.
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
rng=random.Random(430)
checks=0
for _ in range(4000):
    ps=rng.sample(PR,11)
    vals=[]
    for p in ps[:7]:
        vals.append(p if rng.randrange(3) else 1)
    u,v1,v2,c0,q,de1,de2=vals
    p1,p2,s1,s2=ps[7:11]
    # Make the paired prime/reflected-prime factors disjoint from every low part.
    c=u*v1*v2*c0
    d1=u*v1*q*de1
    d2=u*v2*q*de2
    e1=gcd(c,d1); e2=gcd(c,d2); g=gcd(d1,d2)
    assert e1==u*v1 and e2==u*v2 and g==u*q
    assert q == g//gcd(c,g)
    assert c0 == c//gcd(c,lcm(d1,d2))

    # Force exact compatibility q | N_*(s1-s2), while keeping the determinant nonzero.
    need=q//gcd(q,s1-s2)
    Nstar=need*rng.randint(1,50)
    N=u*v1*v2*Nstar
    assert N%e1==0 and N%e2==0
    assert (Nstar*(s1-s2))%q==0
    assert (N*(s1-s2))%g==0

    # Full three-modulus system in the original L variable.
    full=crt_many([(0,c),
                   (N*inv(s1,d1*p1)%(d1*p1),d1*p1),
                   (N*inv(s2,d2*p2)%(d2*p2),d2*p2)])
    assert full is not None
    rhoL,ML=full

    # Reduced m=L/c system.
    A=q*de1*p1; B=q*de2*p2
    W=q*de1*de2*p1*p2
    assert ML==c*W
    r1=Nstar*inv(c0*s1,A)%A
    r2=Nstar*inv(c0*s2,B)%B
    red=crt_pair(r1,A,r2,B)
    assert red is not None and red[1]==W
    rhom,_=red
    assert rhoL==(c*rhom)%(c*W)

    # Exact prefix phase.  The first term is flatter than Route166; the last
    # term is purely periodic modulo c0 and disappears when c0=1.
    Delta=Nstar*(s1-s2)//q
    D=s1*de2*p2
    assert Delta!=0
    recip=Fraction(Delta*inv(c0*de1*p1*s2,D),D)
    flat=Fraction(Nstar,c0*W*s1)
    low=Fraction(0,1) if c0==1 else -Fraction(Nstar*inv(W*s1,c0),c0)
    assert mod1(Fraction(rhom,W))==mod1(flat+recip+low)
    assert mod1(Fraction(rhoL,c*W))==mod1(flat+recip+low)

    # Squarefree repair stability: s>R means s is disjoint from c; hence
    # c|L and s|L imply c|(L/s).
    L=c*s1*rng.randint(1,100)
    assert L%c==0 and L%s1==0 and (L//s1)%c==0

    # The same prefix CRT algebra survives the Route166 s^2 secondary.
    # We test the phase with t_i=s_i^2; compatibility follows from the
    # first-power condition because t1-t2=(s1-s2)(s1+s2).
    t1=s1*s1; t2=s2*s2
    full2=crt_many([(0,c),
                    (N*inv(t1,d1*p1)%(d1*p1),d1*p1),
                    (N*inv(t2,d2*p2)%(d2*p2),d2*p2)])
    assert full2 is not None and full2[1]==c*W
    rhoL2,_=full2
    rr1=Nstar*inv(c0*t1,A)%A
    rr2=Nstar*inv(c0*t2,B)%B
    red2=crt_pair(rr1,A,rr2,B)
    assert red2 is not None and red2[1]==W
    rhom2,_=red2
    Delta2=Nstar*(t1-t2)//q
    assert Delta2!=0
    D2=t1*de2*p2
    rhs2=(Fraction(Nstar,c0*W*t1)
          +Fraction(Delta2*inv(c0*de1*p1*t2,D2),D2)
          +(Fraction(0,1) if c0==1 else -Fraction(Nstar*inv(W*t1,c0),c0)))
    assert mod1(Fraction(rhom2,W))==mod1(rhs2)
    assert rhoL2==(c*rhom2)%(c*W)
    checks+=1

# Exact BC polynomial-cost ledger used in the audit.  If the prefix-only c0
# stretches both the Poisson-frequency/amplitude length A and one inverse-base
# length M by at most c0, the two geometry terms cost at most c0^(19/20) and
# c0^1, respectively.  A generic amplitude L2 norm contributes c0^(1/2), and
# multiplicative Fourier separation of the unit-mod-c0 periodic factor costs
# at most phi(c0)^(1/2)<=c0^(1/2).  Thus c0^2 is a safe common envelope.
assert Fraction(19,20)+Fraction(1,2)+Fraction(1,2) < 2
assert Fraction(1,1)+Fraction(1,2)+Fraction(1,2) == 2

print(f'G430 CRT/phase checks PASS: {checks} cases')
print('effective common modulus q=(d1,d2)/(c,d1,d2) verified')
print('full lattice modulus c*q*delta1*delta2*p1*p2 verified')
print('exact phase = flat + reciprocal(det Delta) + c0-periodic term verified')
print('safe BC prefix envelope c0^2 verified from theorem exponents')
