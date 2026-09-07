from __future__ import annotations
import math
from fractions import Fraction as Q

EPS=Q(1,10_000_000_000); SH=20*EPS
SLO=Q(1,9); SHI=Q(25,128)

def theta(x:Q)->Q:
    return min((1+x)/2,(Q(32)-34*x)/39,Q(57,64)-Q(3,2)*x)

def h(x:float)->float:
    if x<=2: return 0.0
    if x<=4: return math.log(x-1)/x
    raise ValueError(x)

def lower_sum(a:Q, ns=72,nr=96,nt=96):
    U=Q(1,1)/a
    total=0.0; cells=0
    # normalized r=v/s, t=w/v. Midpoint-free box lower sum using corner tests.
    # We use ordinary doubles only diagnostically in this file; rigorous iv version follows.
    for i in range(ns):
        sa=SLO+(SHI-SLO)*i/ns; sb=SLO+(SHI-SLO)*(i+1)/ns
        # W(s) is increasing; lower endpoint suffices.
        T=min(U, theta(sa)-SH)
        if T<=Q(1,2): continue
        W=math.log(float(T/(1-T)))
        for j in range(nr):
            ra=Q(j,nr); rb=Q(j+1,nr)
            if ra==0: continue
            va=sa*ra; vb=sb*rb
            # enforce v<s strictly and old T2 winner theta(s+v) on whole box by corner enumeration.
            vals=[]
            for s in (sa,sb):
                for r in (ra,rb):
                    v=s*r
                    vals.append((theta(s+v),theta(s),theta(v)))
            if not all(x>max(y,z) for x,y,z in vals): continue
            # complete old-level third-prime cover: T2*-s-3v >0 on whole box.
            if min(theta(s+v)-SH-s-3*v for s in (sa,sb) for r in (ra,rb) for v in (s*r,)) <=0: continue
            for k in range(nt):
                ta=Q(k,nt); tb=Q(k+1,nt)
                if ta==0: continue
                # corners for all legality and u range.
                ok=True; integrand_los=[]
                for s in (sa,sb):
                    for r in (ra,rb):
                        v=s*r
                        T2=theta(s+v)-SH
                        for t in (ta,tb):
                            w=v*t
                            T7=theta(v+w)-SH
                            if not (w<v<s): ok=False; continue
                            if T7 < 2*s+v+w: ok=False; continue
                            if T7 <= T2: ok=False; continue
                            if s+v+2*w >= 1: ok=False; continue
                            u0=(T2-s-v-w)/w; u1=(T7-s-v-w)/w
                            if not (Q(2)<u0<u1<Q(4)): ok=False; continue
                if not ok: continue
                # conservative monotone factors: 1/s >=1/sb, 1/v>=1/vb, 1/w^2>=1/wb^2.
                # h is increasing on [2,4]; lower difference needs interval/corner search; diagnostic grid samples corners.
                dh=1e100
                for s in (sa,sb):
                    for r in (ra,rb):
                        v=s*r; T2=theta(s+v)-SH
                        for t in (ta,tb):
                            w=v*t; T7=theta(v+w)-SH
                            u0=float((T2-s-v-w)/w); u1=float((T7-s-v-w)/w)
                            dh=min(dh,h(u1)-h(u0))
                if dh<=0: continue
                wb=vb*tb
                f_lo=4*W/float(sb*vb*wb*wb)*dh
                vol=float((sb-sa)*(rb-ra)*(tb-ta))
                # dv dw Jacobian from (r,t): v=sr,w=v t => |d(v,w)/d(r,t)|=s^2 r.
                # lower Jacobian s^2 r uses sa^2*ra.
                total += f_lo*vol*float(sa*sa*ra)
                cells+=1
    return total,cells

for a in [Q('1.7498'),Q('1.7497'),Q('1.7496')]:
    z,c=lower_sum(a,ns=48,nr=64,nt=64)
    print(a,float(a),'diagnostic_box_lower',z,'cells',c)
