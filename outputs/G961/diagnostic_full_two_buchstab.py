import numpy as np, math
from scipy.interpolate import PchipInterpolator
from scipy.integrate import quad

M=10000; h=1/M; UMAX=30.0
n=int(UMAX*M)+1
u=np.arange(n)*h
Phi=np.full(n,np.nan); phi=np.full(n,np.nan)
mask=(u>=1)&(u<=3); Phi[mask]=1/u[mask]
mask=(u>=0)&(u<=2); phi[mask]=0.0
mask=(u>=2)&(u<=4); phi[mask]=np.log(u[mask]-1)/u[mask]
A=np.full(n,np.nan); B=np.full(n,np.nan)
known=np.where(~np.isnan(Phi))[0]; A[known]=u[known]*Phi[known]
known=np.where(~np.isnan(phi))[0]; B[known]=u[known]*phi[known]
start3=int(3*M); start4=int(4*M)
for i in range(start3+1,n):
    j0=i-M-1; j1=i-M
    A[i]=A[i-1]+0.5*h*(phi[j0]+phi[j1])
    Phi[i]=A[i]/u[i]
    if i>start4:
        B[i]=B[i-1]+0.5*h*(Phi[j0]+Phi[j1])
        phi[i]=B[i]/u[i]
for x in [4,5,6,8,10,15,20,30]:
    i=round(x*M); print('sieve',x,Phi[i],phi[i],Phi[i]-phi[i])
P=PchipInterpolator(u[int(M):],Phi[int(M):])
peak=25/128
smin=1/9; smax=19/96; legal_t=107/480

def theta(x): return (1+x)/2 if x<=peak else 57/64-1.5*x

def vmax_left(s):
    if s < 107/960: return s
    if s < 9/80: return legal_t-s
    return 25/96 - 4*s/3

def vmin_right(s): return 25/32 - 3*s

def inner(s):
    ths=theta(s)
    if s<peak:
        vm=vmax_left(s)
        def u1of(v): return (theta(s+v)-s-v)/v
        lo=0.0; hi=vm
        for _ in range(70):
            mid=(lo+hi)/2
            if u1of(mid)>UMAX: lo=mid
            else: hi=mid
        vt=hi
        def integr(v):
            u0=(ths-s-v)/v; u1=u1of(v)
            return (float(P(u0))-float(P(u1)))/(s*v*v)
        return quad(integr,vt,vm,epsabs=2e-12,epsrel=2e-10,limit=250)[0],vt
    else:
        vl=vmin_right(s); vm=s
        def integr(v):
            u0=(ths-s-v)/v; u1=(theta(v)-s-v)/v
            return (float(P(u0))-float(P(u1)))/(s*v*v)
        return quad(integr,vl,vm,epsabs=2e-12,epsrel=2e-10,limit=250)[0],vl

def W(a,s):
    b=2/a-1
    return math.log((1+s)/(1-s)) if s<b else -math.log(a-1)

def E2(a):
    b=2/a-1
    pts=sorted(set([smin,107/960,9/80,b,peak,smax]))
    pts=[x for x in pts if smin<=x<=smax]
    total=0.0
    for aa,bb in zip(pts[:-1],pts[1:]):
        if bb<=aa: continue
        total += quad(lambda s:4*W(a,s)*inner(s)[0],aa,bb,epsabs=2e-10,epsrel=5e-7,limit=150)[0]
    return total

for s in [smin,0.112,0.12,0.14,0.16,0.18,0.194,0.196,0.1975]:
    val,vb=inner(s); print('inner',s,val,'vboundary',vb)
for a in [1.7510558,1.751,1.7505,1.75,1.749]: print('E2',a,E2(a))
