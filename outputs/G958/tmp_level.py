from fractions import Fraction
import contextlib,io,importlib.util

def load(path,name):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s)
 with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
 return m
new=load(r'.\outputs\G901\cert_u5_rect.py','new'); old=load(r'.\outputs\G856\verify_full.py','old')
PEAK=Fraction(25,128); S0=Fraction(1,9); SSTAR=Fraction(147,1280); a=Fraction(4377637,2500000)
oldex=old.full_eval(a,panels=128)[-1]

def cert(delta,lev,ns=8,nv=8):
 sA=S0+delta;sB=SSTAR-delta;ds=(sB-sA)/ns;tot=new.iv.mpf(0); used=Fraction(0)
 for i in range(ns):
  slo=sA+i*ds;shi=slo+ds; vlo=(1-slo)/11+delta;vhi=PEAK-shi-delta
  if vlo>=vhi: continue
  dv=(vhi-vlo)/nv
  for j in range(nv):
   va=vlo+j*dv;vb=va+dv
   # u decreases in s,v; subtract a common source-level shrink lev/v conservatively.
   # For the first Phi (u0), the smallest subtraction is lev/va, so upper argument for decreasing Phi is umax-lev/vb? 
   # We need a lower bound Phi(u0')-Phi(u1'). Since Phi decreasing:
   # lower Phi(u0') >= Phi(max u0'), and upper Phi(u1') <= Phi(min u1').
   # max u0' occurs near slo,va with subtraction lev/va.
   umax=(1-slo-2*va)/(2*va)-lev/va
   # min u1' occurs near shi,vb with subtraction lev/vb.
   u1min=(1-shi-vb)/(2*vb)-lev/vb
   p1=new.Phi(umax); p2=new.Phi(u1min); diff=p1-p2
   if float(diff.a)<=0: continue
   fac=4*new.Wlo(slo)*(1/new.qiv(shi))*(1/(new.qiv(vb)**2))*diff
   tot += fac*new.qiv(ds*dv); used += ds*dv
 return tot,used
for lev in [Fraction(1,10**9),Fraction(1,10**8),Fraction(1,10**7),Fraction(1,10**6)]:
 z,ar=cert(Fraction(1,10**7),lev)
 print('level_shrink',float(lev),'saving_lower',z.a,'net_lower',(z-oldex).a)
