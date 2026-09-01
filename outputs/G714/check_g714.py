from __future__ import annotations
import random
from math import gcd

random.seed(7142026)


def lam(n: int) -> int:
    assert n >= 1
    x=n; parity=0; p=2
    while p*p<=x:
        while x%p==0:
            x//=p; parity^=1
        p += 1 if p==2 else 2
    if x>1: parity^=1
    return -1 if parity else 1


def check_case(a,g,h,s,k,X,Y):
    Xp = X + a*h*s
    Yp = Y - k*g*s
    if min(X,Xp,Y,Yp) <= 0:
        return False
    c2 = k*g*X + a*h*Y
    D = a*h*k*g
    M = X*Yp
    Mp = Xp*Y
    assert M + c2*s == Mp
    z = k*g*(X+Xp)-c2
    assert z == c2-a*h*(Y+Yp)
    Delta = (c2-D*s)**2 - 4*D*M
    assert Delta == z*z
    assert (c2+D*s)**2 - 4*D*Mp == z*z
    # exact inverse from signed z
    nums = {
        'X': c2-D*s+z,
        'Xp': c2+D*s+z,
        'Yp': c2-D*s-z,
        'Y': c2+D*s-z,
    }
    assert nums['X'] == 2*k*g*X
    assert nums['Xp'] == 2*k*g*Xp
    assert nums['Yp'] == 2*a*h*Yp
    assert nums['Y'] == 2*a*h*Y
    X2 = nums['X']//(2*k*g)
    Xp2 = nums['Xp']//(2*k*g)
    Yp2 = nums['Yp']//(2*a*h)
    Y2 = nums['Y']//(2*a*h)
    assert (X2,Xp2,Y2,Yp2)==(X,Xp,Y,Yp)
    assert M == ((c2-D*s)**2-z*z)//(4*D)
    assert Mp == ((c2+D*s)**2-z*z)//(4*D)
    # four unit-slope Liouville factors reproduce primitive two-Liouville sign
    Ls = [c2-D*s+z, c2-D*s-z, c2+D*s+z, c2+D*s-z]
    assert min(Ls)>0
    lhs = lam(M)*lam(Mp)
    rhs = 1
    for v in Ls: rhs *= lam(v)
    assert lhs == rhs
    # unsigned discriminant has at most two algebraic branches; signed z fixes one.
    branches=[]
    for zz in sorted(set([z,-z])):
        nX=c2-D*s+zz; nXp=c2+D*s+zz; nYp=c2-D*s-zz; nY=c2+D*s-zz
        if nX%(2*k*g) or nXp%(2*k*g) or nYp%(2*a*h) or nY%(2*a*h):
            continue
        q=(nX//(2*k*g),nXp//(2*k*g),nY//(2*a*h),nYp//(2*a*h))
        if min(q)>0:
            branches.append((zz,q))
    assert len(branches)<=2
    assert any(zz==z and q==(X,Xp,Y,Yp) for zz,q in branches)
    # Fixed (g,h,k,s,c2) primitive-fibre step: X -> X+ah, Y -> Y-kg.
    X3=X+a*h; Xp3=Xp+a*h; Y3=Y-k*g; Yp3=Yp-k*g
    if min(X3,Xp3,Y3,Yp3)>0:
        z3=k*g*(X3+Xp3)-c2
        assert z3-z == 2*D
    return True

count=0
for _ in range(20000):
    a=random.randint(1,8)
    g=random.randint(1,8)
    h=random.randint(1,8)
    if gcd(g,h)!=1: continue
    s=random.choice([i for i in range(-5,6) if i])
    k=random.randint(1,12)
    X=random.randint(5,80)
    Y=random.randint(5,120)
    if check_case(a,g,h,s,k,X,Y):
        count += 1

assert count >= 3000
print(f'PASS G714 quadratic discriminant / signed inverse: {count} populated cases')
print('PASS exact four unit-slope Liouville factorization')
print('PASS unsigned square coordinate multiplicity <= 2; signed coordinate multiplicity = 1')
