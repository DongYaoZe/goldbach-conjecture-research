from fractions import Fraction
from math import gcd


def sqfree_factor(n):
    ps=[]; x=n; p=2
    while p*p<=x:
        e=0
        while x%p==0:
            x//=p; e+=1
        if e:
            if e>1: return None
            ps.append(p)
        p+=1
    if x>1: ps.append(x)
    return ps


def kappa_sqfree(n):
    ps=sqfree_factor(n)
    if ps is None: raise ValueError
    return (-2)**len(ps)

# Selector identity and independence from squarepart v.
primes=[2,3,5,7,11,13,17,19,23,29]
G={5,11,17,23}
for u in range(2,800):
    ps=sqfree_factor(u)
    if ps is None: continue
    good=[p for p in ps if p in G]
    om=len(good)
    vals=[]
    for p in ps:
        if om:
            lam=Fraction(1,om) if p in G else Fraction(0)
        else:
            lam=Fraction(1,len(ps))
        vals.append((p,lam))
    assert sum(l for _,l in vals)==1
    rhs=sum(-2*l*kappa_sqfree(u//p) for p,l in vals)
    assert rhs==kappa_sqfree(u)
    if om:
        for p,l in vals:
            if p in G:
                r=u//p
                omr=sum(1 for q in sqfree_factor(r) if q in G)
                assert l==Fraction(1,1+omr)

# Multiplying numerator by inverse squarepart does not change descent gcd.
for q in range(2,70,2):
    for a in range(1,60,3):
        for v in range(1,30,2):
            if gcd(v,q)!=1: continue
            invv2=pow((v*v)%q,-1,q)
            assert gcd((a*invv2)%q,q)==gcd(a,q)

# Descent phase algebra: reduced inverse is compatible.
for q in range(2,60,2):
    for K in range(1,90,3):
        d=gcd(K,q); qp=q//d; Kp=K//d
        assert gcd(Kp,qp)==1
        for x in range(1,min(q,30),2):
            if gcd(x,q)!=1: continue
            iq=pow(x,-1,q)
            ip=pow(x,-1,qp) if qp>1 else 0
            # Compare rational phases modulo 1 by cross multiplication.
            if qp>1:
                assert (K*iq*qp - Kp*ip*q) % (q*qp) == 0

# Exact exponent ledgers / automatic bad-descent and diagonal savings.
def Awin(b,n,t):
    return max(Fraction(0), b-2*n-Fraction(1,2), 3*b-2*n-Fraction(3,2)) < t < min(Fraction(1,2), b-2*n, 2-3*b+2*n)

def Bwin(b,n,t):
    return max(Fraction(0), b-2*n-Fraction(1,2), 4*b-4*n-2) < t < min(Fraction(1,2), b-2*n, Fraction(3,2)-2*b)

count=0
for ib in range(102,150,4):
    b=Fraction(ib,200)
    for inn in range(0,ib,4):
        n=Fraction(inn,400)
        if not (0 <= n < b/2): continue
        for it in range(2,201,4):
            t=Fraction(it,400)
            if not (Awin(b,n,t) or Bwin(b,n,t)): continue
            rho=b-2*n-t
            assert rho>0
            # Main FS exponents.
            E1=Fraction(5,8)+Fraction(3,4)*b-Fraction(1,2)*n-Fraction(1,4)*t
            E2=Fraction(1,2)+Fraction(3,4)*b-Fraction(1,2)*n+Fraction(1,4)*t
            E3=Fraction(5,8)+Fraction(1,2)*b+Fraction(1,4)*t
            E4=Fraction(1,2)+b-n-Fraction(1,4)*t
            if Awin(b,n,t): assert E1<1 and E2<1
            if Bwin(b,n,t): assert E3<1 and E4<1
            # G393 bad-descent trivial tail after restoring V.
            Ebad=b-n+max(t,rho)
            assert Ebad<1
            # Fake p|r diagonal after restoring V and descent divisor family.
            Ediag=Fraction(1,2)+n+rho
            assert Ediag<1
            # Optional pointwise-periodized long-r sector is strictly no worse than bad tail.
            # Sample descended modulus exponents gamma with t<gamma<rho.
            for ig in range(2,200,8):
                g=Fraction(ig,400)
                if not (t<g<rho): continue
                if 3*t >= g:
                    EpA=b-n-t/Fraction(16)+Fraction(15,16)*g
                    assert EpA < Ebad
                else:
                    EpB=b-n-t/Fraction(2)+g
                    assert EpB < Ebad
            count += 1

print(f"OK: selector/descent/squarepart algebra and {count} exact exponent cells verified")
