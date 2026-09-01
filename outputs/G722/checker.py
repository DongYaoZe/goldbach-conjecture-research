from fractions import Fraction
from math import gcd
import cmath, random

def inv(a,m): return pow(a,-1,m)

def bc_head(beta): return Fraction(1,2)+Fraction(19,20)*beta

def bc_terms(beta):
    return [Fraction(1,2)+beta-Fraction(1,16),
            Fraction(1,2)+beta/Fraction(2,1)+Fraction(3,16),
            Fraction(23,40)+Fraction(4,5)*beta,
            Fraction(13,20)*(1+beta)]

def dfi2(beta): return Fraction(53,48)*beta+Fraction(7,16)

b0,b1=Fraction(9,16),Fraction(7,12)
assert max(bc_terms(b0))==bc_terms(b0)[2]
assert max(bc_terms(b1))==bc_terms(b1)[2]
assert bc_terms(b0)[2]-1==Fraction(1,40)
assert bc_terms(b1)[2]-1==Fraction(1,24)
assert bc_head(b0)-1==Fraction(11,320)
assert bc_head(b1)-1==Fraction(13,240)
assert Fraction(39,40)-b0==Fraction(33,80)
assert Fraction(39,40)-b1==Fraction(47,120)
assert Fraction(95,96)-b0==Fraction(41,96)
assert Fraction(95,96)-b1==Fraction(13,32)
assert Fraction(15,16)-b0==Fraction(3,8)
assert Fraction(15,16)-b1==Fraction(17,48)

phase_cases=0; max_phase_err=0.0
for n in [101,103,107,109,127,131,137,139]:
    for q1 in range(7,28):
        for q2 in range(29,53):
            if gcd(q1,q2)!=1 or gcd(q1,n)>1 or gcd(q2,n)>1: continue
            for h1 in range(1,8):
                for k in range(-2,3):
                    num=h1*q2+k*n
                    if num%q1: continue
                    h2=num//q1
                    if not (1<=h2<=12): continue
                    N0=17
                    lhs1=cmath.exp(2j*cmath.pi*((-N0*h1*inv(q1,n)/n)+(N0*h1/(q1*n))))
                    rhs1=cmath.exp(2j*cmath.pi*(N0*h1*inv(n,q1)/q1))
                    modpair=cmath.exp(2j*cmath.pi*((-N0*h1*inv(q1,n)+N0*h2*inv(q2,n))/n))
                    arch=cmath.exp(2j*cmath.pi*(N0/n*(h1/q1-h2/q2)))
                    target=cmath.exp(-2j*cmath.pi*N0*k/(q1*q2))
                    err=max(abs(lhs1-rhs1),abs(modpair-1),abs(arch-target))
                    max_phase_err=max(max_phase_err,err); phase_cases+=1
assert max_phase_err<2e-11

proj_cases=0; energy_cases=0; max_parseval_err=0.0
for n in [101,103,107]:
    H=10; qs=list(range(9,20)); rng=random.Random(n)
    coeff={(h,q):complex(rng.uniform(-1,1),rng.uniform(-1,1)) for h in range(1,H+1) for q in qs}
    buckets={}
    for (h,q),z in coeff.items():
        t=(h*inv(q,n))%n
        buckets[t]=buckets.get(t,0j)+z
    direct=sum(abs(z)**2 for z in buckets.values())
    fourier=0.0
    for x in range(n):
        s=sum(z*cmath.exp(2j*cmath.pi*x*((h*inv(q,n))%n)/n) for (h,q),z in coeff.items())
        fourier += abs(s)**2/n
    max_parseval_err=max(max_parseval_err,abs(direct-fourier)); energy_cases+=1
    items=list(coeff)
    for h1,q1 in items[:45]:
        for h2,q2 in items[45:90]:
            lhs=((h2*q1-h1*q2)%n)==0
            rhs=((h1*inv(q1,n)-h2*inv(q2,n))%n)==0
            assert lhs==rhs; proj_cases+=1
assert max_parseval_err<1e-8

print('G722 diagnostics PASS')
print('phase_cases=',phase_cases,'max_phase_error=',f'{max_phase_err:.3e}')
print('projective_equivalence_cases=',proj_cases)
print('parseval_cases=',energy_cases,'max_parseval_error=',f'{max_parseval_err:.3e}')
print('BC headline absolute excess endpoints=',bc_head(b0)-1,bc_head(b1)-1)
print('BC proof E3 absolute excess endpoints=',bc_terms(b0)[2]-1,bc_terms(b1)[2]-1)
print('DFI Thm2 absolute exponents=',dfi2(b0),dfi2(b1))
print('BC determinant error/main power=',Fraction(39,40)-b1,'to',Fraction(39,40)-b0)
print('DFI determinant error/main power=',Fraction(95,96)-b1,'to',Fraction(95,96)-b0)
print('joint-hard-prime BC benchmark deficit=',Fraction(15,16)-b1,'to',Fraction(15,16)-b0)
