from __future__ import annotations
from fractions import Fraction as Q
import mpmath as mp

iv=mp.iv
iv.dps=80
EPS=Q(1,10_000_000_000); SH=20*EPS
MU=Q(25,128); SLO=Q(1,9)
A=Q(350207,200000)  # 1.751035 exactly
NS,NR,NT=96,144,144

def theta(x:Q)->Q:
    return min((1+x)/2,(Q(32)-34*x)/39,Q(57,64)-Q(3,2)*x)

def qiv(x:Q|int):
    x=Q(x); return iv.mpf(x.numerator)/x.denominator

def hiv(x:Q):
    return iv.log(qiv(x-1))/qiv(x)

def main():
    U=1/A; ds=(MU-SLO)/NS; dr=Q(1,NR); dt=Q(1,NT)
    total=iv.mpf(0); cells=0
    min_old=None; min_gate=None; min_du=None; min_u0=None; max_u1=None
    for i in range(NS):
        sa=SLO+i*ds; sb=sa+ds
        T=min(U,(1+sa)/2-SH)
        if T<=Q(1,2): continue
        W=iv.log(qiv(T/(1-T)))
        for j in range(1,NR):
            ra=j*dr; rb=ra+dr
            good=True
            oldm=None
            for s in (sa,sb):
                for r in (ra,rb):
                    v=s*r; sv=s+v; T2=theta(sv)-SH
                    om=T2-s-3*v
                    oldm=om if oldm is None or om<oldm else oldm
                    if not (sv>MU and T2>theta(s) and T2>theta(v) and om>0): good=False
            if not good: continue
            for k in range(1,NT):
                ta=k*dt; tb=ta+dt
                good=True; gate=None; du=None
                for s in (sa,sb):
                    for r in (ra,rb):
                        v=s*r; T2=theta(s+v)-SH
                        for t in (ta,tb):
                            w=v*t; vw=v+w; T7=theta(vw)-SH
                            gm=T7-(2*s+v+w)
                            dm=T7-T2
                            gate=gm if gate is None or gm<gate else gate
                            du=dm if du is None or dm<du else du
                            # Explicit dominant source branch and exact u-window inequalities.
                            if not (vw<MU and gm>=0 and dm>0 and T2>s+v+3*w and T7<s+v+5*w):
                                good=False
                if not good: continue
                # On this branch and under old-cover T2>s+3v, u0 and u1 both
                # decrease in s,r,t. Hence exact whole-box extrema are opposite corners.
                def uv(s:Q,r:Q,t:Q):
                    v=s*r; w=v*t
                    T2=theta(s+v)-SH; T7=theta(v+w)-SH
                    return (T2-s-v-w)/w,(T7-s-v-w)/w
                u0max,_=uv(sa,ra,ta); _,u1min=uv(sb,rb,tb)
                if not (Q(2)<u0max<u1min<Q(4)): continue
                dh=hiv(u1min)-hiv(u0max)
                if not float(dh.a)>0: continue
                contrib=(4*W*dh/qiv(sb**2*rb**2*tb**2))*qiv(ds*dr*dt)
                total += contrib; cells+=1
                min_old=oldm if min_old is None or oldm<min_old else min_old
                min_gate=gate if min_gate is None or gate<min_gate else min_gate
                min_du=du if min_du is None or du<min_du else min_du
                min_u0=u0max if min_u0 is None or u0max<min_u0 else min_u0
                max_u1=u1min if max_u1 is None or u1min>max_u1 else max_u1
    print('G1026 E3 explicit-u<=4 outward box certificate')
    print('a=',A,float(A),'grid=',NS,NR,NT,'accepted_cells=',cells)
    print('E3 interval=',total)
    print('E3 lower=',mp.nstr(total.a,60))
    print('min old all-w cover margin=',min_old,float(min_old))
    print('min source gate margin=',min_gate,float(min_gate))
    print('min T7-T2=',min_du,float(min_du))
    print('min accepted u0max=',min_u0,float(min_u0),'max accepted u1min=',max_u1,float(max_u1))
    SAFE=Q(180,1_000_000) # 1.80e-4
    assert float(total.a)>float(SAFE)
    print('SAFE_E3=',SAFE,float(SAFE))
    print('G1026_E3_CERT=PASS')
if __name__=='__main__': main()
