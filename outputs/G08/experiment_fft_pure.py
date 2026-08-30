import math, cmath, json
from pathlib import Path

def fft(a):
    a=list(map(complex,a)); n=len(a)
    j=0
    for i in range(1,n):
        bit=n>>1
        while j & bit:
            j ^= bit; bit >>=1
        j ^= bit
        if i<j: a[i],a[j]=a[j],a[i]
    length=2
    while length<=n:
        ang=-2*math.pi/length
        wlen=complex(math.cos(ang),math.sin(ang))
        half=length//2
        for i in range(0,n,length):
            w=1+0j
            for k in range(i,i+half):
                u=a[k]; v=a[k+half]*w
                a[k]=u+v; a[k+half]=u-v; w*=wlen
        length*=2
    return a

def primes_upto(n):
    s=bytearray(b'\x01')*(n+1); s[0:2]=b'\x00\x00'
    m=int(n**0.5)
    for p in range(2,m+1):
        if s[p]:
            start=p*p
            s[start:n+1:p]=b'\x00'*(((n-start)//p)+1)
    return [i for i in range(2,n+1) if s[i]]

def lp(vals,p):
    return (sum(abs(z)**p for z in vals)/len(vals))**(1/p)

def trial(X):
    ps=primes_upto(X)
    a=[0.0]*(X+1); lo=X//2+1
    for p in ps:
        if p>=lo:a[p]=math.log(p)
    P=max(5,int(round(X**0.2)))
    small=[p for p in ps if p<P]
    cp=1.0
    rough=bytearray(b'\x01')*(X+1); rough[0]=0
    for p in small:
        cp/=1-1/p
        for n in range(p,X+1,p): rough[n]=0
    b=[0.0]*(X+1)
    for n in range(lo,X+1):
        if rough[n]: b[n]=cp
    f=[a[i]-b[i] for i in range(X+1)]
    g=[a[i]+b[i] for i in range(X+1)]
    L=1
    while L<4*(X+1):L*=2
    pad=lambda v:v+[0.0]*(L-len(v))
    A=fft(pad(a)); B=fft(pad(b)); F=[A[i]-B[i] for i in range(L)]; G=[A[i]+B[i] for i in range(L)]
    qs=[1.0,1.2,4/3,1.5,1.8,2.0]
    norms={}
    for q in qs:
        key=f'{q:.6g}'
        norms['A_'+key]=lp(A,q); norms['B_'+key]=lp(B,q); norms['F_'+key]=lp(F,q); norms['G_'+key]=lp(G,q)
    overlap=sum(abs(F[i])*abs(G[i]) for i in range(L))/L
    # local Cauchy over dyadic magnitude levels of |G|
    levels={}
    for x,y in zip(F,G):
        gy=abs(y)
        if gy==0: continue
        j=math.floor(math.log(gy,2))
        c,eF,eG=levels.get(j,(0,0.0,0.0))
        levels[j]=(c+1,eF+abs(x)**2,eG+gy**2)
    dyad=sum(math.sqrt((eF/L)*(eG/L)) for c,eF,eG in levels.values())
    # exact target m=X linear convolution values
    ca=cb=0.0
    for n in range(lo,X+1):
        k=X-n
        if 0<=k<=X: ca+=a[n]*a[k]; cb+=b[n]*b[k]
    # This target is zero with both factors in (X/2,X]; use m=3X/2 instead.
    m=3*X//2; ca=cb=0.0
    for n in range(lo,X+1):
        k=m-n
        if 0<=k<=X: ca+=a[n]*a[k]; cb+=b[n]*b[k]
    return {'X':X,'P':P,'small_primes':small,'cp':cp,'norms':norms,'overlap_FG_L1':overlap,'dyadic_cauchy_sum':dyad,'target_m':m,'conv_a':ca,'conv_b':cb,'conv_diff':ca-cb,'F_L2_sq_physical':sum(x*x for x in f)}

if __name__=='__main__':
    rows=[trial(2**k) for k in range(9,14)]
    Path(__file__).with_name('experiment_fft_pure.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
    for r in rows:
        n=r['norms'];X=r['X']
        print('X',X,'P',r['P'],'A1',round(n['A_1'],3),'A4/3',round(n['A_1.33333'],3),'A1.5',round(n['A_1.5'],3),'A2',round(n['A_2'],3),'F2',round(n['F_2'],3),'overlap/X',round(r['overlap_FG_L1']/X,3),'dyad/X',round(r['dyadic_cauchy_sum']/X,3),'convB/X',round(r['conv_b']/X,3),'diff/X',round(r['conv_diff']/X,3))
