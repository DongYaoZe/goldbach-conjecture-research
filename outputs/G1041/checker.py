#!/usr/bin/env python3
"""G1041 normalization diagnostics only; not an infinite proof."""
import cmath
import math


def dft(v):
    M=len(v)
    return [sum(v[k]*cmath.exp(-2j*math.pi*k*xi/M) for k in range(M)) for xi in range(M)]


def check_projection():
    S=[complex(2,-1), complex(-1,3), complex(4,2), complex(0,-2), complex(3,1), complex(-2,0), complex(1,-4)]
    J=len(S)
    Z=sum(S)
    C=[z-Z/J for z in S]
    Sh=dft(S); Ch=dft(C)
    assert abs(Sh[0]-Z)<1e-12
    assert abs(sum(C))<1e-12
    assert abs(Ch[0])<1e-12
    for xi in range(1,J):
        assert abs(Ch[xi]-Sh[xi])<1e-10
    centered=sum(abs(z)**2 for z in C)
    freq=sum(abs(Sh[xi])**2 for xi in range(1,J))/J
    assert abs(centered-freq)<1e-10
    total=sum(abs(z)**2 for z in S)
    assert abs(total-(abs(Z)**2/J+centered))<1e-10
    defect=J*total-sum(abs(Sh[xi])**2 for xi in range(1,J))
    assert abs(defect-abs(Z)**2)<1e-9
    print('PASS zero-mode projection / centered covariance / defect identity')


def check_character_nesting():
    q=11
    A=3
    primitive=2
    log={}
    x=1
    for m in range(q-1):
        log[x]=m
        x=(x*primitive)%q
    def eq(y):
        return cmath.exp(2j*math.pi*(y%q)/q)
    def chi(j,x):
        return cmath.exp(2j*math.pi*j*log[x%q]/(q-1))
    def tau(j):
        return sum(chi(j,y)*eq(y) for y in range(1,q))
    def K(x):
        return eq(A*pow(x,-1,q))+1/(q-1)

    xs=[1,2,3,4,5,6,7]
    coeff=[1,-2,1,3,-1,2,-3]
    direct=sum(c*K(x) for c,x in zip(coeff,xs))
    transformed=0j
    for j in range(1,q-1):
        inner=sum(c*chi(j,x) for c,x in zip(coeff,xs))
        transformed += tau(j)*chi(j,A).conjugate()*inner
    transformed /= (q-1)
    err=abs(direct-transformed)
    assert err<1e-10
    print('PASS scale-zero mode = nonprincipal-character aggregate; error=',err)


if __name__=='__main__':
    check_projection()
    check_character_nesting()
    print('ALL_G1041_DIAGNOSTIC_CHECKS_PASSED')
