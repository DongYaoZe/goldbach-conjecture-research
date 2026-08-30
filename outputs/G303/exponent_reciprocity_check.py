from fractions import Fraction
from math import gcd

# G303 exact checker. All exponent arithmetic is rational.

def inv(a,m):
    return pow(a,-1,m)

def linear_threshold(fn):
    c0=fn(Fraction(0))
    slope=fn(Fraction(1))-c0
    assert slope>0
    return (Fraction(1)-c0)/slope

# 1. Modular inverse reciprocity modulo 1.
for a,m in [(5,7),(7,11),(8,15),(11,23),(13,18)]:
    assert gcd(a,m)==1
    lhs=Fraction(inv(m,a),a)+Fraction(inv(a,m),m)-Fraction(1,a*m)
    assert lhs.denominator==1, (a,m,lhs)

# 2. Rank-one solution lattice.
def solutions(a,m,N,limit=300):
    return {(b,f) for b in range(1,limit+1) for f in range(1,limit+1)
            if a*b+m*f==N}
for a,m,N in [(5,7,194),(7,11,351),(8,15,421)]:
    assert gcd(a,m)==1
    S=sorted(solutions(a,m,N))
    assert len(S)>=2
    b0,f0=S[0]
    for b,f in S[1:]:
        db,df=b-b0,f-f0
        assert db % m==0
        t=db//m
        assert df==-a*t

# 3. Bettin-Chandee exponents at alpha=1/2 and beta>=1/2.
alpha=Fraction(1,2)
def bc_E1(beta):
    return Fraction(7,10)*(alpha+beta)+Fraction(1,4)*beta+Fraction(3,20)
def bc_E2(beta):
    return Fraction(7,8)*(alpha+beta)+Fraction(1,8)*beta
bc_binding=linear_threshold(bc_E1)
assert bc_binding==Fraction(10,19)
assert bc_E1(bc_binding)==1
assert bc_E2(bc_binding)<1
assert bc_E1(Fraction(1,2))==Fraction(39,40)
assert bc_E2(Fraction(1,2))==Fraction(15,16)

# 4. Wright Theorem 2.1, R=1, swapped b-Poisson orientation.
def ws1(b): return alpha+Fraction(7,8)*b
def ws2(b): return Fraction(3,4)*alpha+Fraction(9,8)*b
def ws3(b): return (21*alpha+16*b+1)/20
def ws4(b): return b+(13*alpha+3)/20
def ws5(b): return alpha/2+Fraction(11,8)*b
ws=[ws1,ws2,ws3,ws4,ws5]
ws_thresholds=[linear_threshold(f) for f in ws]
assert ws_thresholds==[Fraction(4,7),Fraction(5,9),Fraction(17,32),Fraction(21,40),Fraction(6,11)]
assert min(ws_thresholds)==Fraction(21,40)<bc_binding

# 5. Wright Theorem 2.1, original f-Poisson R=1 orientation.
def wo1(b): return b+Fraction(7,8)*alpha
def wo2(b): return Fraction(9,8)*alpha+Fraction(3,4)*b
def wo3(b): return (16*alpha+21*b+1)/20
def wo4(b): return alpha+(13*b+3)/20
def wo5(b): return Fraction(11,8)*alpha+b/2
wo=[wo1,wo2,wo3,wo4,wo5]
wo_thresholds=[linear_threshold(f) for f in wo]
assert wo_thresholds==[Fraction(9,16),Fraction(7,12),Fraction(11,21),Fraction(7,13),Fraction(5,8)]
assert min(wo_thresholds)==Fraction(11,21)<bc_binding

# 6. Expose r=N^rho in kappa(m)=sum_{rs=m}mu(r)mu(s) as Wright's
# fixed denominator factor. These are the TOTAL exponents after restoring
# the outer r-family. Verify exact rho slopes by finite differences.
def wr1(b,r): return ws1(b)+Fraction(5,8)*r
def wr2(b,r): return ws2(b)+r/2
def wr3(b,r): return ws3(b)+r/2
def wr4(b,r): return ws4(b)+Fraction(7,20)*r
def wr5(b,r): return ws5(b)+r/8
wr=[wr1,wr2,wr3,wr4,wr5]
rho_slopes=[f(Fraction(1,2),Fraction(1))-f(Fraction(1,2),Fraction(0)) for f in wr]
assert rho_slopes==[Fraction(5,8),Fraction(1,2),Fraction(1,2),Fraction(7,20),Fraction(1,8)]
assert all(s>0 for s in rho_slopes)

print('G303 exact exponent/reciprocity checks: PASS')
print('BC binding beta =', bc_binding)
print('Wright swapped thresholds =', ', '.join(map(str,ws_thresholds)))
print('Wright swapped binding beta =', min(ws_thresholds))
print('Wright original binding beta =', min(wo_thresholds))
print('fixed-factor rho slopes =', ', '.join(map(str,rho_slopes)))
