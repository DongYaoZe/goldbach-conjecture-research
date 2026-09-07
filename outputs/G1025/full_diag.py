import math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.interpolate import PchipInterpolator

EPS=1e-10
LAM=20*EPS
PEAK=25/128
S0=1/9
S1=19/96
A_LI=1.9728

# normalized linear sieve functions Phi=F/(2e^gamma), phi=f/(2e^gamma)
# integrate delay ODE in unit segments, store dense solutions for G=u Phi, H=u phi.
segments=[]
def GH(u):
    if u<=2.0:
        return (1.0,0.0)
    if u<=3.0:
        return (1.0,math.log(u-1.0))
    if u<=4.0 and not segments:
        # not used after build starts
        pass
    if abs(u-round(u))<1e-13 and u>=4:
        idx=int(round(u))-4
    else:
        idx=int(math.floor(u))-3
    idx=max(0,min(idx,len(segments)-1))
    return tuple(segments[idx].sol(u))

# segment [3,4] starts G(3)=1,H(3)=log2
for n in range(3,80):
    if n==3:
        y0=(1.0,math.log(2.0))
    else:
        y0=segments[-1].sol(float(n))
    def rhs(t,y):
        z=GH(t-1.0)
        return [z[1]/(t-1.0), z[0]/(t-1.0)]
    sol=solve_ivp(rhs,(n,n+1),y0,rtol=2e-13,atol=2e-15,method='DOP853',dense_output=True,max_step=.03)
    segments.append(sol)

def Phi(u):
    if u<=3.0: return 1.0/u
    return GH(u)[0]/u

# Old Route417 coefficient copied as ordinary high-accuracy quadrature from G959/G856 formula
def oldK(a):
    U=1/a; b=2*U-1; d=2-a; C=-math.log(a-1); C3=C+d
    f1=lambda s: math.log((1-3*s)/(2*s))*math.log((1+s)/(1-s))/(s*(1-s))
    f2=lambda s: math.log((1-3*s)/(2*s))/(s*(1-s))
    f3=lambda s: math.log((57-224*s)/(64*s))/(s*(57-160*s))
    g=lambda s: math.log((1-2*s)/s)/(s*(1-s))
    j1=lambda s: g(s)*(math.log((9*s-1)/(1-s))-2+10*s)
    j2=lambda s: g(s)*(s-math.log(1-s))
    I1=quad(f1,1/9,b,epsabs=2e-13,epsrel=2e-13,limit=300)[0]
    I2=quad(f2,b,25/128,epsabs=2e-13,epsrel=2e-13,limit=300)[0]
    I3=quad(f3,25/128,19/96,epsabs=2e-13,epsrel=2e-13,limit=300)[0]
    J1=quad(j1,1/5,2/9,epsabs=2e-13,epsrel=2e-13,limit=300)[0]
    J2=quad(j2,2/9,d,epsabs=2e-13,epsrel=2e-13,limit=300)[0]
    J3=quad(g,d,1/3,epsabs=2e-13,epsrel=2e-13,limit=300)[0]
    Eplus=8*I1+8*C*I2+256*C*I3
    Eminus=4*J1+4*J2+4*C3*J3
    return 4*(d+C)-(Eplus-Eminus)

def theta(t): return min((1+t)/2,(32-34*t)/39,57/64-1.5*t)
def ths(t): return theta(t)-LAM

def W(a,s):
    U=min(1/a,ths(s))
    if U<=.5:return 0.0
    return math.log(U/(1-U))

def product_vmax(s):
    # Full source-legal product branch.  The earlier 107/480-s wall was only
    # where the single assignment Q2=ell*p ceased to cover all nu<=1/3.
    # A second legal assignment covers the remaining nu-tail, so the true
    # coefficient-level boundary is only physical order plus positive gain.
    return min(s,(25/32-4*s)/3)

def gain_inner_product(s):
    vmax=product_vmax(s)
    if vmax<=0:return 0.0
    old=ths(s)
    def f(v):
        u0=(old-s-v)/v
        u1=(ths(s+v)-s-v)/v
        d=Phi(u0)-Phi(u1)
        return max(0.0,d)/(v*v)
    # substitution v=vmax*x^2 to regularize v->0
    def fx(x):
        if x==0:return 0.0
        v=vmax*x*x
        return f(v)*2*vmax*x
    return quad(fx,0,1,epsabs=2e-11,epsrel=5e-10,limit=300)[0]

def switched_vmin(s): return 25/32-3*s

def gain_inner_switched(s):
    lo=switched_vmin(s); hi=s
    if lo>=hi:return 0.0
    old=ths(s)
    def f(v):
        u0=(old-s-v)/v
        u1=(ths(v)-s-v)/v
        return max(0.0,Phi(u0)-Phi(u1))/(v*v)
    return quad(f,lo,hi,epsabs=2e-11,epsrel=5e-10,limit=300)[0]

def fullgain(a):
    # split at exact product vmax switches and W saturation roots/peak.
    bps=[S0,107/960,9/80,PEAK,S1]
    # theta(s)=1/a crossings can occur first and descending branches.
    # scan roots and add.
    xs=np.linspace(S0,S1,1001)
    yy=[ths(x)-1/a for x in xs]
    for i in range(len(xs)-1):
        if yy[i]*yy[i+1]<0:
            bps.append(brentq(lambda z:ths(z)-1/a,xs[i],xs[i+1]))
    bps=sorted(set(round(x,15) for x in bps))
    total=0.0
    for aa,bb in zip(bps,bps[1:]):
        if bb<=PEAK+1e-14:
            fun=lambda s:4*W(a,s)/s*gain_inner_product(s)
        elif aa>=PEAK-1e-14:
            fun=lambda s:4*W(a,s)/s*gain_inner_switched(s)
        else:
            continue
        val=quad(fun,aa,bb,epsabs=2e-10,epsrel=3e-8,limit=200)[0]
        total+=val
    return total

def froot(a): return oldK(a)-fullgain(a)-A_LI

if __name__=='__main__':
    for u in [1,2,3,4,5,6,8,10,20,50]: print('Phi',u,Phi(float(u)))
    for a in [1.7510548,1.751,1.75094,1.75093809]:
        g=fullgain(a); print('a',a,'oldexcess',oldK(a)-A_LI,'gain',g,'newexcess',froot(a))
    r=brentq(froot,1.7508,1.7510,xtol=2e-13)
    print('ROOT',repr(r),'gain',fullgain(r),'oldexcess',oldK(r)-A_LI)
