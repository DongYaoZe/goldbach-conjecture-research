from fractions import Fraction
from math import gcd, tau, pi, cos, sin
import cmath

def inv(a,m):
    return pow(a % m,-1,m)

def kl(A,k,m):
    z=0j
    for x in range(1,m):
        if gcd(x,m)==1:
            z += cmath.exp(2j*pi*((A*x + k*inv(x,m))%m)/m)
    return z

# 1. Split selector: c=b(b+d), x=2b+d => x^2-d^2=4c, and converse b=(x-d)/2.
split_checks=0
for b in range(1,80):
    for d in range(-40,41):
        if b+d<=0: continue
        c=b*(b+d); x=2*b+d
        assert x*x-d*d==4*c
        assert (x-d)%2==0 and (x-d)//2==b
        split_checks += 1

# 2. Common-reciprocal CRT identity on coprime shifted levels.
crt_checks=0; maxerr=0.0
for b in range(2,35):
    for d in range(-15,16):
        a=b+d
        if a<=1 or gcd(a,b)!=1: continue
        # then d is automatically a unit mod a and b
        for A in range(1,8):
            for k in range(0,8):
                if gcd(A,a*b)!=1: continue
                lhs=kl((A*inv(d,a))%a,k,a)*kl((A*inv(d,b))%b,k,b)
                rhs=kl(A*d,k,a*b)
                err=abs(lhs-rhs); maxerr=max(maxerr,err)
                assert err < 2e-10, (a,b,d,A,k,lhs,rhs,err)
                crt_checks += 1

# 3. DFI additive phase separation is exact.
phase_checks=0; maxphase=0.0
for q in range(2,35):
    for r in range(1,q):
        if gcd(r,q)!=1: continue
        for s1,c1,s2,c2,d in [(2,3,5,2,1),(3,4,2,5,-2),(5,3,4,3,7),(7,2,3,5,-5)]:
            F=s1*c1-s2*c2-d
            lhs=cmath.exp(2j*pi*r*F/q)
            rhs=(cmath.exp(2j*pi*r*s1*c1/q)*
                 cmath.exp(-2j*pi*r*s2*c2/q)*
                 cmath.exp(-2j*pi*r*d/q))
            err=abs(lhs-rhs); maxphase=max(maxphase,err)
            assert err < 1e-12
            phase_checks += 1

# 4. Exact exponent ledger.
# #cells (d,k) = P^2 => Cauchy factor P.
# L1 sufficient unnormalized target P^(15/4-delta).
# Hence E^(1/2) <= P^(11/4-delta), E <= P^(11/2-2delta).
cells_half=Fraction(1,1)
l1_target=Fraction(15,4)
energy_target=2*(l1_target-cells_half)
assert energy_target==Fraction(11,2)
raw_energy=Fraction(6,1)
energy_gain=raw_energy-energy_target
assert energy_gain==Fraction(1,2) # plus 2 delta
same_b=Fraction(5,1)
assert energy_target-same_b==Fraction(1,2) # minus 2 delta
# fixed-c current theorem calibrations at c=P^2, (M,N)=(P,1)
bp=Fraction(39,16)
pascadi=Fraction(7,3)
weil=Fraction(2,1)
assert bp>weil and pascadi>weil
print('G643 CHECK PASS')
print('split-selector checks:',split_checks)
print('common-reciprocal CRT checks:',crt_checks,'max error',f'{maxerr:.3e}')
print('DFI phase-separation checks:',phase_checks,'max error',f'{maxphase:.3e}')
print('energy exponents: raw=6 target=11/2-2delta same-b=5; required raw-energy gain=1/2+2delta')
print('Cauchy: #cells^(1/2)=P, so L1 target 15/4-delta <=> energy target 11/2-2delta')
print('fixed-c calibration: Blomer-Pascadi=39/16, Pascadi factorable=7/3, direct Weil=2')
