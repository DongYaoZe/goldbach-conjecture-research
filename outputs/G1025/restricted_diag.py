import sys,os,math
sys.path.insert(0,os.path.dirname(__file__))
import full_diag as F
from scipy.integrate import quad
from scipy.optimize import brentq
CUT=6.0

def pin(s):
    vmax=F.product_vmax(s);old=F.ths(s)
    if vmax<=0:return 0
    # u0=(old-s-v)/v <= CUT iff v >= (old-s)/(CUT+1)
    lo=max(0.0,(old-s)/(CUT+1))
    if lo>=vmax:return 0
    def f(v):
        u0=(old-s-v)/v;u1=(F.ths(s+v)-s-v)/v
        # exact diagnostic; for certificate if u1>CUT monotonicity permits replacing Phi(u1) by Phi(CUT), which is larger and weakens gain
        right=F.Phi(u1) if u1<=CUT else F.Phi(CUT)
        return max(0,F.Phi(u0)-right)/v**2
    return quad(f,lo,vmax,epsabs=2e-11,epsrel=5e-10,limit=300)[0]

def sin(s):
    lo=F.switched_vmin(s);hi=s;old=F.ths(s)
    lo=max(lo,(old-s)/(CUT+1))
    if lo>=hi:return 0
    def f(v):
        u0=(old-s-v)/v;u1=(F.ths(v)-s-v)/v
        right=F.Phi(u1) if u1<=CUT else F.Phi(CUT)
        return max(0,F.Phi(u0)-right)/v**2
    return quad(f,lo,hi,epsabs=2e-11,epsrel=5e-10,limit=300)[0]

def gain(a):
    p=quad(lambda s:4*F.W(a,s)/s*pin(s),F.S0,F.PEAK,epsabs=2e-10,epsrel=1e-7,points=[107/960,9/80],limit=300)[0]
    q=quad(lambda s:4*F.W(a,s)/s*sin(s),F.PEAK,F.S1,epsabs=2e-10,epsrel=1e-7,limit=300)[0]
    return p+q,p,q

def fun(a):return F.oldK(a)-1.9728-gain(a)[0]
if __name__=='__main__':
 for a in [1.75094,1.750939,1.7509385,1.750938]:print(a,F.oldK(a)-1.9728,gain(a),fun(a))
 r=brentq(fun,1.75093,1.75095,xtol=1e-13);print('root',r,gain(r),F.oldK(r)-1.9728)
 # switched parameter extrema sample
 for s in [F.PEAK+1e-8,F.S1-1e-8]:
  lo=F.switched_vmin(s);hi=s
  for v in [lo+1e-8,hi-1e-8]:
   u0=(F.ths(s)-s-v)/v;u1=(F.ths(v)-s-v)/v;print('sw',s,v,u0,u1)
