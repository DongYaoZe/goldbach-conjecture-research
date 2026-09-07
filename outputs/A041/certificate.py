from fractions import Fraction as F
from decimal import Decimal, getcontext
import sys

# Standalone A041 certificate.  No parent code is imported.
# Arithmetic is exact rational interval arithmetic.  Every logarithm is enclosed
# by a finite atanh series with an explicit geometric tail, and every integral
# is enclosed by composite Simpson plus an interval bound for f''''.

LOG_TERMS = 40
PANELS = 12
ORDER = 4

class IV:
    __slots__ = ('lo','hi')
    def __init__(self, lo, hi=None):
        self.lo = lo if isinstance(lo,F) else F(lo)
        self.hi = self.lo if hi is None else (hi if isinstance(hi,F) else F(hi))
        assert self.lo <= self.hi
    def __add__(self, o):
        o=asiv(o); return IV(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self): return IV(-self.hi,-self.lo)
    def __sub__(self,o): return self + (-asiv(o))
    def __rsub__(self,o): return asiv(o) + (-self)
    def __mul__(self,o):
        o=asiv(o); p=(self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi)
        return IV(min(p),max(p))
    __rmul__=__mul__
    def reciprocal(self):
        assert not (self.lo <= 0 <= self.hi)
        vals=(1/self.lo,1/self.hi)
        return IV(min(vals),max(vals))
    def __truediv__(self,o): return self*asiv(o).reciprocal()
    def __rtruediv__(self,o): return asiv(o)*self.reciprocal()

def asiv(x): return x if isinstance(x,IV) else IV(x)

def log_scalar(q, terms=LOG_TERMS):
    assert q>0
    w=(q-1)/(q+1)
    w2=w*w
    p=w
    s=F(0)
    for k in range(terms):
        s += p/F(2*k+1)
        p *= w2
    partial=2*s
    r=abs(w)
    tail=2*r**(2*terms+1)/(F(2*terms+1)*(1-r*r))
    if w>=0: return IV(partial,partial+tail)
    return IV(partial-tail,partial)

def ilog(x):
    x=asiv(x); assert x.lo>0
    a=log_scalar(x.lo); b=log_scalar(x.hi)
    return IV(a.lo,b.hi)

class Jet:
    __slots__=('c',)
    def __init__(self,x):
        if isinstance(x,Jet): self.c=x.c[:]
        elif isinstance(x,list): self.c=x
        else: self.c=[asiv(x)]+[IV(0) for _ in range(ORDER)]
    def __add__(self,o):
        o=Jet(o); return Jet([a+b for a,b in zip(self.c,o.c)])
    __radd__=__add__
    def __neg__(self): return Jet([-a for a in self.c])
    def __sub__(self,o): return self + (-Jet(o))
    def __rsub__(self,o): return Jet(o)+(-self)
    def __mul__(self,o):
        o=Jet(o); out=[]
        for n in range(ORDER+1):
            z=IV(0)
            for k in range(n+1): z=z+self.c[k]*o.c[n-k]
            out.append(z)
        return Jet(out)
    __rmul__=__mul__
    def inverse(self):
        out=[1/self.c[0]]
        for n in range(1,ORDER+1):
            z=IV(0)
            for k in range(1,n+1): z=z+self.c[k]*out[n-k]
            out.append(-z/self.c[0])
        return Jet(out)
    def __truediv__(self,o): return self*Jet(o).inverse()
    def __rtruediv__(self,o): return Jet(o)*self.inverse()

def jlog(x):
    if not isinstance(x,Jet): return ilog(x)
    inv=x.inverse().c
    out=[ilog(x.c[0])]
    for n in range(1,ORDER+1):
        z=IV(0)
        for k in range(1,n+1): z=z + k*x.c[k]*inv[n-k]
        out.append(z/n)
    return Jet(out)

def fun(k,x,c):
    if k==0: return 8*jlog((1-3*x)/(2*x))*jlog((1+x)/(1-x))/(x*(1-x))
    if k==1: return 8*jlog((1-3*x)/(2*x))*c/(x*(1-x))
    if k==2: return 256*jlog((57-224*x)/(64*x))*c/(x*(57-160*x))
    g=jlog((1-2*x)/x)/(x*(1-x))
    if k==3: return 4*g*(jlog((9*x-1)/(1-x))-2+10*x)
    if k==4: return 4*g*(x-jlog(1-x))
    if k==5: return 4*g*c
    raise ValueError(k)

def simpson(k,a,b,c,n=PANELS):
    w=(b-a)/n
    total=IV(0)
    for j in range(n):
        l=a+j*w; r=l+w; m=(l+r)/2
        base=asiv(w)*(fun(k,asiv(l),c)+4*fun(k,asiv(m),c)+fun(k,asiv(r),c))/6
        z=Jet([IV(l,r),IV(1),IV(0),IV(0),IV(0)])
        c4=fun(k,z,Jet(c)).c[4] # f'''' / 24
        M=max(abs(c4.lo),abs(c4.hi))
        rem=M*w**5/120            # = sup|f''''| w^5 / 2880
        total=total + base + IV(-rem,rem)
    return total

def dec(q, digits=30):
    getcontext().prec=digits+15
    return Decimal(q.numerator)/Decimal(q.denominator)

def floor_grid(q,digits=18):
    m=10**digits
    return F((q.numerator*m)//q.denominator,m)
def ceil_grid(q,digits=18):
    m=10**digits
    return F(-((-q.numerator*m)//q.denominator),m)
def show(name,z):
    print(name+'_LOW',dec(z.lo))
    print(name+'_HIGH',dec(z.hi))
    print(name+'_WIDTH',dec(z.hi-z.lo))
    print(name+'_LOW_GRID18', floor_grid(z.lo,18))
    print(name+'_HIGH_GRID18', ceil_grid(z.hi,18))

# Exact decimal/rational target point; optional CLI argument permits a stronger-point check.
a=F(sys.argv[1]) if len(sys.argv)>1 else F(218873,125000)
target=F(1233,625)
print('CERTIFIED_A', a)
cap=1/a; b=2*cap-1; d=2-a; peak=F(25,128)
assert F(1,9)<b<peak and F(2,9)<d<F(1,3)
# c = -log(a-1), enclosed independently by the same atanh certificate.
c=-ilog(a-1)
ranges=[(F(1,9),b,IV(0)),(b,peak,c),(peak,F(19,96),c),
        (F(1,5),F(2,9),IV(0)),(F(2,9),d,IV(0)),(d,F(1,3),c+IV(d))]
vals=[simpson(k,lo,hi,par) for k,(lo,hi,par) in enumerate(ranges)]
plus=IV(0)
for z in vals[:3]: plus=plus+z
minus=IV(0)
for z in vals[3:]: minus=minus+z
K=4*(IV(2-a)-ilog(a-1))-plus+minus
excess=K-target
show('BASELINE_K',K)
show('BASELINE_EXCESS',excess)

# Imported certified postpeak finite lower sum from A024.
gain=F(330397760568319220442877401,500000000000000000000000000000)
# Route442 baseline shrink loss: lambda=2e-9 over [0.11251,0.14].
lam=F(1,500000000); s0=F(11251,100000); s1=F(7,50)
loss=lam*(1/s0**2-1/s1**2)
margin=IV(gain)-excess-IV(loss)
show('MARGIN',margin)
print('SHRINK_LOSS_EXACT',loss)
print('MARGIN_POSITIVE',margin.lo>0)
print('PANELS',PANELS,'LOG_TERMS',LOG_TERMS)
