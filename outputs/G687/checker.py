from pathlib import Path
from fractions import Fraction
import cmath, math

def primes_upto(n):
    ps=[]
    for x in range(2,n+1):
        if all(x%d for d in range(2,int(x**0.5)+1)):
            ps.append(x)
    return ps

def inv(a,m):
    return pow(a,-1,m)

# Exact additive reciprocity / Archimedean cancellation.
cases=0
maxerr=0.0
for n in primes_upto(97):
    for q in range(2,80):
        if math.gcd(n,q)!=1:
            continue
        for a in range(-13,14):
            if a==0:
                continue
            lhs=cmath.exp(2j*math.pi*((-a*inv(q,n))/n))*cmath.exp(2j*math.pi*(a/(n*q)))
            rhs=cmath.exp(2j*math.pi*((a*inv(n,q))/q))
            err=abs(lhs-rhs)
            maxerr=max(maxerr,err)
            assert err<2e-12,(n,q,a,err)
            cases+=1
print('reciprocity cancellation cases',cases,'maxerr',f'{maxerr:.3e}')

# Fouvry-Shparlinski relative exponent savings vs trivial Q0*P,
# Q0=N^(1/2), P=N^beta.
def d1(beta):
    return Fraction(2,5)*beta-Fraction(3,20)
def d2(beta):
    return Fraction(1,6)*beta-Fraction(1,24)
lo=Fraction(9,16); hi=Fraction(7,12)
vals={
    'd1_lo':d1(lo),'d1_hi':d1(hi),
    'd2_lo':d2(lo),'d2_hi':d2(hi),
}
for k,v in vals.items(): print(k,v,float(v))
assert vals['d1_lo']==Fraction(3,40)
assert vals['d1_hi']==Fraction(1,12)
assert vals['d2_lo']==Fraction(5,96)
assert vals['d2_hi']==Fraction(1,18)
assert min(vals.values())==Fraction(5,96)
# With theorem epsilon=1/100, Q^epsilon=N^(epsilon/2), delta=1/25 is safe.
assert Fraction(5,96)-Fraction(1,200)>Fraction(1,25)
print('relative-to-Q0P FS saving: > N^(-1/25) after epsilon=1/100')


# Absolute Fouvry--Shparlinski exponents against the U1 target N.
def E1(beta):
    return Fraction(13,20)+Fraction(3,5)*beta
def E2(beta):
    return Fraction(13,24)+Fraction(5,6)*beta
absvals={'E1_lo':E1(lo),'E1_hi':E1(hi),'E2_lo':E2(lo),'E2_hi':E2(hi)}
for k,v in absvals.items(): print(k,v,float(v))
assert absvals['E1_lo']==Fraction(79,80)
assert absvals['E1_hi']==Fraction(1,1)
assert absvals['E2_lo']==Fraction(97,96)
assert absvals['E2_hi']==Fraction(37,36)
assert absvals['E2_lo']-1==Fraction(1,96)
assert absvals['E2_hi']-1==Fraction(1,36)
print('standalone FS second branch is supercritical vs N by N^(1/96) to N^(1/36)')

# The theorem range x<=Q^(3/2): P=N^beta, Q=N^(1/2), so beta<=3/4.
assert hi < Fraction(3,4)
print('FS range margin beta<3/4; hostile top',hi)

# Giant physical p cannot divide nonzero material h: p/H exponent = 2-3beta.
gap_lo=Fraction(2,1)-3*lo
gap_hi=Fraction(2,1)-3*hi
print('p/H power gap endpoints',gap_lo,gap_hi)
assert gap_hi==Fraction(1,4) and gap_lo==Fraction(5,16)
assert gap_hi>0

# Principal-centered correction has hard-prime mass O(1) rather than O(P):
# finite diagnostic sum log p/(p-1) on dyadic boxes remains bounded.
ps=primes_upto(20000)
for X in [100,300,1000,3000,9000]:
    s=sum(math.log(p)/(p-1) for p in ps if X<p<=2*X)
    print('principal dyadic diagnostic',X,f'{s:.6f}')
    assert s<2.0

print('ALL G687 CHECKS PASSED')
