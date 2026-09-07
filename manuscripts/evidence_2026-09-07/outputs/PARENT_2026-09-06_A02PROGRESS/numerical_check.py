"""Parent certificate. Engines copied with attribution from A041 and A024.
No child output is overwritten. Baseline and rising checks run as separate modes.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from pathlib import Path
import json,sys,time
HERE=Path(__file__).resolve().parent
def dec(q):
    with localcontext() as c:
        c.prec=45
        return str(Decimal(q.numerator)/Decimal(q.denominator))
def small(q,digits=24,up=False):
    scale=10**digits
    n=-((-q.numerator*scale)//q.denominator) if up else (q.numerator*scale)//q.denominator
    return F(n,scale)
def save(name,data):
    (HERE/name).write_text(json.dumps(data,indent=2),encoding='utf-8')
    print(json.dumps(data,ensure_ascii=True),flush=True)
t0=time.monotonic()
mode=sys.argv[1]
if mode=='rising':
    import gain_engine as e
    lo=F(1,9)+e.DELTA; hi=F(147,1280)-3*e.DELTA
    low=lambda s:(1-s)/11+e.DELTA
    high=lambda s:e.PEAK-s-e.DELTA
    u0=lambda s,v:(1-s)/(2*v)-1-e.LAM/v
    u1=lambda s,v:u0(s,v)+F(1,2)
    Hlo,Hclaimed,ok1,ok2=e.H5_exact_check()
    assert ok1 and ok2
    _,vals,_,primitive=e.derivative_table()
    ns=nv=128; ds=(hi-lo)/ns; scale=10**30
    total_int=0; used=0; dropped=0
    for i in range(ns):
        sl=lo+i*ds; sh=sl+ds
        vl=low(sl); vh=high(sh)
        if vl>=vh: continue
        dv=(vh-vl)/nv; w=e.W_lower(sl)
        for j in range(nv):
            va=vl+j*dv; vb=va+dv
            assert 3<u0(sh,vb)<u1(sl,va)<5
            left=u0(sl,va); right=u1(sh,vb)
            if left>=right: dropped+=1; continue
            diff=primitive(right)-primitive(left)
            assert diff>0
            z=4*w*diff*ds*dv/(sh*vb*vb)
            total_int+=(z.numerator*scale)//z.denominator
            used+=1
    total=F(total_int,scale)
    old=F(11927107,10**12)
    assert total>old
    save('rising_exact.json',{'kind':'exact rational lower sum','lower':str(total),
        'decimal':dec(total),'old_imported_lower':str(old),'strictly_exceeds_old':True,
        'used':used,'dropped':dropped,'min_derivative_lower':str(min(vals)),
        'H5_gt_one_over_32':True,'seconds':time.monotonic()-t0})
elif mode=='baseline':
    import baseline_engine as e
    a=F(sys.argv[2]); cap=1/a; b=2*cap-1; d=2-a; peak=F(25,128)
    assert F(1,9)<b<peak and F(2,9)<d<F(1,3)
    c=-e.ilog(a-1)
    ranges=[(F(1,9),b,e.IV(0)),(b,peak,c),(peak,F(19,96),c),
            (F(1,5),F(2,9),e.IV(0)),(F(2,9),d,e.IV(0)),(d,F(1,3),c+e.IV(d))]
    vals=[e.simpson(k,lo,hi,par) for k,(lo,hi,par) in enumerate(ranges)]
    plus=sum(vals[:3],e.IV(0)); minus=sum(vals[3:],e.IV(0))
    K=4*(e.IV(2-a)-e.ilog(a-1))-plus+minus
    rising_file=HERE/'rising_exact.json'
    rising=F(json.loads(rising_file.read_text())['lower']) if rising_file.exists() else F(11927107,10**12)
    post=F(330397760568319220442877401,500000000000000000000000000000)
    lam=F(1,500000000); s0=F(1,9)+F(1,10**6); s1=F(7,50)
    loss=lam*(1/s0**2-1/s1**2)
    assert 1/a>(1+s1)/2-lam
    margin=post+rising-(K.hi-F(1233,625))-loss
    out={'a':str(a),'a_decimal':dec(a),'baseline_lower':str(small(K.lo)),
         'baseline_upper':str(small(K.hi,up=True)),'baseline_width_upper':str(small(K.hi-K.lo,up=True)),
         'post_lower':str(post),'rising_lower':str(rising),'union_shrink_upper':str(loss),
         'margin_lower':str(small(margin)),'margin_decimal':dec(small(margin)),
         'positive':margin>0,'panels':e.PANELS,'log_terms':e.LOG_TERMS,
         'scope':'coefficient certificate; analytic transfer stated separately',
         'seconds':time.monotonic()-t0}
    save('baseline_'+str(a).replace('/','_')+'.json',out)
else:
    raise SystemExit('mode must be rising or baseline')
