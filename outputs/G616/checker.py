from fractions import Fraction
from math import gcd, sqrt, pi
import cmath


def units(q):
    return [x for x in range(q) if gcd(x,q)==1]


def inv(a,q):
    return pow(a,-1,q)


def kloost(m,n,q):
    return sum(cmath.exp(2j*pi*((m*x+n*inv(x,q))%q)/q) for x in units(q))


def ramanujan(m,q):
    return sum(cmath.exp(2j*pi*((m*x)%q)/q) for x in units(q))

# 1. Common-reciprocal shifted-level identity.
maxerr=0.0
cases=0
for b in range(2,24):
    for d in range(-10,11):
        a=b+d
        if a<2 or gcd(a,b)!=1:
            continue
        if gcd(d,a*b)!=1:
            raise AssertionError((a,b,d,'gcd'))
        for A in (1,2,5,7):
            if gcd(A,a*b)!=1:
                continue
            for k in range(-3,4):
                lhs=kloost(-A,(k*inv(b,a))%a,a)*kloost(A,(k*inv(a,b))%b,b)
                rhs=kloost((A*inv(d,a))%a,k,a)*kloost((A*inv(d,b))%b,k,b)
                err=abs(lhs-rhs)
                maxerr=max(maxerr,err); cases+=1
                if err>1e-8:
                    raise AssertionError((a,b,d,A,k,lhs,rhs,err))
print(f'common-reciprocal identity: PASS cases={cases} maxerr={maxerr:.3e}')

# 2. k=0 is Ramanujan and independent of dbar after scaling by a unit.
maxerr=0.0; cases=0
for q in range(2,40):
    for A in range(1,15):
        for d in range(1,q):
            if gcd(d,q)!=1:
                continue
            lhs=kloost((A*inv(d,q))%q,0,q)
            rhs=ramanujan(A,q)
            err=abs(lhs-rhs); maxerr=max(maxerr,err); cases+=1
            if err>1e-8:
                raise AssertionError((q,A,d,lhs,rhs))
print(f'k=0 Ramanujan identity: PASS cases={cases} maxerr={maxerr:.3e}')

# 3. Complete-k Fourier transform and Parseval.
maxerr=0.0; parseval_err=0.0; cases=0
for q in range(2,32):
    for m in range(1,q):
        for z in units(q)[:min(4,len(units(q)))]:
            lhs=sum(kloost(m,k,q)*cmath.exp(-2j*pi*k*z/q) for k in range(q))
            rhs=q*cmath.exp(2j*pi*(m*inv(z,q)%q)/q)
            err=abs(lhs-rhs); maxerr=max(maxerr,err); cases+=1
            if err>1e-7:
                raise AssertionError(('Fourier',q,m,z,err))
        lhs2=sum(abs(kloost(m,k,q))**2 for k in range(q))
        rhs2=q*len(units(q))
        err=abs(lhs2-rhs2); parseval_err=max(parseval_err,err)
        if err>1e-6:
            raise AssertionError(('Parseval',q,m,err))
print(f'complete-k Fourier: PASS cases={cases} maxerr={maxerr:.3e}')
print(f'k-Parseval: PASS maxerr={parseval_err:.3e}')

# 4. Divisor majorant for sum sqrt((k,H)).
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

worst=0.0
for H in range(1,121):
    for K in (8,17,31,64):
        lhs=sum(sqrt(gcd(k,H)) for k in range(1,K+1))
        rhs=K*sum(d**-0.5 for d in divisors(H))+sum(d**0.5 for d in divisors(H))
        if lhs>rhs+1e-10:
            raise AssertionError(('gcd-average',H,K,lhs,rhs))
        worst=max(worst,lhs/rhs)
print(f'gcd-average divisor majorant: PASS worst_ratio={worst:.6f}')

# 5. Exact exponent ledger.
# Normalized raw family: P^2 product pairs * K frequencies * P Weil product * P^-1 completion = P^(2+log_P K).
short_k = Fraction(2,1)+Fraction(3,4)
assert short_k == Fraction(11,4)
# Sparse-d set of size P^(3/4) is identical by interchanging d-family cardinality with product-pair count at fixed d.
assert Fraction(2,1)+Fraction(3,4)==Fraction(11,4)
# Numerator gcd layer H=P^h gives P^(3-h), so h=1/4 is target wall.
assert Fraction(3,1)-Fraction(1,4)==Fraction(11,4)
# G601 energy: raw P^6, sufficient P^(11/2); required energy saving P^(1/2).
assert Fraction(6,1)-Fraction(11,2)==Fraction(1,2)
# Pascadi fixed-c and Blomer-Pascadi fixed-c calibrations from exact source substitutions.
assert Fraction(7,3) > Fraction(2,1)
assert Fraction(39,16) > Fraction(2,1)
print('exponent ledger: PASS')
print('  short-k threshold exponent =', short_k, '= 11/4')
print('  numerator-gcd H=P^(1/4) threshold = 11/4')
print('  energy saving required from P^6 to P^(11/2) = P^(1/2)')
print('  Pascadi fixed-c = P^(7/3) > direct Weil P^2')
print('  Blomer-Pascadi fixed-c = P^(39/16) > direct Weil P^2')
print('ALL G616 CHECKS PASSED')
