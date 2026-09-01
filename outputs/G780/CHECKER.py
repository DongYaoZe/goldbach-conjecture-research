from math import gcd
from itertools import product


def is_squarefree(n):
    if n <= 0:
        return False
    p = 2
    while p*p <= n:
        if n % (p*p) == 0:
            return False
        p += 1
    return True


def legal(a,k,g,h,s,X,Yp):
    if min(a,k,g,h,s,X,Yp) <= 0:
        return False
    if gcd(a,k)!=1 or gcd(a,g)!=1 or gcd(k,h)!=1 or gcd(g,h)!=1:
        return False
    Xp = X + a*h*s
    Y = Yp + k*g*s
    E,E2,n,n2 = g*X,g*Xp,h*Y,h*Yp
    if not all(is_squarefree(v) for v in (E,E2,n,n2)):
        return False
    if gcd(E,n)!=1 or gcd(E2,n2)!=1:
        return False
    if gcd(a,E)!=1 or gcd(a,E2)!=1:
        return False
    if gcd(k,n)!=1 or gcd(k,n2)!=1:
        return False
    return True

cases=0
opp_integral=0
opp_legal=0
bad=[]
examples=[]
for a,k,g,h,s,X,Yp in product(range(1,6),range(1,6),range(1,6),range(1,6),range(1,5),range(1,25),range(1,25)):
    if not legal(a,k,g,h,s,X,Yp):
        continue
    cases += 1
    P=a*k*g*h
    Cminus=k*g*X + a*h*Yp
    z=k*g*X-a*h*Yp
    # opposite discriminant sign reconstruction
    numX=Cminus-z
    numY=Cminus+z
    if numX%(2*k*g) or numY%(2*a*h):
        continue
    X2=numX//(2*k*g)
    Yp2=numY//(2*a*h)
    opp_integral += 1
    if legal(a,k,g,h,s,X2,Yp2):
        opp_legal += 1
        if not (a==k==g==h==1):
            bad.append((a,k,g,h,s,X,Yp,X2,Yp2))
        if len(examples)<8:
            examples.append((a,k,g,h,s,X,Yp,X2,Yp2,z))

print(f'physical_cases={cases}')
print(f'opposite_root_integral={opp_integral}')
print(f'opposite_root_legal={opp_legal}')
print(f'counterexamples_to_only_akgh1={len(bad)}')
print('sample_both_legal=',examples)
assert not bad
print('orientation_lemma_diagnostic=PASS')
