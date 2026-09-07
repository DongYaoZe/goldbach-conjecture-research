import sys,os,math
sys.path.insert(0,os.path.dirname(__file__))
import numpy as np
import full_diag as F
A=1.75094; GM=1e-9

def umin(s):
    vm=F.product_vmax(s)
    return (F.ths(s)-s-vm)/vm if vm>0 else 1e99

def prod(ns=1200,du=0.0005):
    ug=np.arange(3.0,6.0+du/2,du)
    ph=np.array([F.Phi(float(x)) for x in ug])
    breaks=[F.S0+GM,107/960,9/80,F.PEAK-GM]
    tot=0.0; used=0; cross=0
    for aa,bb in zip(breaks,breaks[1:]):
        ds=(bb-aa)/ns
        for i in range(ns):
            sa=aa+i*ds; sb=sa+ds
            ul=max(3.0,umin(sa),umin(sb))+GM
            j0=max(0,int(math.ceil((ul-3)/du)))
            if j0>=len(ug)-1:continue
            ua=ug[j0:-1]; ub=ug[j0+1:]
            # coefficient lower
            Dsb=F.ths(sb)-sb
            coef=4*F.W(A,sa)/(sb*Dsb)
            # corner ranges vectorized. D decreases with s.
            Dsa=F.ths(sa)-sa
            # v = D/(u+1): vmax at sa,ua ; vmin at sb,ub
            vmax=Dsa/(ua+1); vmin=Dsb/(ub+1)
            # t=s+v; conservative interval using all corner monotonic combos
            t1=sa+Dsa/(ua+1); t2=sa+Dsa/(ub+1); t3=sb+Dsb/(ua+1); t4=sb+Dsb/(ub+1)
            tmin=np.minimum.reduce([t1,t2,t3,t4]); tmax=np.maximum.reduce([t1,t2,t3,t4])
            below=tmax<=F.PEAK; above=tmin>=F.PEAK; ok=below|above
            rmin=np.where(below,(1-tmax)/2-F.LAM,57/64-2.5*tmax-F.LAM)
            u1min=rmin/vmax
            # right upper via exact monotone Phi at floor grid (probe)
            c=np.minimum(u1min,6.0)
            idx=np.floor((c-3)/du).astype(int)
            idx=np.clip(idx,0,len(ph)-1)
            right=ph[idx]
            left=ph[j0+1:]
            diff=left-right
            good=ok&(diff>0)
            tot += coef*ds*du*float(diff[good].sum())
            used += int(good.sum()); cross += int((~ok).sum())
    return tot,used,cross

def sw(ns=5000,nv=300):
    a=F.PEAK+GM;b=F.S1-GM;ds=(b-a)/ns;tot=0.0
    for i in range(ns):
        sa=a+i*ds;sb=sa+ds
        vlo=max(F.switched_vmin(sa),F.switched_vmin(sb))+GM; vhi=min(sa,sb)-GM
        if vlo>=vhi:continue
        dv=(vhi-vlo)/nv
        va=vlo+(np.arange(nv))*dv;vb=va+dv
        # conservative interval via all corners, exact Phi=1/u (all u<3)
        vals=[]
        for s in (sa,sb):
            for v in (va,vb):
                u0=(F.ths(s)-s-v)/v;u1=(F.ths(v)-s-v)/v
                vals.append((1/u0-1/u1)/(v*v))
        m=np.minimum.reduce(vals)
        wf=4*F.W(A,sa)/sb
        tot += wf*ds*dv*float(np.maximum(m,0).sum())
    return tot
if __name__=='__main__':
 for ns,du in [(300,.002),(600,.001),(1200,.0005)]:print('prod',ns,du,prod(ns,du))
 print('sw',sw(1500,200));print('need',F.oldK(A)-1.9728)
