#!/usr/bin/env python3
"""Exact/finite diagnostics for G849. Diagnostic only; asymptotic theorem uses analytic proof."""
from fractions import Fraction
from math import gcd, log
import math


def mobius_squarefree(n):
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; k+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: k+=1
    return -1 if k%2 else 1


def phi(n):
    out=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0: x//=p
        p+=1
    if x>1: out=out//x*(x-1)
    return out


def phi2(n):
    out=1; x=n; p=2
    while p*p<=x:
        if x%p==0:
            if p>2: out*=p-2
            while x%p==0: x//=p
        p+=1
    if x>1 and x>2: out*=x-2
    return out


def lcm(a,b): return a//gcd(a,b)*b


def antiderivative(t):
    return math.log(t)-math.log(1.0-t)+1.0/(1.0-t)

# Threshold/integral identities.
for a in [1.05,1.2,1.5,1.768,1.880577423557,1.95,1.999]:
    beta=(a-1.0)/a
    c=1.0/(a-1.0)
    assert 0.0 < beta < 0.5
    assert abs(beta*(c+1.0)-1.0) < 2e-14
    assert abs((1.0-beta)-beta*c) < 2e-14
    closed=antiderivative(0.5)-antiderivative(beta)
    assert abs(closed-(2.0-a-math.log(a-1.0))) < 2e-13

# Local Selberg algebra / Euler factor.
for p in [3,5,7,11,101,1009]:
    rho=Fraction(p,p-1)
    h=rho/(p-rho)
    assert h == Fraction(1,p-2)
    lhs=(Fraction(1,1)+Fraction(1,p-2))*(Fraction(p-1,p))
    rhs=Fraction((p-1)*(p-1),p*(p-2))
    assert lhs == rhs

# Exact Selberg diagonalization on a finite squarefree prime universe P={3,5,7}.
primes=[3,5,7]
divs=[1]
for p in primes:
    divs += [d*p for d in list(divs)]
divs=sorted(set(divs))
lam={d: Fraction(((d*7)%11)-5, 7) for d in divs}
lam[1]=Fraction(1,1)
Q=Fraction(0,1)
for d in divs:
    for e in divs:
        Q += lam[d]*lam[e]/phi(lcm(d,e))
y={delta: sum((lam[d]/phi(d) for d in divs if d%delta==0), Fraction(0,1)) for delta in divs}
Qdiag=sum((Fraction(phi2(delta),1)*y[delta]*y[delta] for delta in divs), Fraction(0,1))
assert Q == Qdiag

# Exact optimal y and inversion: Q_min=1/L and lambda_1=1.
L=sum((Fraction(1,phi2(d)) for d in divs), Fraction(0,1))
yopt={d: Fraction(mobius_squarefree(d),phi2(d))/L for d in divs}
lamopt={d: Fraction(phi(d),1)*sum((Fraction(mobius_squarefree(delta//d),1)*yopt[delta] for delta in divs if delta%d==0), Fraction(0,1)) for d in divs}
assert lamopt[1] == 1
Qopt=Fraction(0,1)
for d in divs:
    for e in divs:
        Qopt += lamopt[d]*lamopt[e]/phi(lcm(d,e))
assert Qopt == 1/L
assert all(abs(x) <= 1 for x in lamopt.values())

# For a squarefree m supported on P, exactly 3^omega(m) ordered divisor-pairs have lcm m.
for m in divs:
    om=sum(1 for p in primes if m%p==0)
    pairs=sum(1 for d in divs for e in divs if lcm(d,e)==m)
    assert pairs == 3**om

# Numerical quadrature sanity check for the geometric integral.
def simpson(f,a,b,n=20000):
    if n%2: n+=1
    h=(b-a)/n
    s=f(a)+f(b)
    for j in range(1,n):
        s += (4 if j%2 else 2)*f(a+j*h)
    return s*h/3.0

for a in [1.2,1.5,1.768,1.880577423557,1.95]:
    beta=(a-1.0)/a
    val=simpson(lambda t:1.0/(t*(1.0-t)**2), beta, 0.5)
    assert abs(val-(2.0-a-math.log(a-1.0))) < 2e-10

print('PASS threshold and low-branch exponent identities')
print('PASS local density h(p)=1/(p-2) and Euler-factor identity')
print('PASS exact finite Selberg diagonalization Q=sum phi2*y^2')
print('PASS exact finite optimizer Q_min=1/L, lambda_1=1, |lambda_d|<=1')
print('PASS lcm pair count = 3^omega(m)')
print('PASS coefficient integral = 2-a-log(a-1)')
print('sample K8(1.880577423557)=',8.0*(2.0-1.880577423557-math.log(1.880577423557-1.0)))
