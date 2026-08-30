from fractions import Fraction as F
from math import prod

# Exact audit of the Q-exponent ledger in G366.
def D1(h,l): return F(15,8)+F(3,4)*h+F(1,4)*l
def D2(h,s,l): return F(2)+h-F(1,4)*s+F(1,4)*l
def D3(h,s): return F(7,4)+F(3,4)*h+F(1,4)*s
def D4(h): return F(15,8)+h
def G1(h,l): return F(2)+F(3,4)*h-F(1,4)*l
def G2(h,l): return F(7,4)+F(3,4)*h+F(1,4)*l

def gaps(h,s,c):
    return [
        F(2)-D1(h,c),
        F(2)-D2(h,s,c),
        F(2)-D3(h,s),
        F(2)-D4(h),
        F(2)-G1(h,c),
        F(2)-G2(h,s),
        s-h-c,
    ]

# Advertised example beta=10/19, tau=1/4.
beta=F(10,19); tau=F(1,4)
h=2*beta-1; sigma=2*tau; c=F(17,76)
assert h == F(1,19)
assert sigma == F(1,2)
assert 3*h < c < min(sigma-4*h, (1-6*h)/2)
assert sigma < 1-3*h
assert all(x>0 for x in gaps(h,sigma,c))
assert min(gaps(h,sigma,c)) == F(5,304)

# Translation of the clean Q-scale collar to N-scale beta,tau.
assert h < F(1,12)
assert 7*h < sigma < 1-3*h
assert beta < F(13,24)
assert tau > 7*beta-F(7,2)
assert tau < 2-3*beta
assert 7*beta-F(7,2) == F(7,38)
assert 2-3*beta == F(8,19)

# Poisson frequency restoration in primitive Route125 cell:
# A=Q, M=Q^(1+h), F=Q^(1-h), N=Q^2.
# prefactor F/A=Q^-h; nonzero frequency count H=AM/N=Q^h.
assert (-h)+h == 0

# Prime-power and restored p|r errors save in the certified collar.
# prime powers: Q R P^(1/2) = Q^(2+h-sigma/2)
# p|r: Q R = Q^(2+h-sigma)
assert 2+h-sigma/F(2) < 2
assert 2+h-sigma < 2

# Dirichlet-convolution coefficient bound identity tau*tau=d4.
def factor(n):
    f=[]; p=2
    while p*p<=n:
        e=0
        while n%p==0:
            n//=p; e+=1
        if e: f.append((p,e))
        p+=1
    if n>1: f.append((n,1))
    return f

def tau(n):
    return prod(e+1 for _,e in factor(n))

def d4(n):
    return prod((e+1)*(e+2)*(e+3)//6 for _,e in factor(n))

for n in range(1,2001):
    lhs=sum(tau(d)*tau(n//d) for d in range(1,n+1) if n%d==0)
    assert lhs == d4(n), (n,lhs,d4(n))

# Grid-check the existence elimination away from boundaries:
# 3h<c<min(sigma-4h,(1-6h)/2) iff sigma>7h and h<1/12,
# with separate upper condition sigma<1-3h.
for Hnum in range(1,25):
    hh=F(Hnum,300) # < 1/12 for Hnum<25
    for Snum in range(1,299):
        ss=F(Snum,300)
        left=3*hh
        right=min(ss-4*hh,(1-6*hh)/2)
        exists=left<right and ss<1-3*hh
        clean=(hh<F(1,12) and 7*hh<ss<1-3*hh)
        assert exists == clean, (hh,ss,left,right,exists,clean)

print('OK: G366/G378 exact exponent, Poisson-family, error, and d4 ledgers verified')
