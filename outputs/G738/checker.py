from math import gcd
import cmath, random


def mobius(n):
    x=n; mu=1; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p += 1
    if x>1: mu=-mu
    return mu


def phi(n):
    x=n; ans=n; p=2
    while p*p<=x:
        if x%p==0:
            ans=ans//p*(p-1)
            while x%p==0: x//=p
        p += 1
    if x>1: ans=ans//x*(x-1)
    return ans


def squarefree(n):
    return mobius(n)!=0


def ramanujan(r,n):
    g=gcd(r,n); q=r//g
    m=mobius(q)
    if m==0: return 0
    return m*phi(r)//phi(q)


def direct_gram(js, coeff, q0, a0, N0, R):
    out=0j
    for j1 in js:
        q1=q0+a0*j1
        for j2 in js:
            q2=q0+a0*j2
            D=N0*(j2-j1)
            ker=0.0
            for r in range(2,R+1):
                if squarefree(r) and gcd(r,q1*q2)==1:
                    ker += ramanujan(r,D)/(phi(r)**2)
            out += coeff[j1]*coeff[j2].conjugate()*ker
    return out


def psd_gram(js, coeff, q0, a0, N0, R):
    out=0.0
    for r in range(2,R+1):
        if not squarefree(r):
            continue
        r0=gcd(r,N0)   # r is squarefree
        r1=r//r0
        e=0.0
        # Convention: the unique reduced residue class modulo 1 is 0.
        hs=[0] if r1==1 else [h for h in range(1,r1+1) if gcd(h,r1)==1]
        for h in hs:
            s=0j
            for j in js:
                qj=q0+a0*j
                if gcd(r1,qj)==1:
                    s += coeff[j]*cmath.exp(-2j*cmath.pi*h*j/r1) if r1>1 else coeff[j]
            e += abs(s)**2
        out += e/(phi(r0)*(phi(r1)**2))
    return out

random.seed(738)
cases=0; maxerr=0.0
for q0,a0,N0 in [(5,6,7),(7,10,9),(11,12,5),(13,14,15)]:
    js=[j for j in range(1,8) if gcd(q0+a0*j,N0)==1]
    for _ in range(10):
        coeff={j:complex(random.randint(-3,3),random.randint(-3,3)) for j in js}
        d=direct_gram(js,coeff,q0,a0,N0,45)
        g=psd_gram(js,coeff,q0,a0,N0,45)
        err=abs(d-g); maxerr=max(maxerr,err); cases+=1
        assert err<1e-8, (q0,a0,N0,d,g,err)
        assert g>=-1e-10
print('PASS truncated all-r Ramanujan Gram/PSD identity:',cases,'cases; maxerr',maxerr)

pre=0; maxerr2=0.0
for r in range(2,35):
    if not squarefree(r): continue
    hs=[h for h in range(1,r+1) if gcd(h,r)==1]
    for q1 in range(1,9):
      for q2 in range(1,9):
       for b1 in range(1,8):
        for b2 in range(1,8):
            D=q2*b1-q1*b2
            rhs=sum(cmath.exp(2j*cmath.pi*h*q2*b1/r)*cmath.exp(-2j*cmath.pi*h*q1*b2/r) for h in hs)
            err=abs(ramanujan(r,D)-rhs); maxerr2=max(maxerr2,err); pre+=1
            assert err<1e-8
print('PASS pre-determinant Ramanujan four-variable factorization:',pre,'cases; maxerr',maxerr2)

# Local prime identity sigma_p = 1 + c_p(D)/(p-1)^2 away from q1 q2.
primes=[2,3,5,7,11,13,17,19,23,29]
loc=0
for p in primes:
    for D in range(-30,31):
        if D==0: continue
        cp=ramanujan(p,D)
        sigma=1+cp/((p-1)**2)
        expected=p/(p-1) if D%p==0 else 1-1/((p-1)**2)
        assert abs(sigma-expected)<1e-12
        loc+=1
print('PASS local-factor/Ramanujan identity:',loc,'cases')

# Diagnostic only: weighted absolute Ramanujan moments/tails in sample determinant fibres.
theta=0.5
for D,q1,q2 in [(30,7,11),(210,13,17),(2310,19,23)]:
    vals=[]
    for r in range(2,2500):
        if squarefree(r) and gcd(r,q1*q2)==1:
            vals.append((r,abs(ramanujan(r,D))/(phi(r)**2)))
    moment=sum((r**theta)*v for r,v in vals)
    tail=sum(v for r,v in vals if r>200)
    print('tail diagnostic D,q1,q2=',D,q1,q2,'theta-moment<=2500',moment,'tail r>200',tail)
