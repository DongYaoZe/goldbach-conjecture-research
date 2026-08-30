import math

def prime_sieve(n):
    isprime = bytearray(b'\x01')*(n+1)
    isprime[:2] = b'\x00\x00'
    for p in range(2, int(n**0.5)+1):
        if isprime[p]:
            isprime[p*p:n+1:p] = b'\x00' * (((n-p*p)//p)+1)
    return isprime

def von_mangoldt(nmax, isprime):
    L=[0.0]*(nmax+1)
    for p in range(2,nmax+1):
        if isprime[p]:
            lp=math.log(p); q=p
            while q<=nmax:
                L[q]=lp
                if q>nmax//p: break
                q*=p
    return L

def run(X,P):
    M=3*X//2
    isprime=prime_sieve(M)
    lam=von_mangoldt(M,isprime)
    small=[p for p in range(2,P) if isprime[p]]
    C=1.0
    for p in small: C*=p/(p-1)
    lo=X//2+1; hi=X
    def rp(n):
        for p in small:
            if n%p==0: return 0.0
        return C
    AA=BB=BF=FF=0.0
    f2=0.0
    for n in range(lo,hi+1):
        m=M-n
        if lo<=m<=hi:
            a=lam[n]; b=rp(n); f=a-b
            a2=lam[m]; b2=rp(m); f_m=a2-b2
            AA += a*a2
            BB += b*b2
            BF += b*f_m
            FF += f*f_m
        f2 += (lam[n]-rp(n))**2
    return AA,BB,BF,FF,f2,C

print('X P  AA/X  BB/X  2BF/X  FF/X  identity_err/X  ||f||2^2/(X logX)  C/logX')
for X in (10_000, 30_000, 100_000, 300_000):
    P=max(7,int(round(X**0.20)))
    AA,BB,BF,FF,f2,C=run(X,P)
    print(X,P,*(f'{v:.5f}' for v in (AA/X,BB/X,2*BF/X,FF/X,(AA-BB-2*BF-FF)/X,f2/(X*math.log(X)),C/math.log(X))))
