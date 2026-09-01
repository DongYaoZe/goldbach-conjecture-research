#!/usr/bin/env python3
"""Finite diagnostics for G849.  Diagnostic only; not proof of any asymptotic theorem."""
import math


def antiderivative(t):
    return math.log(t) - math.log(1.0 - t) + 1.0/(1.0-t)


def integral_closed(a):
    beta=(a-1.0)/a
    return antiderivative(0.5)-antiderivative(beta)


def coefficient(a):
    return 8.0*(2.0-a-math.log(a-1.0))

for a in [1.05,1.2,1.5,1.768,1.880577423557,1.95,1.999]:
    beta=(a-1.0)/a
    c=1.0/(a-1.0)
    assert 0.0 < beta < 0.5
    assert abs(beta*(c+1.0)-1.0) < 2e-14
    assert abs(integral_closed(a)-(2.0-a-math.log(a-1.0))) < 2e-13
    # threshold equality in exponent form: r=N^beta gives N/r=r^c
    assert abs((1.0-beta)-beta*c) < 2e-14

for p in [3,5,7,11,101,1009]:
    rho=p/(p-1.0)
    h=rho/(p-rho)
    assert abs(h-1.0/(p-2.0)) < 1e-14
    lhs=(1.0+1.0/(p-2.0))*(1.0-1.0/p)
    rhs=1.0/(1.0-1.0/(p-1.0)**2)
    assert abs(lhs-rhs) < 1e-13

# Numerical quadrature sanity check for the coefficient integral.
def simpson(f,a,b,n=200000):
    if n%2: n+=1
    h=(b-a)/n
    s=f(a)+f(b)
    for j in range(1,n):
        s += (4 if j%2 else 2)*f(a+j*h)
    return s*h/3.0

for a in [1.2,1.5,1.768,1.880577423557,1.95]:
    beta=(a-1.0)/a
    val=simpson(lambda t: 1.0/(t*(1.0-t)**2), beta, 0.5, 20000)
    assert abs(val-(2.0-a-math.log(a-1.0))) < 2e-10

print('PASS threshold beta=(a-1)/a and low-branch exponent beta(c+1)=1')
print('PASS Selberg local-density algebra h(p)=1/(p-2) and Euler-factor identity')
print('PASS coefficient integral = 2-a-log(a-1)')
print('sample K8(1.880577423557)=', coefficient(1.880577423557))
