from __future__ import annotations
import math

# G907 diagnostic only.  This is finite numerical evidence, not a proof of Goldbach.
# Composite Simpson with deterministic subdivisions, standard library only.
N_INNER = 800
N_OUTER = 800
TARGET = 1.9728

def simpson(f, a, b, n):
    if b <= a:
        return 0.0
    if n % 2:
        n += 1
    h = (b-a)/n
    s = f(a) + f(b)
    for i in range(1,n):
        s += (4.0 if i % 2 else 2.0)*f(a+i*h)
    return s*h/3.0

def hfun(u):
    if u <= 2.0:
        return 0.0
    if u <= 4.0 + 1e-12:
        return math.log(u-1.0)/u
    raise ValueError(('h argument beyond audited [0,4] range',u))

def theta_repaired(s):
    return min((1+s)/2.0, (32-34*s)/39.0, 57.0/64.0-1.5*s)

def theta_pascadi(s):
    return min((1+s)/2.0, (2-3*s)/2.0)

def delta_L(L, theta, shi):
    slo=max(1.0/9.0,2.0*L-1.0)
    if slo >= shi:
        return 0.0
    def integrand(s):
        return 4.0*(hfun(theta(s)/s-1.0)-hfun(L/s-1.0))/(s*s)
    return simpson(integrand,slo,shi,N_INNER)

def K(a, theta, shi):
    U=1.0/a
    K0=4.0*(2.0-a-math.log(a-1.0))
    E=simpson(lambda L: delta_L(L,theta,shi)/(L*(1.0-L)),0.5,U,N_OUTER)
    return K0-E,E

cases=[
    ('repaired-current', theta_repaired, 19.0/96.0, [1.751]),
    # Hypothetical only: Pascadi fixed-residue theta transplanted to the same
    # growing-residue prime-prime/lower-sieve interface.  theta_P(s)>3s until s<1/5.
    ('pascadi-large-residue-hypothesis', theta_pascadi, 1.0/5.0,
     [1.75095,1.75096,1.75097,1.751]),
]
for name,theta,shi,vals in cases:
    print(name,'s_upper=',repr(shi))
    for a in vals:
        kval,E=K(a,theta,shi)
        print(f'a={a:.8f} K={kval:.12f} E={E:.12f} K-1.9728={kval-TARGET:+.12f}')
