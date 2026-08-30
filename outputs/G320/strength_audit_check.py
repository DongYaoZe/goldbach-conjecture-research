import math


def factor(n):
    out=[]; p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            out.append((p,e))
        p += 1 if p==2 else 2
    if n>1: out.append((n,1))
    return out


def mu(n):
    s=1
    for p,e in factor(n):
        if e>1: return 0
        s=-s
    return s


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)


def pplus(n):
    f=factor(n)
    return f[-1][0] if f else 1


def sR(n,R):
    z=1
    for p,e in factor(n):
        if p<=R: z*=p
    return z


def cR(q,R):
    if pplus(q)>R: return 0
    return sum(mu(s) for s in divisors(q) if s<=R)


def DR(y,R):
    return sum(cR(q,R)*mu(y//q)*math.log(q) for q in divisors(y))


def Lambda_via_mu(n):
    return sum(mu(a)*math.log(n//a) for a in divisors(n))

# 1. Selector support-gap and derivative support checks.
for R in [5,7,10,12,30]:
    assert all(cR(q,R)==0 for q in range(2,R+1))
    # A q-localizer supported below R can only see q=1 in c_R.
    vals=[q for q in range(1,5*R+1) if cR(q,R)!=0 and (q==1 or q<R)]
    assert vals==[1], (R,vals)
    # But c_R(q) log q has zero q=1 coefficient, so no multiplier can manufacture delta_1.
    assert cR(1,R)*math.log(1)==0
    bad=[]
    for y in range(1,4000):
        d=DR(y,R)
        S=sR(y,R)
        if S<=R and abs(d)>1e-10: bad.append(('retained',y,S,d))
        if abs(d)>1e-10 and S>R*R: bad.append(('outside_boundary',y,S,d))
    assert not bad, (R,bad[:5])

# 2. Exact H1 -> prime-Mobius recombination for finite N.
for N in range(10,80,2):
    lhs=0.0
    for a in range(1,N):
        ma=mu(a)
        if not ma: continue
        for b in range(1,N//a+1):
            x=a*b
            if x>=N: break
            lhs += ma*math.log(b)*mu(N-x)
    rhs=sum(Lambda_via_mu(x)*mu(N-x) for x in range(1,N))
    assert abs(lhs-rhs)<1e-9, (N,lhs,rhs)

# 3. b=2 specialization is exactly a parity-restricted fixed-target two-Mobius sum.
for N in range(20,100,2):
    M=N//2
    lo=max(1,int(N**0.5)//2)
    hi=M
    left=sum(mu(a)*mu(N-2*a) for a in range(lo,hi))
    right=-sum(mu(a)*mu(M-a)*(1 if (M-a)%2 else 0) for a in range(lo,hi))
    assert left==right, (N,left,right)

print('PASS selector support-gap / derivative q=1-zero checks')
print('PASS D_R support: retained fibers vanish and nonzero support has R < s_R <= R^2')
print('PASS exact H1 recombination to fixed-target prime-Mobius convolution')
print('PASS exact b=2 parity-restricted fixed-target two-Mobius specialization')
