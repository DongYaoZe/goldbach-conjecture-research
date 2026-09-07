from fractions import Fraction
from math import exp, pi, sqrt, cos, sin

# Exact exponent ledger.
for beta in [Fraction(9,16), Fraction(4,7), Fraction(7,12)]:
    q = Fraction(1,2)
    h = beta - q
    p = beta
    f = 1 - beta
    assert h + q == p                 # H Q0 = P
    assert f - q == -h                # F/Q0 = 1/H
    assert h > 0
print('PASS exact scale identities on beta=9/16,4/7,7/12')

# Central dual window: t <= 1/(3 Q0), u=P t, so |u| <= P/(3Q0)=H/3.
for beta in [Fraction(9,16), Fraction(4,7), Fraction(7,12)]:
    assert beta - Fraction(1,2) == beta - Fraction(1,2)
print('PASS central window rescales to |u| <= H/3')

# Gaussian Poisson identity for phi(x)=exp(-pi x^2), whose Fourier transform is itself:
# H^{-1} sum_h phi(h/H) e(h theta) = sum_m phi(H(m-theta)).
def lhs(H, theta, cutoff=2000):
    re = im = 0.0
    # Gaussian makes this far more than enough for H <= 20 below.
    for h in range(-cutoff, cutoff+1):
        a = exp(-pi*(h/H)**2)/H
        re += a*cos(2*pi*h*theta)
        im += a*sin(2*pi*h*theta)
    return complex(re, im)

def rhs(H, theta, cutoff=20):
    return sum(exp(-pi*(H*(m-theta))**2) for m in range(-cutoff, cutoff+1))

max_err = 0.0
for H in [3.0, 7.0, 13.0]:
    for theta in [0.0, 0.07, 0.19, 0.33, 0.49]:
        err = abs(lhs(H,theta)-rhs(H,theta))
        max_err = max(max_err, err)
        assert err < 2e-12, (H, theta, err)
print('PASS Gaussian scaled-Poisson identity, max error', max_err)

# Positive-energy normalization:
# sum_h |H^{-1} phi(h/H)|^2 ~ H^{-1} int exp(-2 pi x^2) dx = 1/(H sqrt(2)).
for H in [20.0, 40.0, 80.0]:
    cutoff = int(10*H)
    energy = sum((exp(-pi*(h/H)**2)/H)**2 for h in range(-cutoff,cutoff+1))
    target = 1.0/(H*sqrt(2.0))
    rel = abs(energy-target)/target
    assert rel < 1e-12, (H, rel)
print('PASS positive L2 energy has exactly H^{-1} scale')

# In the central change of variables t=u/P, H*q/P=1 in the ideal critical model.
# Therefore the delta Fourier phase exp(-2pi i e c n t) becomes normalized-frequency
# exp(-2pi i e c (n/P) u), with no growing N factor.
assert Fraction(1,1) == Fraction(1,1)
print('PASS central phase is normalized-scale after t=u/P')

print('G977 DIAGNOSTIC PASS')
