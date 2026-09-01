from fractions import Fraction
from itertools import combinations
from math import prod, gcd


def mobius_sf(n):
    x=n; k=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; k+=1
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1:k+=1
    return -1 if k%2 else 1

def phi(n):
    out=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            out=out//p*(p-1)
            while x%p==0:x//=p
        p+=1
    if x>1: out=out//x*(x-1)
    return out

def omega(n):
    if n==1:return 0
    x=n;k=0;p=2
    while p*p<=x:
        if x%p==0:
            k+=1
            while x%p==0:x//=p
        p+=1
    if x>1:k+=1
    return k

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

# G718 v-sum / cross-Omega compression.
for G in [1,2,3,5,6,10,15,30,42]:
    assert mobius_sf(G)!=0
    F=sum(Fraction(mobius_sf(v)*v,phi(v)) for v in divisors(G))
    assert F==Fraction(mobius_sf(G),phi(G))
    for d in [1,2,3,5,6,10,15,30,35]:
        if mobius_sf(d)==0 or gcd(G,d)!=1: continue
        S=sum(Fraction(mobius_sf(v)*v,phi(v)) for v in divisors(G) if omega(v*d)>=2)
        if omega(d)>=2:
            target=F
        elif omega(d)==1:
            target=F-1
        else:
            target=F-1+sum(Fraction(p,p-1) for p in divisors(G) if p>1 and omega(p)==1)
        assert S==target,(G,d,S,target)
print('PASS cross-Omega v-state compression')

# Exact corrected composite-state decomposition including centered projector.
for q,j,M in [(105,3,70),(210,6,77),(330,10,143),(385,5,154)]:
    if mobius_sf(q)==0: continue
    G=gcd(q,j); R0=q//G
    if gcd(G,R0)!=1: continue
    direct=Fraction(0)
    for w in divisors(R0):
        d=R0//w
        for v in divisors(G):
            if omega(v*d)<2: continue
            coeff=Fraction(mobius_sf(R0),G)*Fraction(mobius_sf(v)*v,w*phi(v)*phi(w))
            Pi=Fraction(1 if M%d==0 else 0,1)-Fraction(1,phi(d))
            direct += coeff*Pi
    F=Fraction(mobius_sf(G),phi(G))
    collapsed=Fraction(0)
    for w in divisors(R0):
        d=R0//w
        S=F-(1 if omega(d)==1 else 0)
        if d==1:
            S=F-1+sum(Fraction(p,p-1) for p in divisors(G) if p>1 and omega(p)==1)
        Pi=Fraction(1 if M%d==0 else 0,1)-Fraction(1,phi(d))
        collapsed += Fraction(mobius_sf(R0),G)*Fraction(1,w*phi(w))*S*Pi
    assert direct==collapsed,(q,j,M,direct,collapsed)
print('PASS corrected composite-state collapse formula')

# Complementary-factor signed operator has nonzero constant Mellin mode.
prime_sets=[[2],[2,3],[2,3,5],[3,5,7],[2,3,5,7,11]]
for ps in prime_sets:
    R=prod(ps)
    lhs=sum(Fraction(mobius_sf(w),w*phi(w)) for w in divisors(R))
    rhs=prod(Fraction(p*(p-1)-1,p*(p-1)) for p in ps)
    assert lhs==rhs and lhs>0
print('PASS Artin-type nonvanishing complementary-factor mode')

# Composite all-Omega divisor zero mode and Ramaré identity.
for ps in [[2,3],[2,3,5],[3,5,7,11],[2,3,5,7,11]]:
    M=prod(ps); k=len(ps)
    comp=sum(mobius_sf(d) for d in divisors(M) if omega(d)>=2)
    assert comp==k-1
    ram=Fraction(0)
    for d in divisors(M):
        od=omega(d)
        if od<2: continue
        term=-sum(Fraction(mobius_sf(d//p),od) for p in ps if d%p==0)
        assert term==mobius_sf(d)
        ram+=term
    assert ram==comp
print('PASS composite zero mode = omega(M)-1 and Ramare repartition')

# Corrected G718 v-summed composite-primitive-conductor hard zero mode.
# With F(G)=mu(G)/phi(G) and S_G(d)=F for composite d, F-1 for prime d,
# the unlocalized d|M, d>1 functional is k-F(G), not zero.
for G in [1,2,3,5,6,10,15,30,42]:
    if mobius_sf(G)==0: continue
    F=Fraction(mobius_sf(G),phi(G))
    for ps in [[2,3],[2,3,5],[3,5,7,11],[2,3,5,7,11]]:
        if any(G%p==0 for p in ps): continue
        M=prod(ps); k=len(ps)
        z=Fraction(0)
        for d in divisors(M):
            if d==1: continue
            S=F if omega(d)>=2 else F-1
            z += mobius_sf(d)*S
        assert z==k-F,(G,ps,z,k-F)
print('PASS corrected v-summed hard zero mode = omega(M)-mu(G)/phi(G)')

# Local convolution coefficients for f=mu/phi = (mu/n) * g.
def g_local_prime_power(p,k):
    if k==0:return Fraction(1)
    return Fraction(-1,p**k*(p-1))

def factorize(n):
    fs=[];x=n;p=2
    while p*p<=x:
        if x%p==0:
            k=0
            while x%p==0:x//=p;k+=1
            fs.append((p,k))
        p+=1
    if x>1:fs.append((x,1))
    return fs

def gcoef(n):
    z=Fraction(1)
    for p,k in factorize(n):z*=g_local_prime_power(p,k)
    return z
for n in range(1,300):
    conv=Fraction(0)
    for d in divisors(n):
        m=n//d
        conv += gcoef(d)*Fraction(mobius_sf(m),m)
    target=Fraction(mobius_sf(n),phi(n)) if mobius_sf(n)!=0 else Fraction(0)
    assert conv==target,(n,conv,target)
print('PASS exact f=(mu/n)*g convolution through n<300')

print('ALL G740 EXACT DIAGNOSTICS PASS')
