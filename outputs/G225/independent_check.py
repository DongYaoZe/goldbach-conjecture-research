from math import gcd
from collections import Counter

# Independent exact-arithmetic checker for G225.
# Every logarithm is represented formally in the basis {log p}; no floating-point log is used.

def clean(c): return Counter({k:v for k,v in c.items() if v})
def factor(n):
    out=[]; d=2
    while d*d<=n:
        if n%d==0:
            e=0
            while n%d==0: n//=d; e+=1
            out.append((d,e))
        d = 3 if d==2 else d+2
    if n>1: out.append((n,1))
    return out

def divisors(n):
    ds=[1]
    for p,e in factor(n): ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)
def mu(n):
    if n==1:return 1
    fs=factor(n)
    return 0 if any(e>1 for _,e in fs) else (-1 if len(fs)%2 else 1)
def isprime(n): return n>=2 and factor(n)==[(n,1)]
def logvec(n): return Counter({p:e for p,e in factor(n)})
def lamvec(n):
    if n<=1:return Counter()
    fs=factor(n); return Counter({fs[0][0]:1}) if len(fs)==1 else Counter()
def add_scaled(dst,src,k=1):
    for x,v in src.items():
        dst[x]+=k*v
        if dst[x]==0: del dst[x]
def smul(v,k): return clean(Counter({x:k*c for x,c in v.items()}))
def M(R,n): return sum(mu(d) for d in divisors(n) if d<=R)
def Q(R,n):
    z=Counter()
    for a in divisors(n):
        if a>R:add_scaled(z,logvec(n//a),mu(a))
    return clean(z)
def Q_boundary(R,n):
    z=Counter()
    for m in divisors(n):
        if m>1:add_scaled(z,lamvec(n//m),-M(R,m))
    return clean(z)
def Q_fullconv(R,n):
    z=lamvec(n).copy()
    for m in divisors(n):add_scaled(z,lamvec(n//m),-M(R,m))
    return clean(z)
def mul_logs(v,w):
    z=Counter()
    for p,a in v.items():
        for q,b in w.items(): z[tuple(sorted((p,q)))] += a*b
    return clean(z)
def H_direct(R,N,center=False):
    ll=Counter(); sc=Counter()
    for a in range(1,N):
        if not (a>R) or mu(a)==0: continue
        for b in range(1,(N-1)//a+1):
            x=a*b
            if x>=N: break
            rem=N-x
            for c in divisors(rem):
                if not (c>R) or mu(c)==0: continue
                d=rem//c; coeff=mu(a)*mu(c)
                add_scaled(ll,mul_logs(logvec(b),logvec(d)),coeff)
                if center and d==1:add_scaled(sc,logvec(b),coeff)
    return clean(ll),clean(sc)
def H_grouped(R,N,center=False):
    ll=Counter(); sc=Counter()
    for x in range(1,N):
        y=N-x; qx,qy=Q(R,x),Q(R,y)
        add_scaled(ll,mul_logs(qx,qy))
        if center and y>R:add_scaled(sc,qx,mu(y))
    return clean(ll),clean(sc)
def H_boundary(R,N):
    z=Counter()
    for m1 in range(2,N):
        M1=M(R,m1)
        if not M1:continue
        for m2 in range(2,N):
            M2=M(R,m2)
            if not M2:continue
            for r in range(1,(N-1)//m1+1):
                rem=N-m1*r
                if rem<=0 or rem%m2:continue
                s=rem//m2
                add_scaled(z,mul_logs(lamvec(r),lamvec(s)),M1*M2)
    return clean(z)
def E_boundary(R,N):
    z=Counter()
    for m in range(2,N):
        Mm=M(R,m)
        if not Mm:continue
        for r in range(1,(N-1)//m+1):
            y=N-m*r
            if y>R:add_scaled(z,lamvec(r),-Mm*mu(y))
    return clean(z)

MAX=150; Rs=[1,2,2.5,3,5,5.5,7,11,17]
for R in Rs:
    for n in range(1,MAX+1):
        assert Q(R,n)==Q_fullconv(R,n)==Q_boundary(R,n)
        if 1<n<=R: assert M(R,n)==0 and not Q(R,n)
    for p in [q for q in range(2,MAX+1) if isprime(q) and q>R]:
        for m in range(2,int(R)+1):
            if gcd(p,m)!=1 or p*m>MAX:continue
            assert Q(R,p*m)==smul(lamvec(m),-1)
            k=1
            while p**k*m<=MAX:
                assert Q(R,p**k*m)==smul(lamvec(m),-1)
                k+=1
        k=1
        while p**k<=MAX:
            rhs=Counter() if k==1 else Counter({p:-(k-1)})
            assert Q(R,p**k)==rhs
            k+=1
        for m in range(2,MAX//p+1):
            if gcd(p,m)!=1:continue
            rhs=Q(R,m).copy(); add_scaled(rhs,lamvec(m),-1); add_scaled(rhs,Counter({p:1}),-M(R,m))
            assert Q(R,p*m)==clean(rhs)

for R in [1,2,2.5,3,5,5.5,7]:
    for N in [18,24,30,36,42,50,60,72]:
        d0=H_direct(R,N,False); g0=H_grouped(R,N,False)
        assert d0==g0
        assert g0[0]==H_boundary(R,N)
        dc=H_direct(R,N,True); gc=H_grouped(R,N,True)
        assert dc==gc
        assert gc[1]==E_boundary(R,N)

for R in [2,3,5,7,11]:
    for m in range(2,MAX+1):
        for p,e in factor(m):
            if e==1:
                assert M(R,m)==M(R,m//p)-M(R/p,m//p)

assert M(3,4)==0 and M(3,2)-M(1.5,2)==-1
print('G225 independent exact-formal finite audit: PASS')
print('Q identity/support/recursion/collars; H regrouping + M_R-Lambda; centered kernel; integer/noninteger R all passed.')
print('Naive repeated-prime extension of (102.27) fails: R=3,m=4,p=2 -> LHS 0, RHS -1.')
