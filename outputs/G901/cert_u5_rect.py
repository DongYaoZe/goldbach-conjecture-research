from fractions import Fraction
import math, functools
import sympy as sp
import mpmath as mp
iv=mp.iv; iv.dps=70
x=sp.symbols('x', positive=True)
g=sp.log(x-1)/x
d4=sp.diff(g,x,4)
g_iv=sp.lambdify(x,g,modules=[{'log':iv.log}])
d4_iv=sp.lambdify(x,d4,modules=[{'log':iv.log}])

def qiv(q):
    q=Fraction(q); return iv.mpf(q.numerator)/q.denominator

def simpson_integral(a,b,n=16):
    a,b=Fraction(a),Fraction(b)
    if a==b:return iv.mpf(0)
    h=(b-a)/n; total=iv.mpf(0)
    for i in range(n):
        qa=a+i*h; qb=qa+h; qm=(qa+qb)/2
        A,B,M=qiv(qa),qiv(qb),qiv(qm); W=B-A
        S=W/6*(g_iv(A)+4*g_iv(M)+g_iv(B))
        lo=math.nextafter(float(qa),-math.inf); hi=math.nextafter(float(qb),math.inf)
        D=d4_iv(iv.mpf([lo,hi])); err=abs(D)*W**5/2880
        total += S+iv.mpf([-1,1])*err
    return total

@functools.lru_cache(None)
def Phi(q):
    q=Fraction(q)
    assert Fraction(3)<=q<=Fraction(5)
    I=simpson_integral(Fraction(2),q-1,16)
    return (1+I)/qiv(q)

def lower_of(z): return mp.mpf(str(z.a)).a if hasattr(z,'a') else z

def lo_float(z): return float(z.a)
def hi_float(z): return float(z.b)

PEAK=Fraction(25,128); S0=Fraction(1,9); SSTAR=Fraction(147,1280)
A=Fraction(1751055,1000000) # 1.751055
U=1/qiv(A); b=2*U-1
assert float(b.a)>float(SSTAR)

def Wlo(s):
    S=qiv(s); z=iv.log((1+S)/(1-S)); return z.a

def certify(ns,nv):
    total=iv.mpf(0); used=Fraction(0)
    ds=(SSTAR-S0)/ns
    for i in range(ns):
        slo=S0+i*ds; shi=slo+ds
        vlo=(1-slo)/11
        vhi=PEAK-shi
        if vlo>=vhi: continue
        dv=(vhi-vlo)/nv
        for j in range(nv):
            va=vlo+j*dv; vb=va+dv
            # u decreases with s and v
            umax=(1-slo-2*va)/(2*va)
            umin=(1-shi-2*vb)/(2*vb)
            # coarse monotone enclosure: Phi(u)-Phi(u+1/2) >= Phi(umax)-Phi(umin+1/2)
            p1=Phi(umax); p2=Phi(umin+Fraction(1,2)); diff=p1-p2
            if float(diff.a)<=0:
                continue
            factor=4*Wlo(slo)*(1/qiv(shi))*(1/(qiv(vb)**2))*diff
            area=qiv(ds*dv)
            total += factor*area
            used += ds*dv
    return total,used

for ns,nv in [(8,8),(12,10),(16,12),(24,16)]:
    z,area=certify(ns,nv)
    print(ns,nv,'lower=',mp.nstr(z.a,40),'upper=',mp.nstr(z.b,40),'area',float(area),'cache',Phi.cache_info())

def certify_Phi_decreasing(n=64):
    worst=-1e99
    for i in range(n):
        lo=Fraction(4)+Fraction(i,n)
        hi=Fraction(4)+Fraction(i+1,n)
        Ilo=simpson_integral(Fraction(2),lo-1,16)
        lowerPhi=(1+Ilo)/qiv(hi)
        H=qiv(hi)
        phi_hi=iv.log(H-2)/(H-1)
        num=phi_hi-lowerPhi
        der=num/qiv(lo)  # lo>0; conservative for sign once numerator<0
        worst=max(worst,float(der.b))
        assert float(num.b)<0
    return worst

print('Phi derivative certified negative on [4,5], worst upper derivative=',certify_Phi_decreasing())
