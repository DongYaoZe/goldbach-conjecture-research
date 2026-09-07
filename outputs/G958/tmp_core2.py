from fractions import Fraction
import contextlib,io,importlib.util

def load(path,name):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s)
 with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
 return m
new=load(r'.\outputs\G901\cert_u5_rect.py','new'); old=load(r'.\outputs\G856\verify_full.py','old')
PEAK=Fraction(25,128); S0=Fraction(1,9); SSTAR=Fraction(147,1280); a=Fraction(4377637,2500000)
oldex=old.full_eval(a,panels=128)[-1]

def cert(delta,smult=3,lev=Fraction(1,10**8),ns=8,nv=8):
 sA=S0+delta;sB=SSTAR-smult*delta;ds=(sB-sA)/ns;tot=new.iv.mpf(0); used=Fraction(0); boxes=0
 for i in range(ns):
  slo=sA+i*ds;shi=slo+ds; vlo=(1-slo)/11+delta;vhi=PEAK-shi-delta
  if vlo>=vhi: continue
  dv=(vhi-vlo)/nv
  for j in range(nv):
   va=vlo+j*dv;vb=va+dv
   umax=(1-slo-2*va)/(2*va)-lev/va
   u1min=(1-shi-vb)/(2*vb)-lev/vb
   diff=new.Phi(umax)-new.Phi(u1min)
   if float(diff.a)<=0: continue
   fac=4*new.Wlo(slo)*(1/new.qiv(shi))*(1/(new.qiv(vb)**2))*diff
   tot += fac*new.qiv(ds*dv); used += ds*dv; boxes+=1
 return tot,used,boxes
z,ar,bx=cert(Fraction(1,10**7))
print('lower',z.a,'net', (z-oldex).a,'area',float(ar),'boxes',bx)
