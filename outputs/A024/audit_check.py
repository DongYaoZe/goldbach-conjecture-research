from fractions import Fraction as Q
from bisect import bisect_right

EPS=Q(1,10**10); LAM=20*EPS; DELTA=Q(1,10**6)
S0=Q(11251,100000); SX=Q(147,1280)+LAM/5; S1=Q(7,50); PEAK=Q(25,128)

def lower1(s): return PEAK-s+DELTA
def lower2(s): return Q(19,160)-s/3-2*LAM/15+DELTA
def upper(s): return Q(25,96)-Q(4,3)*s-DELTA
def th0(s): return (1+s)/2
def th1(t): return Q(57,64)-Q(3,2)*t
def u0(s,v): return (th0(s)-LAM-s-v)/v
def u1(s,v): return (th1(s+v)-LAM-s-v)/v

def log_bounds_pos(x,m=64):
    # x>=1.  z=(x-1)/(x+1) in [0,1); positive atanh series.
    z=(x-1)/(x+1)
    assert 0 <= z < 1
    p=z
    s=Q(0)
    z2=z*z
    for k in range(m):
        s += p/Q(2*k+1)
        p *= z2
    lo=2*s
    rem=2*z**(2*m+1)/(Q(2*m+1)*(1-z*z))
    return lo,lo+rem

def sieve_I_bounds(u,M=64):
    w=(u-3)/(u-1)
    assert 0 <= w <= Q(1,2)
    harmonic=Q(0); val=Q(0)
    # direct sum avoids depending on parent Horner implementation
    for j in range(2,M+1):
        if (j-1)%2==1:
            harmonic += Q(1,j-1)
        cj=2*harmonic/j
        assert 0 < cj <= 1
        val += cj*w**j
    tail=w**(M+1)/(1-w)
    return val,val+tail

def D_lower(u,M=64,m=64):
    Ilo,_=sieve_I_bounds(u,M)
    _,Lup=log_bounds_pos(u-2,m)
    return (1+Ilo-u*Lup/(u-1))/(u*u)

def H5_exact_check():
    Ilo,_=sieve_I_bounds(Q(5),16)
    _,Lup=log_bounds_pos(Q(3),16)
    Hlo=1+Ilo-Q(5,4)*Lup
    claimed=Q(742180838533222020893,22611769581924620697600)
    return Hlo,claimed,Hlo>=claimed,claimed>Q(1,32)

def derivative_table(n=256,scale=10**24):
    edge=[Q(3)+Q(2*j,n) for j in range(n+1)]
    vals=[]
    raw=[]
    for j in range(n):
        d=D_lower(edge[j+1])
        raw.append(d)
        vals.append(Q((d.numerator*scale)//d.denominator,scale))
    pref=[Q(0)]
    for v in vals:
        pref.append(pref[-1]+v*Q(2,n))
    def cumulative(x):
        k=min(n-1,bisect_right(edge,x)-1)
        return pref[k]+vals[k]*(x-edge[k])
    return edge,vals,raw,cumulative

def W_lower(s,m=48):
    x=(1+s-2*LAM)/(1-s+2*LAM)
    lo,_=log_bounds_pos(x,m)
    return lo

def gain_exact_quantized(ns=128,nv=128,term_scale=10**30,derivative_scale=10**24):
    edge,vals,raw,primitive=derivative_table(scale=derivative_scale)
    used=dropped=0; area=Q(0); isum=0
    min_common=None; max_common=None
    for sa,sb,lofun in [(S0,SX,lower1),(SX,S1,lower2)]:
        ds=(sb-sa)/ns
        for i in range(ns):
            sl=sa+i*ds; sh=sl+ds
            vl=lofun(sl); vh=upper(sh)
            if vl>=vh: continue
            dv=(vh-vl)/nv
            wlo=W_lower(sl)
            for j in range(nv):
                va=vl+j*dv; vb=va+dv
                # These are exact corner extrema because u0,u1 decrease in both variables.
                left=u0(sl,va); right=u1(sh,vb)
                if left>=right:
                    dropped+=1; continue
                assert Q(3)<u0(sh,vb) and u1(sl,va)<Q(5)
                diff=primitive(right)-primitive(left)
                assert diff>0
                term=4*wlo*diff*ds*dv/(sh*vb*vb)
                # Floor each positive exact term onto a common decimal grid.
                isum += (term.numerator*term_scale)//term.denominator
                area += ds*dv; used+=1
                width=right-left
                min_common=width if min_common is None else min(min_common,width)
                max_common=width if max_common is None else max(max_common,width)
    total=Q(isum,term_scale)
    return total,used,dropped,area,min(vals),min_common,max_common

if __name__=='__main__':
    Hlo,claimed,a,b=H5_exact_check()
    print('H5_LOWER_EXACT',Hlo)
    print('H5_GE_CLAIMED',a,'CLAIMED_GT_1_32',b)
    for u in [Q(3),Q(7,2),Q(4),Q(9,2),Q(5)]:
        print('DLOW',u,float(D_lower(u)),D_lower(u))
    target=Q(660795521136,10**15)  # 0.000660795521136
    for dscale in (10**24,10**18):
        total,used,dropped,area,mind,minw,maxw=gain_exact_quantized(derivative_scale=dscale)
        print('DERIVATIVE_SCALE',dscale)
        print('USED',used,'DROPPED',dropped)
        print('AREA',area)
        print('MIN_D_ENVELOPE',mind,float(mind))
        print('COMMON_WIDTH_RANGE',minw,maxw)
        print('INDEPENDENT_RATIONAL_LOWER',total)
        print('INDEPENDENT_RATIONAL_LOWER_DEC',float(total))
        print('TARGET',float(target))
        print('EXCESS_EXACT',total-target)
        print('PASS_GT_TARGET',total>target)
