import sys,os,math
sys.path.insert(0,os.path.dirname(__file__))
import full_diag as F
A=1.75094
GM=2e-8

def umin(s):
    vm=F.product_vmax(s)
    return (F.ths(s)-s-vm)/vm if vm>0 else 1e99

def W(s):return F.W(A,s)
def D(s):return F.ths(s)-s

def lower_product(ns=800,du=.002):
    # split exactly at source geometry breaks, stop once umin>6
    breaks=[F.S0+GM,107/960,9/80,F.PEAK-GM]
    total=0; cells=0;cross=0
    for aa,bb in zip(breaks,breaks[1:]):
        h=(bb-aa)/ns
        for i in range(ns):
            sa=aa+i*h; sb=sa+h
            ul=max(3.0,umin(sa),umin(sb))+GM
            if ul>=6: continue
            # align upward to du grid (absolute grid from 0)
            j0=math.ceil(ul/du)
            j1=math.floor((6-GM)/du)
            coef=4*W(sa)/(sb*D(sb)) # separate monotone lower
            for j in range(j0,j1):
                ua=j*du; ub=(j+1)*du
                # v,t ranges conservative from corners
                vals=[]
                for s in (sa,sb):
                    for u in (ua,ub):
                        v=D(s)/(u+1); t=s+v; vals.append((v,t))
                vs=[x[0] for x in vals];ts=[x[1] for x in vals]
                vmin,vmax=min(vs),max(vs);tmin,tmax=min(ts),max(ts)
                if tmin < F.PEAK < tmax:
                    cross+=1;continue
                if tmax<=F.PEAK:
                    rmax=(1-tmin)/2-F.LAM; rmin=(1-tmax)/2-F.LAM
                else:
                    rmax=57/64-2.5*tmin-F.LAM; rmin=57/64-2.5*tmax-F.LAM
                u1min=rmin/vmax
                # lower diff using exact Phi but quantized style
                right=F.Phi(u1min) if u1min<6 else F.Phi(6)
                diff=F.Phi(ub)-right
                if diff<=0:continue
                total+=coef*diff*h*du;cells+=1
    return total,cells,cross

def lower_switched(ns=2000,nv=200):
    a=F.PEAK+GM;b=F.S1-GM;ds=(b-a)/ns;tot=0;cells=0
    for i in range(ns):
        sa=a+i*ds;sb=sa+ds
        # inscribed v interval using lower boundary max and upper boundary min
        vlo=max(F.switched_vmin(sa),F.switched_vmin(sb))+GM
        vhi=min(sa,sb)-GM
        if vlo>=vhi:continue
        dv=(vhi-vlo)/nv
        # W lower and 1/s lower
        wf=4*W(sa)/sb
        for j in range(nv):
            va=vlo+j*dv;vb=va+dv
            # evaluate exact integrand at all corners and take min (probe; later interval)
            zz=[]
            for s in (sa,sb):
                for v in (va,vb):
                    u0=(F.ths(s)-s-v)/v;u1=(F.ths(v)-s-v)/v
                    zz.append((1/u0-1/u1)/(v*v))
            m=min(zz)
            if m>0:tot+=wf*m*ds*dv;cells+=1
    return tot,cells
if __name__=='__main__':
 for du in [.005,.002,.001]:
  print('prod',du,lower_product(400,du))
 print('sw',lower_switched(600,80))
 print('need old',F.oldK(A)-1.9728)
