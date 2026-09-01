from fractions import Fraction
from math import gcd


def mobius(n):
    x=n
    mu=1
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            mu=-mu
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        mu=-mu
    return mu


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def rad(n):
    r=1
    p=2
    x=n
    while p*p<=x:
        if x%p==0:
            r*=p
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        r*=x
    return r


def phi(n):
    if n==1:
        return 1
    out=n
    p=2
    x=n
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        out=out//x*(x-1)
    return out


def W(x):
    return Fraction(1,1) if abs(x) <= 1 else Fraction(0,1)


def k_range(C,d,rho,R):
    lo=(rho-R)*d/C
    hi=(rho+R)*d/C
    return range(int(lo)-4,int(hi)+5)


def direct(C,R,rho,Y=None):
    s=Fraction(0,1)
    for d in divisors(C):
        mu=mobius(d)
        if mu==0:
            continue
        if Y is not None and not (d < Y):
            continue
        inner=Fraction(0,1)
        for k in k_range(C,d,rho,R):
            inner += W(Fraction(rho*d-k*C,R*d))
        s += Fraction(mu,d)*inner
    return C*s


def orbit_coeff(P,r,Y=None):
    if P%r:
        return Fraction(0,1)
    mr=mobius(r)
    if mr==0:
        return Fraction(0,1)
    s=Fraction(0,1)
    for e in divisors(P//r):
        if mobius(e)==0 or gcd(e,r)!=1:
            continue
        if Y is not None and not (r*e < Y):
            continue
        s += Fraction(mobius(e),e)
    return Fraction(mr,r)*s


def compressed(C,R,rho,Y=None):
    P=rad(C)
    s=Fraction(0,1)
    for r in divisors(P):
        if mobius(r)==0:
            continue
        if Y is not None and not (r < Y):
            continue
        A=orbit_coeff(P,r,Y)
        if A==0:
            continue
        inner=Fraction(0,1)
        residues=[0] if r==1 else [a for a in range(r) if gcd(a,r)==1]
        for a in residues:
            for ell in range(-4,5):
                center=Fraction(C*a,r)+C*ell
                inner += W((Fraction(rho,1)-center)/R)
        s += A*inner
    return C*s


def full_closed_coeff(C,r):
    P=rad(C)
    return Fraction(mobius(r)*phi(P//r),P)

cases=0
for C in range(6,81):
    for R in (2,3,5):
        step=max(1,C//11)
        for rho in range(-C//2,C//2+1,step):
            assert direct(C,R,rho,None)==compressed(C,R,rho,None)
            for Y in (3,5,8,13):
                assert direct(C,R,rho,Y)==compressed(C,R,rho,Y)
            cases+=1
print('PASS reduced-rational orbit reindexing',cases)

coeff_cases=0
for C in range(2,200):
    P=rad(C)
    for r in divisors(P):
        if mobius(r)==0:
            continue
        assert orbit_coeff(P,r,None)==full_closed_coeff(C,r)
        coeff_cases+=1
print('PASS full orbit coefficient formula',coeff_cases)

rough_cases=0
for C in (77,91,143,187,221,323):
    R=3
    Y=7
    P=rad(C)
    assert all(P%p for p in range(2,Y))
    for rho in range(-R,R+1):
        got=direct(C,R,rho,Y)
        want=C*W(Fraction(rho,R))
        assert got==want,(C,rho,got,want)
        rough_cases+=1
print('PASS Y-rough central identity',rough_cases)

sep_cases=0
for Z in range(3,13):
    fr=[]
    for r in range(1,Z):
        residues=[0] if r==1 else [a for a in range(r) if gcd(a,r)==1]
        for a in residues:
            fr.append((Fraction(a,r),r,a))
    for i in range(len(fr)):
        for j in range(i+1,len(fr)):
            x,r,a=fr[i]
            y,s,b=fr[j]
            if x==y:
                continue
            dist=abs(x-y)
            dist=min(dist,1-dist)
            if dist==0:
                continue
            assert dist >= Fraction(1,r*s)
            sep_cases+=1
print('PASS Farey separation',sep_cases)

print('G891 DIAGNOSTIC PASS')
