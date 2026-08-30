from fractions import Fraction
from math import isqrt


def primes_upto(n):
    ps=[]
    for x in range(2,n+1):
        ok=True
        for p in ps:
            if p*p>x: break
            if x%p==0:
                ok=False; break
        if ok: ps.append(x)
    return ps

PS=primes_upto(200)

def factor(n):
    out={}
    x=n
    for p in PS:
        if p*p>x: break
        while x%p==0:
            out[p]=out.get(p,0)+1; x//=p
    if x>1: out[x]=out.get(x,0)+1
    return out

def mu(n):
    f=factor(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1

def divisors(n):
    ds=[1]
    for p,e in factor(n).items():
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)

def kappa(n):
    return sum(mu(d)*mu(n//d) for d in divisors(n))

def logvec(n):
    return factor(n)

def addvec(dst, src, scale=1):
    for p,e in src.items():
        dst[p]=dst.get(p,0)+scale*e
        if dst[p]==0: del dst[p]

def subvec(a,b):
    out=dict(a)
    addvec(out,b,-1)
    return out

# Exact formal-log verification of kappa * log = -mu log,
# and exact unordered-pair decomposition including square diagonal.
for n in range(2,151):
    lhs={}
    for d in divisors(n):
        q=n//d
        addvec(lhs, logvec(q), kappa(d))
    rhs={p:-mu(n)*e for p,e in factor(n).items() if -mu(n)*e}
    assert lhs==rhs, (n,lhs,rhs)

    paired={}
    for d in divisors(n):
        q=n//d
        if d<q:
            addvec(paired, logvec(q), kappa(d))
            addvec(paired, logvec(d), kappa(q))
        elif d==q:
            addvec(paired, logvec(d), kappa(d))
    assert paired==lhs, (n,paired,lhs)


def E1(a,c):
    return Fraction(7,10)*(a+c)+Fraction(1,4)*max(a,c)+Fraction(3,20)

def E2(a,c):
    return Fraction(7,8)*(a+c)+Fraction(1,8)*max(a,c)

def good(a,c):
    if a+c < 1:
        return True
    return E1(a,c)<1 and E2(a,c)<1

def tau(a):
    assert Fraction(1,2) <= a <= Fraction(10,19)
    if a <= Fraction(17,33):
        return (17-14*a)/19
    return (17-19*a)/14

# Headline Route125 wall and reflected-frequency switch.
a=Fraction(1,2)
c=Fraction(10,19)
cref=1-c
assert E1(a,c)==1
assert E2(a,c)==Fraction(293,304)
assert cref==Fraction(9,19)
assert a+cref==Fraction(37,38) < 1
assert tau(a)==Fraction(10,19)
assert 1-tau(a)==Fraction(9,19)

# Exact pairwise-coverage endpoints.
assert tau(Fraction(17,33))==Fraction(17,33)
assert 1-tau(Fraction(17,33))==Fraction(16,33)
assert tau(Fraction(10,19))==Fraction(1,2)
assert 1-tau(Fraction(10,19))==Fraction(1,2)

# Rational grid verifies: for central y-factor exponents beta and 1-beta,
# both ordered convolution terms are good iff beta lies in (1-tau, tau)
# throughout the nonempty switching wedge 1/2 <= alpha < 10/19.
alphas=[Fraction(1,2),Fraction(51,100),Fraction(17,33),Fraction(52,99),Fraction(10,19)-Fraction(1,10000)]
betas=[Fraction(j,200) for j in range(1,200)]
for aa in alphas:
    t=tau(aa)
    for b in betas:
        both=good(aa,b) and good(aa,1-b)
        band=(1-t < b < t)
        assert both==band, (aa,b,t,both,band,E1(aa,b),E1(aa,1-b))

# At alpha=1/2, whenever the standard large coefficient hits/fails the 10/19 wall,
# its reflected companion has no material nonzero frequencies, but the hard term remains.
for den in range(19,121):
    for num in range(1,den):
        b=Fraction(num,den)
        if b >= Fraction(10,19):
            assert Fraction(1,2)+(1-b) <= Fraction(37,38) < 1 or b>Fraction(10,19)
            assert good(Fraction(1,2),1-b)
            assert not good(Fraction(1,2),b) or b==Fraction(10,19)

print('G339 asymmetric orientation exact checks: PASS')
print('alpha=1/2 pairwise BC/rapid band: 9/19 < beta < 10/19')
print('switch: beta=10/19 => reflected exponent 1-beta=9/19 and H_ref=N^(-1/38)')
print('pairwise wedge collapses at alpha=10/19, beta=1/2')
