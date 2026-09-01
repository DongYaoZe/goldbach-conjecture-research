from fractions import Fraction
import math

# G808 finite/dense diagnostic only.  It does not prove any analytic theorem.
a = Fraction(221,125)
tau = (a-1)/a

def theta(s: float) -> float:
    return min((1+s)/2, (32-34*s)/39, 57/64-1.5*s)

n = 1_002_001
rho0=float(tau)
rho1=0.5
mx1=(-1,None)
mx2=(-1,None)
mnratio=(99,None)
mndiff=(99,None)
for i in range(n):
    rho=rho0+(rho1-rho0)*i/(n-1)
    L=1-rho
    slo=max(1/9,2*L-1)
    shi=19/96
    # theta is piecewise linear; include endpoints and its in-range kink s=25/128.
    candidates=[slo, shi]
    kink=25/128
    if slo <= kink <= shi:
        candidates.append(kink)
    for s in candidates:
        th=theta(s)
        v1=th+rho/2
        v2=th+(1-rho)/2
        rat=th/s-1
        dif=th-L
        if v1>mx1[0]: mx1=(v1,(rho,s,th))
        if v2>mx2[0]: mx2=(v2,(rho,s,th))
        if rat<mnratio[0]: mnratio=(rat,(rho,s,th))
        if dif<mndiff[0]: mndiff=(dif,(rho,s,th))

upper=Fraction(182658044,92726625)
target=Fraction(1233,625)
gap=target-upper
freeze_u=(Fraction(1,2)-2*Fraction(19,96))/Fraction(19,96)
print('G808 diagnostic grid (NON-PROOF)')
print(f'points={n}')
print('rho range=[96/221,0.5]')
print('s range=[max(1/9,2L-1),19/96]')
print(f'max theta(s)+rho/2 = {mx1[0]:.12f} at {mx1[1]} (must be <1 for crude prime-power repair)')
print(f'max theta(s)+(1-rho)/2 = {mx2[0]:.12f} at {mx2[1]} (must be <1)')
print(f'min theta(s)/s-1 = {mnratio[0]:.12f} at {mnratio[1]}')
print(f'min theta(s)-L = {mndiff[0]:.12f} at {mndiff[1]} (boundary can be 0 before endpoint margins)')
print(f'final rational upper={upper.numerator}/{upper.denominator}={float(upper):.12f}')
print(f'target={target.numerator}/{target.denominator}={float(target):.12f}')
print(f'gap={gap.numerator}/{gap.denominator}={float(gap):.12f}')
print(f'freeze-lemma worst illustrative residual sieve parameter at L=1/2,s=19/96: {float(freeze_u):.12f} = {freeze_u}')
print('log inequalities used by Bado:')
print(' log(23/18)-6/25 =', math.log(23/18)-6/25)
print(' log(89/74)-9/50 =', math.log(89/74)-9/50)
print(' log(125/96)-33/125 =', math.log(125/96)-33/125)
