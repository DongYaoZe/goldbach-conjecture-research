from fractions import Fraction
import contextlib, io, importlib.util

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
    return m
new=load(r'.\outputs\G901\cert_u5_rect.py','new')
old=load(r'.\outputs\G856\verify_full.py','old')
PEAK=Fraction(25,128); S0=Fraction(1,9); SSTAR=Fraction(147,1280)
a=Fraction(4377637,2500000)
old_excess=old.full_eval(a,panels=128)[-1]
print('old excess',old_excess)

def qiv(q): return new.qiv(q)

def Wlo(s): return new.Wlo(s)

def certify(delta,ns=8,nv=8):
    sA=S0+delta; sB=SSTAR-delta
    ds=(sB-sA)/ns; total=new.iv.mpf(0); used=Fraction(0)
    for i in range(ns):
        slo=sA+i*ds; shi=slo+ds
        vlo=(1-slo)/11+delta
        vhi=PEAK-shi-delta
        if vlo>=vhi: continue
        dv=(vhi-vlo)/nv
        for j in range(nv):
            va=vlo+j*dv; vb=va+dv
            umax=(1-slo-2*va)/(2*va)
            umin=(1-shi-2*vb)/(2*vb)
            p1=new.Phi(umax); p2=new.Phi(umin+Fraction(1,2)); diff=p1-p2
            if float(diff.a)<=0: continue
            factor=4*Wlo(slo)*(1/qiv(shi))*(1/(qiv(vb)**2))*diff
            total += factor*qiv(ds*dv); used += ds*dv
    return total,used
for d in [Fraction(1,10**7),Fraction(1,2*10**7),Fraction(1,10**8),Fraction(1,10**9)]:
    z,area=certify(d)
    print('delta',float(d),'lower',z.a,'margin lower', (z-old_excess).a,'area',float(area))
