import numpy as np, math

def dn(x): return np.nextafter(float(x), -math.inf)
def up(x): return np.nextafter(float(x), math.inf)

def mul_lo(a,b): return dn(a*b)
def mul_hi(a,b): return up(a*b)
def add_lo(a,b): return dn(a+b)
def add_hi(a,b): return up(a+b)

def build(M=10000, UMAX=30):
    h=1.0/M; n=UMAX*M+1
    Plo=np.full(n,np.nan); Phi=np.full(n,np.nan)
    flo=np.full(n,np.nan); fhi=np.full(n,np.nan)
    Alo=np.full(n,np.nan); Ahi=np.full(n,np.nan)
    Blo=np.full(n,np.nan); Bhi=np.full(n,np.nan)
    # Phi exact M/i on [1,3]
    for i in range(M,3*M+1):
        z=M/i; Plo[i]=dn(z); Phi[i]=up(z); Alo[i]=dn(1.0); Ahi[i]=up(1.0)
    for i in range(0,2*M+1): flo[i]=dn(0.0); fhi[i]=up(0.0)
    for i in range(2*M,4*M+1):
        x=i/M; z=math.log(x-1)/x
        flo[i]=np.nextafter(z,-math.inf); fhi[i]=np.nextafter(z,math.inf)
        zz=math.log(x-1)
        Blo[i]=np.nextafter(zz,-math.inf); Bhi[i]=np.nextafter(zz,math.inf)
    for i in range(3*M+1,n):
        jl=i-M-1; jr=i-M
        Alo[i]=add_lo(Alo[i-1],mul_lo(h,flo[jl]))
        Ahi[i]=add_hi(Ahi[i-1],mul_hi(h,fhi[jr]))
        x=i/M
        Plo[i]=dn(Alo[i]/x); Phi[i]=up(Ahi[i]/x)
        if i>4*M:
            Blo[i]=add_lo(Blo[i-1],mul_lo(h,Plo[jr]))
            Bhi[i]=add_hi(Bhi[i-1],mul_hi(h,Phi[jl]))
            flo[i]=dn(Blo[i]/x); fhi[i]=up(Bhi[i]/x)
    return h,Plo,Phi,flo,fhi

if __name__=='__main__':
    M=10000; h,lo,hi,flo,fhi=build(M,30)
    for x in [4,5,6,8,10,15,20,30]:
        i=int(round(x*M)); print(x,lo[i],hi[i],hi[i]-lo[i],flo[i],fhi[i],fhi[i]-flo[i], 'gap',hi[i]-flo[i])
