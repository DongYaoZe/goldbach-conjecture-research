import sys, os, math
sys.path.insert(0,os.path.dirname(__file__))
import full_diag as F
from scipy.integrate import quad

def product_bin(s,lo,hi):
    vmax=F.product_vmax(s); old=F.ths(s)
    if vmax<=0:return 0.0
    def f(v):
        u0=(old-s-v)/v
        if not (lo<=u0<hi): return 0.0
        u1=(F.ths(s+v)-s-v)/v
        return max(0,F.Phi(u0)-F.Phi(u1))/v**2
    return quad(f,1e-9,vmax,epsabs=1e-10,epsrel=1e-7,points=[vmax],limit=300)[0]

def switched_bin(s,lo,hi):
    a=F.switched_vmin(s);b=s;old=F.ths(s)
    def f(v):
        u0=(old-s-v)/v
        if not(lo<=u0<hi):return 0
        u1=(F.ths(v)-s-v)/v
        return max(0,F.Phi(u0)-F.Phi(u1))/v**2
    return quad(f,a,b,epsabs=1e-10,epsrel=1e-7,limit=300)[0]

def val(a,lo,hi):
    p=quad(lambda s:4*F.W(a,s)/s*product_bin(s,lo,hi),F.S0,F.PEAK,epsabs=1e-8,epsrel=1e-6,limit=200)[0]
    q=quad(lambda s:4*F.W(a,s)/s*switched_bin(s,lo,hi),F.PEAK,F.S1,epsabs=1e-8,epsrel=1e-6,limit=200)[0]
    return p,q
if __name__=='__main__':
    a=1.75094
    bins=[(1,2),(2,3),(3,4),(4,5),(5,6),(6,8),(8,10),(10,20),(20,1e9)]
    tt=0
    for b in bins:
        x=val(a,*b);tt+=sum(x);print(b,x,sum(x))
    print('sum',tt,'full',F.fullgain(a))
