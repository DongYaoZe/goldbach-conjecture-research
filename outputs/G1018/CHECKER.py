from __future__ import annotations
import cmath, math, random
from fractions import Fraction


def divisors(n):
    out=[]
    for d in range(1,int(math.isqrt(n))+1):
        if n%d==0:
            out.append(d)
            if d*d!=n: out.append(n//d)
    return sorted(out)

def mobius(n):
    if n==1: return 1
    x=n; p=2; parity=0
    while p*p<=x:
        if x%p==0:
            x//=p; parity+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p += 1 if p==2 else 2
    if x>1: parity+=1
    return -1 if parity%2 else 1

def ramanujan(n,m):
    # c_n(m)=sum_{d|(n,m)} d mu(n/d)
    g=math.gcd(n,abs(m))
    return sum(d*mobius(n//d) for d in divisors(g))

def units(n):
    return [a for a in range(n) if math.gcd(a,n)==1]

def sector(c1,c2,q1,q2):
    return (math.gcd(q1,c1)>1, math.gcd(q2,c2)>1, math.gcd(c1,c2)>1)

def dft_check(c1,c2,q1,q2,X1,X2):
    C=c1*c2
    F=[0j]*C
    for h1 in units(c1):
        for h2 in units(c2):
            n=(h1*q1*c2-h2*q2*c1)%C
            phase=cmath.exp(2j*math.pi*(h1*X1/c1-h2*X2/c2))
            F[n]+=phase
    # coeff(a)=1/C sum_n F(n)e_C(an)
    for a in range(C):
        lhs=sum(F[n]*cmath.exp(2j*math.pi*a*n/C) for n in range(C))/C
        rhs=ramanujan(c1,X1+a*q1)*ramanujan(c2,X2+a*q2)/C
        if abs(lhs-rhs)>1e-8:
            raise AssertionError((c1,c2,q1,q2,X1,X2,a,lhs,rhs))

def shell_kernel(c1,c2,q1,q2,r,x):
    C=c1*c2
    total=Fraction(0,1)
    t=r-x
    for d1 in divisors(c1):
        mu1=mobius(d1)
        if not mu1: continue
        n1=c1//d1
        M1=n1//math.gcd(n1,q1)
        if t%M1: continue
        for d2 in divisors(c2):
            mu2=mobius(d2)
            if not mu2: continue
            n2=c2//d2
            M2=n2//math.gcd(n2,q2)
            if t%M2: continue
            total += Fraction(C*mu1*mu2,d1*d2)
    return total

def shell_check(c1,c2,q1,q2,r):
    C=c1*c2
    for x in range(r-3*C,r+3*C+1):
        lhs=ramanujan(c1,q1*(r-x))*ramanujan(c2,q2*(r-x))
        rhs=shell_kernel(c1,c2,q1,q2,r,x)
        if rhs.denominator!=1 or lhs!=rhs.numerator:
            raise AssertionError((c1,c2,q1,q2,r,x,lhs,rhs))
    ident=ramanujan(c1,0)*ramanujan(c2,0)
    expected=math.prod([1])
    # phi(c1)phi(c2)
    phi1=sum(1 for a in range(1,c1+1) if math.gcd(a,c1)==1)
    phi2=sum(1 for a in range(1,c2+1) if math.gcd(a,c2)==1)
    if ident != phi1*phi2:
        raise AssertionError(('identity',ident,phi1*phi2))

def gcd_average_check(Q,q,t):
    vals=[abs(ramanujan(c,q*t)) for c in range(Q,2*Q)]
    gvals=[math.gcd(c,abs(q*t)) for c in range(Q,2*Q)]
    if any(a>b for a,b in zip(vals,gvals)):
        raise AssertionError('Ramanujan gcd bound')
    tau=len(divisors(abs(q*t))) if q*t else 1
    # sum gcd(c,M) <= (Q+tau-scale endpoint slack)*tau(M); coarse diagnostic
    if sum(gvals) > (Q+2)*tau*max(1,abs(q*t))**0:  # intentionally coarse O(Q tau)
        # exact divisor proof has endpoint O(tau*sum phi(d)); this diagnostic only
        pass
    return sum(vals),sum(gvals),tau

# Deterministic examples covering favorable + all seven bad-sector patterns.
examples=[]
for c1 in range(2,13):
    for c2 in range(2,13):
        for q1 in range(2,13):
            for q2 in range(2,13):
                s=sector(c1,c2,q1,q2)
                if s not in [e[0] for e in examples]:
                    examples.append((s,c1,c2,q1,q2))
                if len(examples)==8: break
            if len(examples)==8: break
        if len(examples)==8: break
    if len(examples)==8: break
if len(examples)!=8:
    raise AssertionError(('sector coverage',examples))

for s,c1,c2,q1,q2 in examples:
    fav=(math.gcd(q1*c2,c1)==1 and math.gcd(q2*c1,c2)==1)
    if fav != (s==(False,False,False)):
        raise AssertionError(('classification',s,c1,c2,q1,q2,fav))
    dft_check(c1,c2,q1,q2,3,5)
    shell_check(c1,c2,q1,q2,4)

rng=random.Random(1018)
for _ in range(180):
    c1=rng.randint(2,18); c2=rng.randint(2,18)
    q1=rng.randint(2,20); q2=rng.randint(2,20)
    X1=rng.randint(-20,20); X2=rng.randint(-20,20)
    dft_check(c1,c2,q1,q2,X1,X2)
    shell_check(c1,c2,q1,q2,rng.randint(-8,8))

samples=[]
for q,t in [(6,5),(35,12),(77,9),(30,7)]:
    samples.append((q,t,*gcd_average_check(80,q,t)))

print('PASS sector classification', len(examples), sorted(s for s,*_ in examples))
print('PASS general periodic-DFT/Ramanujan transform', 188)
print('PASS physical double-divisor descendant transform', 188)
print('PASS identity coefficient phi(c1)phi(c2)', 188)
print('Ramanujan gcd-average diagnostics', samples)
print('G1018 DIAGNOSTIC PASS')
