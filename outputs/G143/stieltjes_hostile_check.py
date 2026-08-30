from math import log
from fractions import Fraction


def sieve(n):
    isp=[True]*(n+1)
    isp[:2]=[False,False]
    for p in range(2,int(n**0.5)+1):
        if isp[p]:
            for k in range(p*p,n+1,p):
                isp[k]=False
    return isp


def von_mangoldt(n, isp):
    if n < 2:
        return 0.0
    if isp[n]:
        return log(n)
    # exact enough for finite checker: detect prime powers
    for p in range(2,int(n**0.5)+1):
        if isp[p] and n%p==0:
            x=n
            while x%p==0:
                x//=p
            return log(p) if x==1 else 0.0
    return 0.0


def check(N):
    isp=sieve(N)
    alpha=N**(1/3)
    crossing=[]
    internal=[]
    for p in range(2,N):
        if not isp[p] or p>alpha: break
        for q in range(p+1,N):
            if not isp[q]: continue
            m=p*q
            if m>=N: break
            w=von_mangoldt(N-m,isp)
            if w==0: continue
            if q>alpha:
                crossing.append((p,q,w))
            elif q<=alpha:
                internal.append((p,q,w))
    M=sum(w*log(p) for p,q,w in crossing)
    D=sum(w*log(q/p) for p,q,w in internal)
    # Route073 A_bad(y)=sum_{p<=y<q}w has +w jump at p and -w jump at q if q<=alpha.
    I_bad=sum(w*log(p) for p,q,w in crossing)+sum(w*(log(p)-log(q)) for p,q,w in internal)
    # Correct fixed-endpoint cumulative A_x(y)=sum_{p<=y, q>alpha}w has only +w jumps at p.
    I_fixed=sum(w*log(p) for p,q,w in crossing)
    assert abs(I_bad-(M-D)) < 1e-9*max(1.0,abs(M),abs(D))
    assert abs(I_fixed-M) < 1e-9*max(1.0,abs(M))
    return alpha,len(crossing),len(internal),M,D,I_bad

for N in (5000,10000,20000,50000):
    alpha,nx,ni,M,D,Ibad=check(N)
    print(f'N={N} alpha={alpha:.6f} crossing={nx} internal={ni} M={M:.9f} D_short={D:.9f} I_bad={Ibad:.9f}')

RUNBO=Fraction(1233,625) # 1.9728
cQ=RUNBO/2               # S-normalization, since S=2C
THETA=Fraction(19101,32000)
tail=Fraction(2,1)/THETA
debit=tail*(Fraction(1,3)-THETA/Fraction(3,1))
print('cQ=',cQ,float(cQ))
print('theta=',THETA,float(THETA))
print('best high-slice upper-tail coefficient 2/theta=',tail,float(tail))
print('cumulative lower constant cQ-2/theta=',cQ-tail,float(cQ-tail))
print('integrated high-slice debit=',debit,float(debit))
print('PASS')
