from fractions import Fraction
from math import gcd, sqrt
import cmath

# ---------- exact exponent algebra ----------
def lam(b): return 2*b-1
def rho_ent0(b): return (4*b-1)/10
def rho_cross(b): return (3-4*b)/6
def Delta200(b): return (16*b-9)/24
def Delta213(b,r): return (lam(b)-r)/4
def aexp(r): return Fraction(1,2)-r

def eta_tensor_direct(b,r): return Delta200(b)/aexp(r)
def eta_char_direct(b,r): return (Delta200(b)+r/2)/aexp(r)
def eta_route213_internal(b,r): return Delta213(b,r)/aexp(r)

for b in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    assert rho_ent0(b) <= lam(b)
    assert rho_cross(b) <= rho_ent0(b)
    assert lam(b)-rho_ent0(b) == (16*b-9)/10
    assert rho_ent0(b)-rho_cross(b) == (16*b-9)/15

# hostile top landmarks
b=Fraction(7,12)
assert lam(b)==Fraction(1,6)
assert rho_ent0(b)==Fraction(2,15)
assert rho_cross(b)==Fraction(1,9)
assert Delta200(b)==Fraction(1,72)
assert eta_tensor_direct(b,Fraction(0))==Fraction(1,36)
assert eta_tensor_direct(b,Fraction(1,9))==Fraction(1,28)
assert eta_route213_internal(b,Fraction(1,9))==Fraction(1,28)
assert eta_tensor_direct(b,Fraction(2,15))==Fraction(5,132)
assert eta_char_direct(b,Fraction(2,15))==Fraction(29,132)
assert eta_char_direct(b,Fraction(2,15))-eta_tensor_direct(b,Fraction(2,15))==Fraction(2,11)

# Explicit BG2009 / Petridis-Shparlinski after full residue splitting.
# Relative exponents vs Type-III volume P are:
# f_BG = 5/36 - 3b/16 + 41r/144
# f_PS = 1/8 - 5b/24 + 3r/8
# Deletion requires f + Delta200 < 0, equivalent to the linear conditions below.
for b in [Fraction(9,16), Fraction(23,40), Fraction(7,12)]:
    for r in [Fraction(0), rho_ent0(b)/2]:
        fbg=Fraction(5,36)-3*b/Fraction(16,1)+41*r/Fraction(144,1)
        fps=Fraction(1,8)-5*b/Fraction(24,1)+3*r/Fraction(8,1)
        assert fbg+Delta200(b) == (69*b+41*r-34)/144
        assert fps+Delta200(b) == (11*b+9*r-6)/24
        assert fbg+Delta200(b) > 0
        assert fps+Delta200(b) > 0

# ---------- finite CRT / residue splitting identity ----------
def inv(a,m):
    return pow(a,-1,m)

def e(m,x):
    return cmath.exp(2j*cmath.pi*(x % m)/m)

for p,r,K in [(101,5,7),(103,7,11),(107,11,13)]:
    assert gcd(p,r)==1
    for d,l,k in [(17,23,31),(19,29,37),(41,43,47)]:
        if gcd(d*l*k,p*r)!=1: continue
        n=d*l*k
        lhs=e(p*r,K*inv(n,p*r))
        rhs=e(p,K*inv(r,p)*inv(n,p))*e(r,K*inv(p,r)*inv(n,r))
        assert abs(lhs-rhs)<1e-9
        # parameterise each variable by its residue mod r: d=a+r*x etc.
        a,b,c=d%r,l%r,k%r
        x=(d-a)//r; y=(l-b)//r; z=(k-c)//r
        cp=(a*inv(r,p))%p
        cq=(b*inv(r,p))%p
        cs=(c*inv(r,p))%p
        # p-phase after splitting: one extra inv(r) from CRT and three from d,l,k.
        ph1=e(p,K*inv(r,p)*inv(n,p))
        ph2=e(p,K*pow(inv(r,p),4,p)*inv((x+cp)*(y+cq)*(z+cs),p))
        assert abs(ph1-ph2)<1e-9
        # r-phase is constant on the residue triple.
        phr=e(r,K*inv(p,r)*inv(a*b*c,r))
        assert abs(phr-e(r,K*inv(p,r)*inv(n,r)))<1e-9

# ---------- sharp multiplicative Fourier L1 for prime residual ----------
def chars_prime(p):
    # primitive root brute force
    def order(g):
        x=1
        for j in range(1,p):
            x=x*g%p
            if x==1:return j
    g=next(g for g in range(2,p) if order(g)==p-1)
    log={1:0}; x=1
    for j in range(p-1):
        log[x]=j; x=x*g%p
    out=[]
    for m in range(p-1):
        out.append(lambda x,m=m: cmath.exp(2j*cmath.pi*m*log[x]/(p-1)))
    return out

for r in [5,7,11,13]:
    c=1
    vals=[]
    for chi in chars_prime(r):
        h=sum(e(r,c*inv(u,r))*chi(u).conjugate() for u in range(1,r))
        vals.append(abs(h))
    vals=sorted(vals)
    # one principal coefficient has magnitude 1; all r-2 nonprincipal have sqrt(r).
    assert abs(vals[0]-1)<1e-8
    for v in vals[1:]: assert abs(v-sqrt(r))<1e-8
    L1=sum(vals)/(r-1)
    exact=(1+(r-2)*sqrt(r))/(r-1)
    assert abs(L1-exact)<1e-8

print('G489 EXACT CHECKS PASS')
print('rho_entropy(base)=(4 beta-1)/10; lambda-rho_ent=(16 beta-9)/10')
print('rho crossover direct-CRT vs Route213=(3-4 beta)/6')
print('top beta=7/12: lambda=1/6, rho_ent=2/15, crossover=1/9')
print('top tensor direct eta thresholds: rho=0 -> 1/36; rho=1/9 -> 1/28; rho=2/15 -> 5/132')
print('top full-character threshold at rho=2/15 -> 29/132')
print('prime-residual normalized character L1 is asymptotic sqrt(r): sharp')
