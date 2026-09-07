from fractions import Fraction
from math import gcd, isclose, cos, sin, pi
import random


def divisors(n):
    out=[]
    for d in range(1,int(n**0.5)+1):
        if n%d==0:
            out.append(d)
            if d*d!=n: out.append(n//d)
    return sorted(out)


def mobius(n):
    if n==1: return 1
    p=2; cnt=0; m=n
    while p*p<=m:
        if m%p==0:
            m//=p; cnt+=1
            if m%p==0: return 0
            while m%p==0: m//=p
        p += 1 if p==2 else 2
    if m>1: cnt+=1
    return -1 if cnt%2 else 1


def phi(n):
    ans=n; m=n; p=2
    while p*p<=m:
        if m%p==0:
            ans-=ans//p
            while m%p==0: m//=p
        p += 1 if p==2 else 2
    if m>1: ans-=ans//m
    return ans


def tau(n):
    return len(divisors(abs(n)))


def ram_div(c,n):
    g=gcd(c,abs(n))
    return sum(d*mobius(c//d) for d in divisors(g))


def ram_brute(c,n):
    z=0j
    for h in range(c):
        if gcd(h,c)==1:
            a=2*pi*h*n/c
            z += complex(cos(a),sin(a))
    return z

random.seed(1079)

# 1. all-sector LCM resonance identity, including noncoprime circle moduli
checks=0
for _ in range(20000):
    c1=random.randint(1,80); c2=random.randint(1,80)
    q1=random.randint(1,80); q2=random.randint(1,80)
    hs1=[h for h in range(1,c1+1) if gcd(h,c1)==1]
    hs2=[h for h in range(1,c2+1) if gcd(h,c2)==1]
    h1=random.choice(hs1); h2=random.choice(hs2); m=random.randint(-6,6)
    d=gcd(c1,c2); L=c1*c2//d
    nu=h1*q1*(c2//d)-h2*q2*(c1//d)+m*L
    lhs=Fraction(m,1)+Fraction(h1*q1,c1)-Fraction(h2*q2,c2)
    assert lhs==Fraction(nu,L)
    checks+=1
print('PASS all-sector lcm resonance identities',checks)

# 2. Ramanujan primitive sum/divisor identity and c_c(0)=phi(c)
checks=0
for c in range(1,90):
    assert ram_div(c,0)==phi(c)
    for n in range(-15,16):
        z=ram_brute(c,n)
        r=ram_div(c,n)
        assert abs(z.real-r)<1e-8 and abs(z.imag)<1e-8
        checks+=1
print('PASS Ramanujan primitive/divisor identities',checks)

# 3. physical dummy quotient uniqueness
checks=0
for _ in range(10000):
    r0=random.randint(-100,100)
    q1=random.randint(1,100); q2=random.randint(1,100)
    X1=q1*r0; X2=q2*r0
    hits=[x for x in range(r0-8,r0+9) if X1-q1*x==0 and X2-q2*x==0]
    assert hits==[r0]
    checks+=1
print('PASS physical-first dummy quotient uniqueness',checks)

# 4. dyadic weighted-gcd bound sum_{C<=c<2C} gcd(c,M)/c <= 3 tau(M)
checks=0; max_ratio=0.0
for _ in range(30000):
    C=random.randint(1,150)
    M=random.randint(1,100000)
    s=sum(gcd(c,M)/c for c in range(C,2*C))
    rhs=3*tau(M)
    assert s <= rhs + 1e-12
    max_ratio=max(max_ratio,s/rhs)
    checks+=1
print('PASS dyadic weighted-gcd bounds',checks,'max_ratio',round(max_ratio,6))

# 5. identity coefficient is product phi(c1)phi(c2); every nonzero t has nonzero physical delta arguments
checks=0
for _ in range(10000):
    c1=random.randint(1,100); c2=random.randint(1,100)
    q1=random.randint(1,100); q2=random.randint(1,100)
    assert ram_div(c1,0)*ram_div(c2,0)==phi(c1)*phi(c2)
    t=random.choice([u for u in range(-20,21) if u])
    assert q1*t != 0 and q2*t != 0
    checks+=1
print('PASS physical identity/offidentity algebra',checks)

# 6. exponent conversion: kappa<1/12 implies Q^-1 <= K^-6 at fixed powers
for num in range(1,12):
    kappa=Fraction(num,144)  # < 1/12 for num<=11? 11/144<1/12 is false; restrict below
    if kappa >= Fraction(1,12):
        continue
    exponent=Fraction(1,2)/kappa
    assert exponent > 6
print('PASS strict-M1 exponent conversion Q^-1 is stronger than K^-6')

print('G1079_CHECKER=PASS')
