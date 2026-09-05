"""Explicit shrink-paid repair of the old Route434 coefficient point.
Uses the prior parent's independently implemented baseline and positive-series
sieve-function bounds. No frozen child checker is executed or imported.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json

here=Path(__file__).resolve().parent
path=here.parent/"PARENT_2026-09-05_POSTPEAK"/"independent_certificate.py"
spec=importlib.util.spec_from_file_location("parent442",path)
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
I,iv=c.I,c.iv
delta=Q(1,10**6)
slo=Q(1,9)+delta
shi=Q(147,1280)-3*delta
peak=Q(25,128)
lam=Q(1,500000000)
a=Q(175105467531,10**11)
ns=nv=128

def low(s):return (1-s)/11+delta
def high(s):return peak-s-delta
def u0(s,v):return (1-s)/(2*v)-1-lam/v
def u1(s,v):return u0(s,v)+Q(1,2)

assert Q(1,9)<slo<shi<Q(147,1280)
assert low(shi)<high(shi)
assert 1/a>(1+shi)/2-lam
assert Q(29,50)>1/a
assert (1-shi)/2-lam>Q(1,3)
assert (1+shi)/2-lam-3*shi>0

primitive,worst=c.derivative_table()
total=I(0)
used=0
area=Q(0)
ds=(shi-slo)/ns
for i in range(ns):
    sl=slo+i*ds
    sh=sl+ds
    vl=low(sl)
    vh=high(sh)
    if vl>=vh:continue
    dv=(vh-vl)/nv
    weight=c.ilog(I((1+sl-2*lam)/(1-sl+2*lam)))
    for j in range(nv):
        va=vl+j*dv
        vb=va+dv
        assert 3<u0(sh,vb)<u1(sl,va)<5
        left=u0(sl,va)
        right=u1(sh,vb)
        if left>=right:continue
        dl=primitive(right)-primitive(left)
        total+=4*weight*I(dl*ds*dv/(sh*vb*vb))
        used+=1
        area+=ds*dv

excess=c.baseline(a)
loss=lam*(1/slo**2-1/shi**2)
margin=total-excess-I(loss)
out={"a":str(a),"fixed_lambda":str(lam),"s0":str(slo),"s1":str(shi),
     "inset":str(delta),"used_rectangles":used,"area":str(area),
     "rising_gain_lower_sum":c.bound_text(total),
     "baseline_excess":c.bound_text(excess),
     "baseline_shrink_loss_upper":str(loss),
     "repaired_margin":c.bound_text(margin),
     "simple_gain_lower":str(c.lower_grid(total,12)),
     "simple_margin_lower":str(c.lower_grid(margin,12)),
     "scope":"real-coefficient repair only; analytic inputs separately recorded in SOURCE_TRANSFER.md"}
assert margin.a>0
(here/"rising_repair.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print("RISING_GAIN",total)
print("OLD_POINT_EXCESS",excess)
print("EXPLICIT_SHRINK_LOSS",loss)
print("REPAIRED_MARGIN",margin)
print("RISING_SHRINK_REPAIR_PASS")
