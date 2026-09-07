from __future__ import annotations

"""G1025 finite coefficient certificate at a=1.750941.

Load-bearing lower gain:
  * full source-legal product branch, restricted only to old sieve argument 3<=u0<=6;
  * full switched branch, with a fixed 16 eps diagonal/gain inset.
All omitted cells are nonnegative.  The full high-accuracy optimum is computed
separately in full_diag.py; this file only proves a nearby rational point.

The linear-sieve derivative lower envelope is rigorous:
  - on [3,5], Phi(u)=(1+int_2^{u-1} log(t-1)/t dt)/u and a one-panel
    Simpson enclosure is accumulated on an exact rational mesh;
  - on [5,6], the delay system is enclosed through cumulative monotone
    Riemann bounds for H(x)=x phi(x), then G(x)=x Phi(x).
The resulting piecewise-constant lower bounds for -Phi' are converted downward
into exact binary rationals.  Prefix integrals are then quantized inward to
integers, so the large product rectangle sum is exact integer/rational
arithmetic after the interval setup.
"""

from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import math
import numpy as np
import mpmath as mp
import sympy as sp

iv=mp.iv
iv.dps=70

A=Q(1750941,1_000_000)
TARGET=Q(1233,625)
K=Q(7,32)
EPS=Q(1,10_000_000_000)
SHRINK=20*EPS
INSET=16*EPS
PEAK=Q(25,128)
S0=Q(1,9)
SX=Q(9,80)
S1=Q(19,96)
HGRID=4096                 # derivative/u grid per unit
NS=3600                    # s rectangles on each of [S0,SX],[SX,PEAK]
NSW=160                    # switched s rectangles
NVW=160                    # switched v rectangles per s rectangle
FSCALE=1<<60
DSCALE=1<<70
SW_SCALE=1<<60

x=sp.symbols('x', positive=True)
gexpr=sp.log(x-1)/x
d4expr=sp.diff(gexpr,x,4)
huexpr=x*sp.log(x-2)/(x-1)
g_iv=sp.lambdify(x,gexpr,modules=[{'log':iv.log}])
d4_iv=sp.lambdify(x,d4expr,modules=[{'log':iv.log}])
hu_iv=sp.lambdify(x,huexpr,modules=[{'log':iv.log}])


def qiv(q:Q):
    q=Q(q);return iv.mpf(q.numerator)/q.denominator

def lo_float(z): return float(z.a)
def hi_float(z): return float(z.b)
def safe_lo_frac(z):
    return Q.from_float(math.nextafter(lo_float(z),-math.inf))

def floor_frac(q:Q)->int: return q.numerator//q.denominator
def ceil_frac(q:Q)->int: return -((-q.numerator)//q.denominator)

def floor_scaled(q:Q,scale:int)->int: return (q.numerator*scale)//q.denominator
def ceil_scaled(q:Q,scale:int)->int: return -((-q.numerator*scale)//q.denominator)


def simpson_segment(a:Q,b:Q):
    """Outward one-panel Simpson enclosure of integral g on tiny rational segment."""
    m=(a+b)/2; Aiv=qiv(a);Biv=qiv(b);Miv=qiv(m);W=Biv-Aiv
    S=W*(g_iv(Aiv)+4*g_iv(Miv)+g_iv(Biv))/6
    flo=math.nextafter(float(a),-math.inf); fhi=math.nextafter(float(b),math.inf)
    D4=d4_iv(iv.mpf([flo,fhi])); err=abs(D4)*(W**5)/2880
    return S+iv.mpf([-1,1])*err


def derivative_prefix():
    """Return inward integer prefix bounds for integral of certified -Phi' on [3,6]."""
    H=HGRID; h=Q(1,H)
    # I_j encloses int_2^(2+j/H) g, j=0..2H.
    Ic=[iv.mpf(0)]
    cur=iv.mpf(0)
    for j in range(2*H):
        a=Q(2)+j*h; b=a+h
        cur=cur+simpson_segment(a,b)
        Ic.append(cur)

    coeff=[]
    # [3,5].  On bin [a,b], I(u)>=I(a), while h(u)=u log(u-2)/(u-1)
    # is interval-enclosed on the whole bin.
    for j in range(2*H):
        a=Q(3)+j*h; b=a+h
        Ia=Ic[j]
        flo=math.nextafter(float(a),-math.inf);fhi=math.nextafter(float(b),math.inf)
        HU=hu_iv(iv.mpf([flo,fhi]))
        lb=(1+Ia-HU)/qiv(b*b)
        c=safe_lo_frac(lb)
        assert c>0,(j,a,b,lb)
        coeff.append(c)

    # Build H(z), z=4+j/H, from H(4)=log 3 and integral_3^(z-1) Phi(y)dy.
    Hvals=[iv.log(qiv(Q(3)))]
    cur=Hvals[0]
    for j in range(H):
        yl=Q(3)+j*h; yr=yl+h
        Gl=1+Ic[j]; Gr=1+Ic[j+1]
        Phil=Gl/qiv(yl); Phir=Gr/qiv(yr)
        # Phi decreases on [3,4] by the positive derivative bins above.
        inc=iv.mpf([lo_float(Phir)*float(h), hi_float(Phil)*float(h)])
        cur=cur+inc; Hvals.append(cur)

    # G(5)=1+int_2^4 g.  Then G(5+j/H)=G(5)+int_4^(4+j/H) H(y)/y dy.
    Gvals=[1+Ic[2*H]]
    cur=Gvals[0]
    for j in range(H):
        yl=Q(4)+j*h; yr=yl+h
        Hl=Hvals[j]; Hr=Hvals[j+1]
        # H is increasing.  Hence H/y >= H(left)/right and <= H(right)/left.
        inc_lo=lo_float(Hl)/float(yr)*float(h)
        inc_hi=hi_float(Hr)/float(yl)*float(h)
        cur=cur+iv.mpf([inc_lo,inc_hi]); Gvals.append(cur)

    # [5,6] derivative bins: -Phi'=[G(u)-u H(u-1)/(u-1)]/u^2.
    for j in range(H):
        a=Q(5)+j*h; b=a+h
        ratio=qiv(a/(a-1)) # maximum u/(u-1) on [a,b]
        num=Gvals[j]-ratio*Hvals[j+1]
        lb=num/qiv(b*b)
        c=safe_lo_frac(lb)
        assert c>0,(j,a,b,lb)
        coeff.append(c)

    assert len(coeff)==3*H
    # Exact rational prefix of the lower envelope.
    pref=[Q(0)]; p=Q(0)
    for c in coeff:
        p += h*c; pref.append(p)
    plo=np.array([floor_scaled(z,DSCALE) for z in pref],dtype=np.int64)
    phi=np.array([ceil_scaled(z,DSCALE) for z in pref],dtype=np.int64)
    # int64 safe: total derivative integral < 1 and DSCALE=2^70 exceeds int64!
    # Re-store in object arrays if needed.
    if np.any(plo<0): raise AssertionError('unexpected negative prefix')
    return pref, coeff


def prefix_scaled(pref):
    # Python ints: DSCALE=2^70 intentionally exceeds int64.
    lo=[floor_scaled(z,DSCALE) for z in pref]
    hi=[ceil_scaled(z,DSCALE) for z in pref]
    return lo,hi


def theta_old(s:Q): return (1+s)/2

def Dold(s:Q): return theta_old(s)-SHRINK-s

def gainwall(s:Q): return (Q(25,32)-4*s)/3

def W_lower(s:Q):
    U=min(Q(1,1)/A,theta_old(s)-SHRINK)
    return iv.log(qiv(U/(1-U)))


def product_lower(pref):
    H=HGRID; h=Q(1,H); plo,phi=prefix_scaled(pref)
    total=Q(0); used=0; dropped_cross=0
    for aa,bb in [(S0,SX),(SX,PEAK)]:
        ds=(bb-aa)/NS
        piece_num=0
        for i in range(NS):
            sa=aa+i*ds; sb=sa+ds
            Da=Dold(sa); Db=Dold(sb)
            # all-cell physical/gain lower u wall, exact.
            lim=min(sa,gainwall(sb))
            if lim<=0: continue
            ugain=Da/lim-1
            kg=max(0,floor_frac(H*(ugain-3))+1)
            if kg>=3*H: continue

            # Whole-postpeak cells: t_min=sa+Da/(ub+1)>PEAK.
            upost=Da/(PEAK-sa)-1
            kpost=min(3*H-1,ceil_frac(H*(upost-3))-2)
            # Whole-prepeak cells: t_max=sb+Db/(ua+1)<PEAK.
            upre=Db/(PEAK-sb)-1
            kpre=max(0,floor_frac(H*(upre-3))+1)

            diff_sum=0
            # Postpeak range.  End index is floored one extra grid bin inward
            # after float evaluation; the one-bin loss dwarfs binary rounding.
            lo=kg; hi=min(kpost,3*H-1)
            if lo<=hi:
                ks=np.arange(lo,hi+1,dtype=np.float64)
                R=float((Q(57,64)-Q(5,2)*sb-SHRINK)/Db)
                xidx=H*(R*(4.0+ks/H)-5.5) # H*(u1-3)
                mend=np.floor(xidx-1e-8).astype(np.int64)
                mend=np.minimum(mend,3*H)
                start=np.arange(lo+1,hi+2,dtype=np.int64)
                good=mend>start
                if np.any(good):
                    # Python-int prefix via list comprehension, still only O(number of cells).
                    ss=start[good].tolist(); ee=mend[good].tolist()
                    diff_sum += sum(max(0,plo[e]-phi[s]) for s,e in zip(ss,ee))
                    used += len(ss)
            # Prepeak range: u1=u+1/2 exactly.
            lo=max(kg,kpre); hi=3*H-1
            if lo<=hi:
                endshift=H//2
                for k in range(lo,hi+1):
                    st=k+1; en=min(3*H,k+endshift)
                    if en>st:
                        d=plo[en]-phi[st]
                        if d>0: diff_sum+=d; used+=1
            # cells between post/pre exact thresholds are deliberately dropped.
            dropped_cross += max(0,kpre-kpost-1)
            if diff_sum<=0: continue

            # Lower outer factor 4W/(sD): W>=W(sa), 1/s>=1/sb, 1/D>=1/D(sa).
            fac_iv=4*W_lower(sa)/(qiv(sb)*qiv(Da))
            fac= safe_lo_frac(fac_iv)
            fint=floor_scaled(fac,FSCALE)
            if fint<=0: continue
            # Exact contribution: fac_int/FSCALE * diff_sum/DSCALE * ds * h.
            piece_num += fint*diff_sum
        total += Q(piece_num,FSCALE*DSCALE)*ds*h
    return total,used,dropped_cross


def switched_lower():
    W=iv.log(qiv(Q(1)/(A-1)))
    ds=(S1-PEAK)/NSW
    total=Q(0);used=0;cross=0
    for i in range(NSW):
        sa=PEAK+i*ds; sb=sa+ds
        vlo=Q(25,32)-3*sa+INSET
        vhi=sa-INSET
        if vlo>=vhi: continue
        dv=(vhi-vlo)/NVW
        subtotal=0
        for j in range(NVW):
            va=vlo+j*dv; vb=va+dv
            if va<PEAK<vb:
                cross+=1; continue
            S=iv.mpf([float(sa),float(sb)])
            V=iv.mpf([float(va),float(vb)])
            D0=qiv(Q(57,64)-SHRINK)-Q(5,2)*S-V
            if vb<=PEAK:
                D1=(1-2*S-V)/2-qiv(SHRINK)
            else:
                D1=qiv(Q(57,64)-SHRINK)-S-Q(5,2)*V
            # On the retained strip 0<u0<u1<3, hence Phi=1/u exactly.
            term=4*W/S*(1/(V*D0)-1/(V*D1))
            lo=math.nextafter(lo_float(term),-math.inf)
            if lo<=0: continue
            qlo=Q.from_float(lo)
            fint=floor_scaled(qlo,SW_SCALE)
            if fint>0: subtotal+=fint;used+=1
        total += Q(subtotal,SW_SCALE)*ds*dv
    return total,used,cross


def baseline():
    p=Path(__file__).resolve().parents[1]/'G896'/'interval_taylor_certificate.py'
    spec=importlib.util.spec_from_file_location('g896_frozen',str(p))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod.evaluate(A,96)


def main():
    # Build derivative envelope without the accidental int64 conversion in derivative_prefix.
    H=HGRID; h=Q(1,H)
    # inline reconstruction, same as derivative_prefix but returning exact pref only
    Ic=[iv.mpf(0)];cur=iv.mpf(0)
    for j in range(2*H):
        a=Q(2)+j*h;cur=cur+simpson_segment(a,a+h);Ic.append(cur)
    coeff=[]
    for j in range(2*H):
        a=Q(3)+j*h;b=a+h
        HU=hu_iv(iv.mpf([math.nextafter(float(a),-math.inf),math.nextafter(float(b),math.inf)]))
        c=safe_lo_frac((1+Ic[j]-HU)/qiv(b*b));assert c>0;coeff.append(c)
    Hvals=[iv.log(qiv(Q(3)))];cur=Hvals[0]
    for j in range(H):
        yl=Q(3)+j*h;yr=yl+h;Phil=(1+Ic[j])/qiv(yl);Phir=(1+Ic[j+1])/qiv(yr)
        cur=cur+iv.mpf([lo_float(Phir)*float(h),hi_float(Phil)*float(h)]);Hvals.append(cur)
    Gvals=[1+Ic[2*H]];cur=Gvals[0]
    for j in range(H):
        yl=Q(4)+j*h;yr=yl+h
        cur=cur+iv.mpf([lo_float(Hvals[j])/float(yr)*float(h),hi_float(Hvals[j+1])/float(yl)*float(h)]);Gvals.append(cur)
    for j in range(H):
        a=Q(5)+j*h;b=a+h
        c=safe_lo_frac((Gvals[j]-qiv(a/(a-1))*Hvals[j+1])/qiv(b*b));assert c>0,(j,c);coeff.append(c)
    pref=[Q(0)];p=Q(0)
    for c in coeff:p+=h*c;pref.append(p)
    print('derivative_bins',len(coeff),'min_5_6',float(min(coeff[2*H:])))

    prod=product_lower(pref);print('product_lower',prod[0],float(prod[0]),'cells',prod[1],'cross_dropped',prod[2])
    sw=switched_lower();print('switched_lower',sw[0],float(sw[0]),'cells',sw[1],'cross',sw[2])
    gain=prod[0]+sw[0]
    print('gain_lower',gain,float(gain))
    base=baseline();old=base['diff'];print('old_excess',old)
    margin=iv.mpf(gain.numerator)/gain.denominator-old
    print('margin',margin)
    assert margin.a>0,(gain,old,margin)
    print('CERTIFIED_A=',A,float(A))
    print('G1025_CERTIFICATE=PASS')

if __name__=='__main__': main()
