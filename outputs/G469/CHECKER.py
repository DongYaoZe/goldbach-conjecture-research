from math import comb, log
from fractions import Fraction

MAXN=360

def primes_upto(n):
    sieve=[True]*(n+1); sieve[:2]=[False,False]
    for p in range(2,int(n**0.5)+1):
        if sieve[p]:
            for k in range(p*p,n+1,p): sieve[k]=False
    return [i for i in range(2,n+1) if sieve[i]]
P=primes_upto(MAXN)

def mobius(n):
    x=n; s=0
    for p in P:
        if p*p>x: break
        if x%p==0:
            x//=p; s+=1
            if x%p==0: return 0
            while x%p==0: x//=p
    if x>1: s+=1
    return -1 if s%2 else 1

def mangoldt_symbol(n):
    # formal Lambda as dict prime->exponent coefficient: Lambda(p^a)=log p represented by p
    for p in P:
        x=n
        if x%p==0:
            while x%p==0: x//=p
            if x==1: return {p:1}
    return {}

def add_sym(a,b,scale=1):
    c=a.copy()
    for p,v in b.items():
        c[p]=c.get(p,0)+scale*v
        if c[p]==0: del c[p]
    return c

def conv_num(f,g):
    h=[0]*(MAXN+1)
    for n in range(1,MAXN+1):
        s=0
        for d in range(1,n+1):
            if n%d==0: s+=f[d]*g[n//d]
        h[n]=s
    return h

def conv_sym_num(f,g):
    # f symbolic dict array; g numeric array
    h=[{} for _ in range(MAXN+1)]
    for n in range(1,MAXN+1):
        out={}
        for d in range(1,n+1):
            if n%d==0 and g[n//d]:
                out=add_sym(out,f[d],g[n//d])
        h[n]=out
    return h

def conv_sym(f,g):
    # symbolic Lambda-like * numeric? not needed
    raise NotImplementedError

def power_num(f,k):
    eps=[0]*(MAXN+1); eps[1]=1
    out=eps
    for _ in range(k): out=conv_num(out,f)
    return out

one=[0]+[1]*MAXN
eps=[0]*(MAXN+1); eps[1]=1
mu=[0]+[mobius(n) for n in range(1,MAXN+1)]
Lam=[{}]+[mangoldt_symbol(n) for n in range(1,MAXN+1)]

# Vaughan exact chain on several cutoffs.
for U,V in [(4,7),(8,13),(20,30),(30,50)]:
    muU=[0]+[mu[n] if n<=U else 0 for n in range(1,MAXN+1)]
    muHi=[mu[n]-muU[n] for n in range(MAXN+1)]
    LV=[{} for _ in range(MAXN+1)]
    LHi=[{} for _ in range(MAXN+1)]
    for n in range(1,MAXN+1):
        if n<=V: LV[n]=Lam[n]
        else: LHi[n]=Lam[n]
    # A=muU*log = muU*(Lambda*1). Build log symbol directly sum_{d|n} Lambda(d)
    logfun=[{} for _ in range(MAXN+1)]
    for n in range(1,MAXN+1):
        out={}
        for d in range(1,n+1):
            if n%d==0: out=add_sym(out,Lam[d])
        logfun[n]=out
    A=conv_sym_num(logfun,muU)
    B0=conv_sym_num(LV,muU)
    B=conv_sym_num(B0,one)
    C0=conv_sym_num(LHi,muHi)
    C=conv_sym_num(C0,one)
    D=LV
    AB_rhs0=conv_sym_num(LHi,muU); AB_rhs=conv_sym_num(AB_rhs0,one)
    Csum_rhs=LHi
    for n in range(1,MAXN+1):
        lhs=add_sym(A[n],B[n],-1)
        assert lhs==AB_rhs[n],('V1',U,V,n,lhs,AB_rhs[n])
        lhs2=add_sym(lhs,C[n],1)
        assert lhs2==Csum_rhs[n],('V2',U,V,n,lhs2,Csum_rhs[n])
        lhs3=add_sym(lhs2,D[n],1)
        assert lhs3==Lam[n],('V3',U,V,n,lhs3,Lam[n])

# Generalized HB polynomial/convolution identity H_K = Lambda - Lambda*R^K.
for K,y in [(2,9),(3,7),(4,5),(5,4)]:
    muy=[0]+[mu[n] if n<=y else 0 for n in range(1,MAXN+1)]
    M=conv_num(muy,one)
    R=[eps[n]-M[n] for n in range(MAXN+1)]
    # sum_j c_j Lambda*M^j
    H=[{} for _ in range(MAXN+1)]
    for j in range(1,K+1):
        Mj=power_num(M,j)
        term=conv_sym_num(Lam,Mj)
        c=(-1)**(j+1)*comb(K,j)
        for n in range(1,MAXN+1): H[n]=add_sym(H[n],term[n],c)
    RK=power_num(R,K)
    rem=conv_sym_num(Lam,RK)
    for n in range(1,MAXN+1):
        rhs=add_sym(Lam[n],rem[n],-1)
        assert H[n]==rhs,('HB',K,y,n,H[n],rhs)
    # support guard: R^K vanishes through floor(y^K)
    for n in range(1,min(MAXN,y**K)+1):
        assert RK[n]==0,('support',K,y,n,RK[n])

# Polynomial subset uniqueness modulo (1-z)^K for K <= 9.
# If Q_S(z) - c = a(1-z)^K, compare coefficients exactly; only S=empty/all.
for K in range(1,10):
    full=[Fraction(0)]*(K+1)
    for j in range(1,K+1): full[j]=Fraction(((-1)**(j+1))*comb(K,j))
    for mask in range(1<<K):
        q=[Fraction(0)]*(K+1)
        for j in range(1,K+1):
            if mask>>(j-1)&1: q[j]=full[j]
        # solve a=-c from constant coefficient; degree-K equation gives a*(-1)^K=q[K]
        a = q[K] * ((-1)**K)
        c = -a
        ok=True
        # coeff zero: q0-c should equal a
        if q[0]-c != a: ok=False
        for j in range(1,K+1):
            rhs=a*((-1)**j)*comb(K,j)
            if q[j] != rhs: ok=False; break
        if ok:
            assert mask in (0,(1<<K)-1),(K,mask,q,c,a)
print('PASS Vaughan chain; HB conservation; support; subset uniqueness through K=9')
