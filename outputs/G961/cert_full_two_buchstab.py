from __future__ import annotations
import numpy as np, math
from fractions import Fraction as Q
from interval_sieve_grid import build

PEAK=25/128
SMIN=1/9
SMAX=19/96
SA=107/960
SB=9/80
LEGAL=107/480
DP=103/256
UMAX=30

# normalized limiting value F/(2e^gamma) -> 1/(2e^gamma)
try:
    import mpmath as mp
    mp.mp.dps=60
    L0=float(1/(2*mp.e**mp.euler))
except Exception:
    L0=0.2807297417834426
LLO=np.nextafter(L0,-math.inf); LHI=np.nextafter(L0,math.inf)

def dn(x): return np.nextafter(float(x),-math.inf)
def up(x): return np.nextafter(float(x),math.inf)

def make_grid(M=10000):
    h,Plo,Phi,flo,fhi=build(M,UMAX)
    n=len(Plo)
    clo=np.zeros(n); chi=np.zeros(n)
    i0=M
    # integral from 1 to grid point by monotone right/left sums
    for i in range(i0+1,n):
        clo[i]=dn(clo[i-1]+dn(h*Plo[i]))
        chi[i]=up(chi[i-1]+up(h*Phi[i-1]))
    return M,h,Plo,Phi,flo,fhi,clo,chi

def pbound(u,G):
    M,h,plo,phi,fl,fh,cl,ch=G
    if u<=1:
        z=1/u; return dn(z),up(z)
    if u<=3:
        z=1/u; return dn(z),up(z)
    if u>=UMAX:
        return LLO,phi[-1]
    k=int(math.floor(u*M))
    if k>=len(plo)-1:k=len(plo)-2
    return plo[k+1],phi[k]

def fbound(u,G):
    M,h,plo,phi,fl,fh,cl,ch=G
    if u<=2: return dn(0.0),up(0.0)
    if u<=4:
        z=math.log(u-1)/u
        return dn(z),up(z)
    if u>=UMAX:
        return fl[-1],LHI
    k=int(math.floor(u*M))
    if k>=len(fl)-1:k=len(fl)-2
    return fl[k],fh[k+1]

def diff_derivative_bounds(u0s,u1s,G):
    # Phi(u0)-Phi(u1)=integral_{u0}^{u1} (Phi(t)-phi(t-1))/t dt.
    # Monotonic Phi down / phi up gives a correlated enclosure without subtracting close Phi boxes.
    cs=[b-a for a,b in zip(u0s,u1s)]
    cmin=max(0.0,min(cs)); cmax=max(0.0,max(cs))
    tmin=min(u0s); tmax=max(u1s)
    plo_max,_=pbound(tmax,G); _,fhi_max=fbound(tmax-1,G)
    numlo=max(0.0,dn(plo_max-fhi_max)); qlo=dn(numlo/tmax) if numlo>0 else 0.0
    _,phi_min=pbound(tmin,G); flo_min,_=fbound(tmin-1,G)
    numhi=max(0.0,up(phi_min-flo_min)); qhi=up(numhi/tmin)
    return dn(cmin*qlo),up(cmax*qhi)

def int_phi_bounds(a,b,G):
    assert b>=a
    M,h,plo,phi,fl,fh,cl,ch=G
    if b<=a:return 0.0,0.0
    # beyond table: monotone sandwich by limit and last upper value
    if a>=UMAX:
        return dn((b-a)*LLO),up((b-a)*phi[-1])
    tail_lo=tail_hi=0.0
    if b>UMAX:
        tail=b-UMAX
        tail_lo=dn(tail*LLO); tail_hi=up(tail*phi[-1]); b=UMAX
    ia=int(math.floor(a*M)); ib=int(math.floor(b*M))
    if ia< M: ia=M
    if ib>=len(plo)-1: ib=len(plo)-2
    lo=0.0; hi=0.0
    if ia==ib:
        length=b-a
        lo=dn(length*plo[ia+1]); hi=up(length*phi[ia])
    else:
        xnext=(ia+1)/M
        length=xnext-a
        lo=dn(length*plo[ia+1]); hi=up(length*phi[ia])
        j0=ia+1; j1=ib
        if j1>j0:
            lo=dn(lo + (cl[j1]-cl[j0]))
            hi=up(hi + (ch[j1]-ch[j0]))
        xleft=ib/M
        length=b-xleft
        if length>0:
            lo=dn(lo+dn(length*plo[ib+1])); hi=up(hi+up(length*phi[ib]))
    return dn(lo+tail_lo),up(hi+tail_hi)

def Wbounds(a,sa,sb):
    # Enclose the exact decimal/rational target represented by the input float
    # between adjacent binary floats.  W_a(s) is pointwise decreasing in a.
    alo=dn(a); ahi=up(a)
    def one(aa,s):
        b=2/aa-1
        C=-math.log(aa-1)
        return math.log((1+s)/(1-s)) if s<b else C
    vals_lo=[one(ahi,sa),one(ahi,sb)]
    vals_hi=[one(alo,sa),one(alo,sb)]
    blo=2/ahi-1; bhi=2/alo-1
    if sa<blo<sb: vals_lo.append(-math.log(ahi-1))
    if sa<bhi<sb: vals_hi.append(-math.log(alo-1))
    return dn(min(vals_lo)),up(max(vals_hi))

def a1_interval(a,G,NS=400):
    # Source-compact A1 only: retain cells with u1<=30, equivalently
    # v >= (1-s)/61.  The exact v-antiderivative is
    # A^{-1}[int_U^{U+1/2} Phi - int_{29.5}^{30} Phi], A=(1-s)/2.
    # This deliberately discards the v->0 tail from the LOWER certificate.
    scut=1397/7680  # U(scut)=29.5, hence u1=30 at the upper-v endpoint
    total_lo=0.0; total_hi=0.0
    edges=np.linspace(SMIN,scut,NS+1)
    def U(s): return ((1-s)/2)/(PEAK-s)-1
    tail_lo,tail_hi=int_phi_bounds(29.5,30.0,G)
    for sa,sb in zip(edges[:-1],edges[1:]):
        ulo,uhi=U(sa),U(sb)
        jl_lo,jl_hi=int_phi_bounds(uhi,uhi+0.5,G)
        ju_lo,ju_hi=int_phi_bounds(ulo,ulo+0.5,G)
        jlo=max(0.0,dn(jl_lo-tail_hi))
        jhi=max(0.0,up(ju_hi-tail_lo))
        wlo,whi=Wbounds(a,sa,sb)
        # 1/(sA)=2/(s(1-s)), decreasing here
        flo=dn(2/(sb*(1-sb))); fhi=up(2/(sa*(1-sa)))
        ds=sb-sa
        total_lo=dn(total_lo+dn(4*wlo*flo*jlo*ds))
        total_hi=up(total_hi+up(4*whi*fhi*jhi*ds))
    return total_lo,total_hi,0.0

def rect_branch(a,G,slo,shi,l,u,u0fun,u1fun,NS=180,NY=180):
    # exact affine map v=l(s)+y(u(s)-l(s)), y in [0,1]
    total_lo=0.0; total_hi=0.0
    # split at outer W breakpoint
    b=2/a-1
    cuts=[slo]
    if slo<b<shi:cuts.append(b)
    cuts.append(shi)
    for aa,bb in zip(cuts[:-1],cuts[1:]):
        sedges=np.linspace(aa,bb,NS+1)
        yedges=np.linspace(0.0,1.0,NY+1)
        for sa,sb in zip(sedges[:-1],sedges[1:]):
            wlo,whi=Wbounds(a,sa,sb)
            for ya,yb in zip(yedges[:-1],yedges[1:]):
                vals=[]; u0s=[]; u1s=[]; widths=[]
                for ss in (sa,sb):
                    ll=l(ss); uu=u(ss); width=uu-ll; widths.append(width)
                    for yy in (ya,yb):
                        vv=ll+yy*width
                        vals.append(vv); u0s.append(u0fun(ss,vv)); u1s.append(u1fun(ss,vv))
                vmin=min(vals); vmax=max(vals)
                if vmin<=0: continue
                u0min,u0max=min(u0s),max(u0s); u1min,u1max=min(u1s),max(u1s)
                dlo,dhi=diff_derivative_bounds(u0s,u1s,G)
                widthlo=min(widths); widthhi=max(widths)
                faclo=dn(wlo*widthlo/(sb*vmax*vmax))
                fachi=up(whi*widthhi/(sa*vmin*vmin))
                area=(sb-sa)*(yb-ya)
                total_lo=dn(total_lo+dn(4*faclo*dlo*area))
                total_hi=up(total_hi+up(4*fachi*dhi*area))
    return total_lo,total_hi

def a2_1d_interval(a,G,NS=6000):
    # A2 admits an exact v-antiderivative after x=1/v:
    # int [Phi(u0)-Phi(u1)] dv/v^2
    # = A^{-1} int Phi - B^{-1} int Phi,
    # A=(1-s)/2, B=57/64-5s/2.  Bound this 1D s-integral panelwise.
    s2cut=727/3920
    total_lo=0.0; total_hi=0.0
    # piecewise source-legal upper v walls
    pieces=[(SMIN,SA,lambda s:s),
            (SA,SB,lambda s:LEGAL-s),
            (SB,s2cut,lambda s:25/96-4*s/3)]
    def A(s): return (1-s)/2
    def B(s): return 57/64-2.5*s
    def u0(s,v): return A(s)/v-1
    def u1(s,v): return B(s)/v-2.5
    for pa,pb,ufun in pieces:
        # proportional panel allocation, at least 8 each
        n=max(8,int(round(NS*(pb-pa)/(s2cut-SMIN))))
        edges=np.linspace(pa,pb,n+1)
        for sa,sb in zip(edges[:-1],edges[1:]):
            # Endpoint functions are monotone on each of the three linear-wall pieces;
            # min/max of endpoint values therefore occur at sa,sb.
            vals0lo=[]; vals0hi=[]; vals1lo=[]; vals1hi=[]
            for ss in (sa,sb):
                l=PEAK-ss; u=ufun(ss)
                vals0lo.append(u0(ss,u)); vals0hi.append(u0(ss,l))
                vals1lo.append(u1(ss,u)); vals1hi.append(u1(ss,l))
            a0min=min(vals0lo); a0max=max(vals0lo)
            b0min=min(vals0hi); b0max=max(vals0hi)
            a1min=min(vals1lo); a1max=max(vals1lo)
            b1min=min(vals1hi); b1max=max(vals1hi)
            # Lower/upper integral bounds use monotonicity of integral endpoints.
            j0lo,j0hi = int_phi_bounds(a0max,b0min,G) if b0min>=a0max else (0.0,int_phi_bounds(a0min,b0max,G)[1])
            if b0min>=a0max:
                j0hi=int_phi_bounds(a0min,b0max,G)[1]
            j1lo,j1hi = int_phi_bounds(a1max,b1min,G) if b1min>=a1max else (0.0,int_phi_bounds(a1min,b1max,G)[1])
            if b1min>=a1max:
                j1hi=int_phi_bounds(a1min,b1max,G)[1]
            invAlo=dn(1/A(sa)); invAhi=up(1/A(sb))
            invBlo=dn(1/B(sa)); invBhi=up(1/B(sb))
            Ilo=max(0.0,dn(invAlo*j0lo-invBhi*j1hi))
            Ihi=max(0.0,up(invAhi*j0hi-invBlo*j1lo))
            wlo,whi=Wbounds(a,sa,sb)
            faclo=dn(wlo/sb); fachi=up(whi/sa)
            ds=sb-sa
            total_lo=dn(total_lo+dn(4*faclo*Ilo*ds))
            total_hi=up(total_hi+up(4*fachi*Ihi*ds))
    # same rigorous high-u tail as before
    _,PhiHi30=pbound(30,G); phiLo29=G[4][int(29*G[0])+1] if int(29*G[0])+1<len(G[4]) else G[4][-1]
    G0=max(0.0,PhiHi30-phiLo29)
    C=Wbounds(a,s2cut,PEAK)[1]
    delta=PEAK-s2cut
    Mden=DP-5*delta/6
    tail=up(2*G0*C*delta/(3*s2cut*Mden))
    return total_lo,up(total_hi+tail),tail

def full_E2_interval(a,M=10000,NS1=400,NS2=180,NY=180,NSA2=6000):
    G=make_grid(M)
    a1lo,a1hi,a1tail=a1_interval(a,G,NS1)
    thleft=lambda s:(1+s)/2
    u0L=lambda s,v:(thleft(s)-s-v)/v
    u1A2=lambda s,v:(57/64-2.5*(s+v))/v
    # A2: use exact v-antiderivative and a 1D interval enclosure.
    A2lo,A2hi,tailA2=a2_1d_interval(a,G,NSA2)
    _,PhiHi30=pbound(30,G); phiLo29=G[4][int(29*G[0])+1] if int(29*G[0])+1<len(G[4]) else G[4][-1]
    G0=max(0.0,PhiHi30-phiLo29)
    # right wing B1/B2
    thR=lambda s:57/64-1.5*s
    u0R=lambda s,v:(thR(s)-s-v)/v
    u1B1=lambda s,v:(0.5-s-0.5*v)/v
    u1B2=lambda s,v:(57/64-s-2.5*v)/v
    veq=lambda s:25/32-3*s
    lo1,hi1=rect_branch(a,G,PEAK,SMAX,veq,lambda s:PEAK,u0R,u1B1,NS2,NY)
    lo2,hi2=rect_branch(a,G,PEAK,SMAX,lambda s:PEAK,lambda s:s,u0R,u1B2,NS2,NY)
    total_lo=dn(a1lo+A2lo+lo1+lo2)
    total_hi=up(a1hi+A2hi+hi1+hi2)
    return total_lo,total_hi,{'A1':(a1lo,a1hi),'A1tail':a1tail,'A2':(A2lo,A2hi),'A2tail':tailA2,'B1':(lo1,hi1),'B2':(lo2,hi2),'G0':G0,'gridgap30':G[3][-1]-G[4][-1]}

if __name__=='__main__':
    import argparse,time
    ap=argparse.ArgumentParser(); ap.add_argument('--M',type=int,default=10000); ap.add_argument('--NS1',type=int,default=300); ap.add_argument('--NS2',type=int,default=140); ap.add_argument('--NY',type=int,default=140); ap.add_argument('--NSA2',type=int,default=6000); ap.add_argument('--a',type=float,nargs='*',default=[1.750937,1.750939]); args=ap.parse_args()
    for a in args.a:
        t=time.time(); lo,hi,parts=full_E2_interval(a,args.M,args.NS1,args.NS2,args.NY,args.NSA2); print('a',a,'E2_interval',lo,hi,'width',hi-lo,'parts',parts,'secs',time.time()-t)
