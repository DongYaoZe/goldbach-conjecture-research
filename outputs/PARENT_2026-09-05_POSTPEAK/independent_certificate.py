"""Independent, non-blind parent check of G1032, 2026-09-05.

No child code is imported. All certified calculations use rational geometry
and interval +,-,*,/; logarithms are bounded by finite atanh series.
The baseline uses fourth-order interval jets and Simpson remainders.
The gain uses a NEW positive-series formula for the sieve integral, together
with a proved decreasing derivative and an inscribed rectangle lower sum.
An interval for that lower sum is NOT an interval for the full gain integral.
"""
from fractions import Fraction as Q
from bisect import bisect_right
from pathlib import Path
import json
import time
import mpmath as mp

iv = mp.iv
iv.dps = 65
EPS = Q(1, 10**10)
LAM = 20*EPS
DELTA = Q(1,10**6)
S0 = Q(11251,100000)
SX = Q(147,1280)+LAM/5
S1 = Q(7,50)
PEAK = Q(25,128)
A = Q(175099,100000)
TARGET = Q(1233,625)
ORDER = 4

def I(x):
    if isinstance(x,Q):
        return iv.mpf(x.numerator)/x.denominator
    return iv.mpf(x)

def endpoint_q(z, high=False):
    sign, man, exp, _ = z._mpi_[1 if high else 0]
    q = Q((-1 if sign else 1)*man)
    return q*2**exp if exp >= 0 else q/Q(2**(-exp))

def lower_grid(z, digits=18):
    q=endpoint_q(z)
    scale=10**digits
    return Q((q.numerator*scale)//q.denominator,scale)

def bound_text(z):
    return {"lower_exact":str(endpoint_q(z)), "upper_exact":str(endpoint_q(z,True)),
            "interval":str(z)}

def ilog(z, terms=64):
    z=I(z)
    assert z.a > 0
    w=(z-1)/(z+1)
    w2=w*w
    power=w
    acc=I(0)
    for k in range(terms):
        acc += power/(2*k+1)
        power *= w2
    radius=I(abs(w).b)
    assert radius.b < 1
    rem=2*radius**(2*terms+1)/((2*terms+1)*(1-radius**2))
    return 2*acc+I([-1,1])*rem

class Jet:
    def __init__(self,x):
        if isinstance(x,Jet): self.c=x.c[:]
        elif isinstance(x,list): self.c=x
        else:self.c=[I(x)]+[I(0) for _ in range(ORDER)]
    def __add__(self,y):
        y=Jet(y);return Jet([a+b for a,b in zip(self.c,y.c)])
    __radd__=__add__
    def __neg__(self):return Jet([-a for a in self.c])
    def __sub__(self,y):return self+-Jet(y)
    def __rsub__(self,y):return Jet(y)+-self
    def __mul__(self,y):
        y=Jet(y)
        return Jet([sum((self.c[k]*y.c[n-k] for k in range(n+1)),I(0))
                    for n in range(ORDER+1)])
    __rmul__=__mul__
    def inverse(self):
        out=[1/self.c[0]]
        for n in range(1,ORDER+1):
            out.append(-sum((self.c[k]*out[n-k] for k in range(1,n+1)),I(0))/self.c[0])
        return Jet(out)
    def __truediv__(self,y):return self*Jet(y).inverse()
    def __rtruediv__(self,y):return Jet(y)*self.inverse()

def log(x):
    if not isinstance(x,Jet):return ilog(x)
    inv=x.inverse().c
    out=[ilog(x.c[0])]
    for n in range(1,ORDER+1):
        out.append(sum((k*x.c[k]*inv[n-k] for k in range(1,n+1)),I(0))/n)
    return Jet(out)

def integrands(x,c):
    g=log((1-2*x)/x)/(x*(1-x))
    return [
      8*log((1-3*x)/(2*x))*log((1+x)/(1-x))/(x*(1-x)),
      8*log((1-3*x)/(2*x))*c/(x*(1-x)),
      256*log((57-224*x)/(64*x))*c/(x*(57-160*x)),
      4*g*(log((9*x-1)/(1-x))-2+10*x),
      4*g*(x-log(1-x)),
      4*g*c
    ]

# Evaluate only the selected integrand: irrelevant logarithms can leave their
# positive domains outside the branch to which that integrand belongs.
def fun(k,x,c):
    if k==0:return 8*log((1-3*x)/(2*x))*log((1+x)/(1-x))/(x*(1-x))
    if k==1:return 8*log((1-3*x)/(2*x))*c/(x*(1-x))
    if k==2:return 256*log((57-224*x)/(64*x))*c/(x*(57-160*x))
    g=log((1-2*x)/x)/(x*(1-x))
    if k==3:return 4*g*(log((9*x-1)/(1-x))-2+10*x)
    if k==4:return 4*g*(x-log(1-x))
    if k==5:return 4*g*c
    raise ValueError(k)

def simpson(k,a,b,c,n=96):
    width=(b-a)/n
    total=I(0)
    for j in range(n):
        left=a+j*width;right=left+width;mid=(left+right)/2
        base=I(width)*(fun(k,I(left),c)+4*fun(k,I(mid),c)+fun(k,I(right),c))/6
        hull=iv.mpf([I(left).a,I(right).b])
        z=Jet([hull,I(1),I(0),I(0),I(0)])
        c4=fun(k,z,Jet(c)).c[4] # f''''/24
        rem=abs(c4)*I(width)**5/120
        total+=base+I([-1,1])*rem
    return total

def baseline(a=A):
    cap=1/a;b=2*cap-1;d=2-a;c=-ilog(I(a-1))
    assert Q(1,9)<b<PEAK and Q(2,9)<d<Q(1,3)
    assert Q(1,2)<cap<Q(29,50)
    ranges=[(Q(1,9),b,I(0)),(b,PEAK,c),(PEAK,Q(19,96),c),
            (Q(1,5),Q(2,9),I(0)),(Q(2,9),d,I(0)),(d,Q(1,3),c+I(d))]
    val=[simpson(k,lo,hi,par) for k,(lo,hi,par) in enumerate(ranges)]
    plus=sum(val[:3],I(0));minus=sum(val[3:],I(0))
    kval=4*(I(2-a)-ilog(I(a-1)))-plus+minus
    return kval-I(TARGET)

def lower1(s):return PEAK-s+DELTA
def lower2(s):return Q(19,160)-s/3-2*LAM/15+DELTA
def upper(s):return Q(25,96)-Q(4,3)*s-DELTA
def th0(s):return (1+s)/2
def th1(t):return Q(57,64)-Q(3,2)*t
def u0(s,v):return (th0(s)-LAM-s-v)/v
def u1(s,v):return (th1(s+v)-LAM-s-v)/v

def geometry():
    assert lower1(SX)==lower2(SX)
    verts=[]
    for sa,sb,lo in [(S0,SX,lower1),(SX,S1,lower2)]:
        verts.extend((s,v) for s in [sa,sb] for v in [lo(s),upper(s)])
    margins={}
    def keep(name,val):
        assert val>0,(name,val)
        margins[name]=min(margins.get(name,val),val)
    theta=Q(7,32)
    for s,v in verts:
        t=s+v
        keep("ordering",s-v);keep("base_cutoff",v-Q(1,20))
        keep("after_peak",t-PEAK);keep("t_source_cap",Q(107,480)-t)
        keep("old_first_vs_middle",(32-34*s)/39-th0(s))
        keep("old_first_vs_third",th1(s)-th0(s))
        keep("new_third_vs_first",(1+t)/2-th1(t))
        keep("new_third_vs_middle",(32-34*t)/39-th1(t))
        keep("new_level_gain",th1(t)-th0(s))
        keep("u0_above_3",u0(s,v)-3)
        keep("u1_below_5",5-u1(s,v))
        keep("old_full_second_cover",th0(s)-LAM-3*s)
        keep("outer_support",1/A-(th0(s)-LAM))
        keep("freeze_power",1-s-2*v)
        for nu in [4*EPS,Q(1,3)-4*EPS]:
            qa=nu-2*EPS;qb=t;qc=th1(t)-LAM-t-qa
            keep("Q1_positive",qa);keep("Q3_positive",qc)
            keep("P5.2_1",nu-EPS-qa)
            keep("P5.2_2",1-8*EPS-(2*nu+qb+2*qc))
            keep("P5.2_3",2-15*EPS-(theta+EPS+nu+qa+5*qb+2*qc))
            keep("P5.2_4",2-15*EPS-(2*theta*(nu+qc-qb)+nu+qa+5*qb+2*qc))
    keep("transfer_endpoint",Q(29,50)-1/A)
    keep("no_medium",Q(2,3)-Q(153,256))
    return {k:str(v) for k,v in margins.items()}

# I(u)=int_2^(u-1) log(t-1)/t dt.
# w=(u-3)/(u-1); coefficients c_j=(2/j) sum_{odd m<j}1/m.
# 0<c_j<=1, so the tail after degree M is <=w^(M+1)/(1-w).
def sieve_integral(u,degree=64):
    w=(u-3)/(u-1)
    assert Q(0)<=w<=Q(1,2)
    coeff=[Q(0),Q(0)]
    harmonic=Q(0)
    for j in range(2,degree+1):
        if (j-1)%2: harmonic+=Q(1,j-1)
        cj=2*harmonic/j
        assert 0<cj<=1
        coeff.append(cj)
    val=I(0)
    for cj in reversed(coeff):val=val*I(w)+I(cj)
    rem=I(w)**(degree+1)/(1-I(w))
    return val+iv.mpf([0,rem.b])

def derivative(u):
    j=1+sieve_integral(u)
    return (j-I(u/(u-1))*ilog(I(u-2)))/I(u*u)

def derivative_table(n=256):
    # Analytic proof in RESULT: D(u)=-Phi'(u) decreases on [3,5].
    # The next two certified inequalities supply its endpoint premises.
    assert ilog(I(3)).b < I(Q(4,3)).a
    assert derivative(Q(5)).a>0
    edge=[Q(3)+Q(2*j,n) for j in range(n+1)]
    values=[lower_grid(derivative(edge[j+1])) for j in range(n)]
    assert min(values)>0
    prefix=[Q(0)]
    for v in values:prefix.append(prefix[-1]+v*Q(2,n))
    def cumulative(x):
        assert edge[0]<=x<=edge[-1]
        k=min(n-1,bisect_right(edge,x)-1)
        return prefix[k]+values[k]*(x-edge[k])
    return cumulative,min(values)

def gain(ns=128,nv=128):
    primitive,worst=derivative_table()
    total=I(0);area=Q(0);used=0;dropped=0
    for sa,sb,lo in [(S0,SX,lower1),(SX,S1,lower2)]:
        ds=(sb-sa)/ns
        for i in range(ns):
            sl=sa+i*ds;sh=sl+ds
            vl=lo(sl);vh=upper(sh)
            if vl>=vh:continue
            dv=(vh-vl)/nv
            wlo=ilog(I((1+sl-2*LAM)/(1-sl+2*LAM)))
            for j in range(nv):
                va=vl+j*dv;vb=va+dv
                assert 3<u0(sh,vb) and u1(sl,va)<5
                left=u0(sl,va);right=u1(sh,vb)
                if left>=right:
                    dropped+=1;continue
                diff=primitive(right)-primitive(left)
                assert diff>0
                total+=4*wlo*I(diff*ds*dv/(sh*vb*vb))
                area+=ds*dv;used+=1
    return total,{"used":used,"dropped":dropped,"area":str(area),
                  "min_derivative_lower":str(worst),"grid":[ns,nv]}

def main():
    started=time.time()
    out={"scope":"finite real-coefficient certificate, not a Goldbach proof",
         "a":str(A),"geometry":geometry()}
    excess=baseline()
    print("INDEPENDENT_BASELINE_EXCESS",excess,flush=True)
    saving,meta=gain()
    print("INDEPENDENT_LOWER_SUM",saving,flush=True)
    # Only the expanded first-prime strip is downgraded from theta to theta-LAM.
    # phi'(u)<=1/2, W<1 imply loss <= LAM*(S0^-2-S1^-2).
    loss=LAM*(1/S0**2-1/S1**2)
    margin=saving-excess-I(loss)
    assert margin.a>0
    out.update(baseline_excess=bound_text(excess),gain_lower_sum=bound_text(saving),
       gain_metadata=meta,baseline_shrink_loss_upper=str(loss),
       repaired_margin=bound_text(margin),
       simple_gain_lower=str(lower_grid(saving,12)),
       simple_margin_lower=str(lower_grid(margin,12)),
       elapsed_seconds=round(time.time()-started,3),verdict="FINITE_CERTIFICATE_PASS")
    Path(__file__).with_name("certificate.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
    print("BASELINE_SHRINK_LOSS_UPPER",loss,flush=True)
    print("REPAIRED_MARGIN",margin,flush=True)
    print("FINITE_CERTIFICATE_PASS",flush=True)

if __name__=="__main__":
    main()
