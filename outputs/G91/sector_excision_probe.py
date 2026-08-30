import math
from math import gcd


def factor(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            out.append((p,e))
        p += 1 if p==2 else 2
    if n>1: out.append((n,1))
    return out

def mu(n):
    if n==1: return 1
    fs=factor(n)
    if any(e>1 for _,e in fs): return 0
    return -1 if len(fs)%2 else 1

def phi(n):
    r=n
    for p,_ in factor(n): r=r//p*(p-1)
    return r

def mangoldt(n):
    if n<=1: return 0.0
    fs=factor(n)
    return math.log(fs[0][0]) if len(fs)==1 else 0.0

def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)

def weights(m, alpha):
    low=-sum(mu(d)*math.log(d) for d in divisors(m) if d<=alpha)
    high=-sum(mu(d)*math.log(d) for d in divisors(m) if d>alpha)
    return low,high

# Exhaustive identity and squarefree-composite cancellation.
for m in range(2,401):
    for alpha in [1,2,3,4,5,6,7.5,10,math.sqrt(m),m/2,m]:
        lo,hi=weights(m,alpha)
        assert abs((lo+hi)-mangoldt(m))<1e-10,(m,alpha,lo,hi,mangoldt(m))
        squarefree = all(e==1 for _,e in factor(m))
        composite = len(factor(m))>=2
        if squarefree and composite:
            assert abs(lo+hi)<1e-10,(m,alpha,lo,hi)

# Canonical Omega=3 signs: m=3*5*17, alpha=10.
p1,p2,p3=3,5,17
m=p1*p2*p3
alpha=10
lo,hi=weights(m,alpha)
assert [d for d in divisors(m) if d<=alpha]==[1,p1,p2]
assert abs(lo-math.log(p1*p2))<1e-10
assert abs(hi+math.log(p1*p2))<1e-10

# Equality boundary goes to LOW, so the canonical formula requires strict p1p2>alpha and p3>alpha.
lo_eq3,hi_eq3=weights(m,p3)
lo_eq12,hi_eq12=weights(m,p1*p2)
assert p3 in [d for d in divisors(m) if d<=p3]
assert p1*p2 in [d for d in divisors(m) if d<=p1*p2]
assert abs((lo_eq3+hi_eq3))<1e-10
assert abs((lo_eq12+hi_eq12))<1e-10
assert abs(lo_eq3-math.log(p1*p2))>1e-6
assert abs(lo_eq12-math.log(p1*p2))>1e-6

# Prime and proper prime-power diagnostics.
prime=17
pp=49
lp,hp=weights(prime,10)
lpp,hpp=weights(pp,10)
assert abs(lp+hp-math.log(prime))<1e-10
assert abs(lpp+hpp-math.log(7))<1e-10
assert mu(pp)==0  # hence mu^2(pp) kills the proper-prime-power complement in S1/S2.

# gcd(m,N)>1 does not obstruct RAW fixed-m cancellation when reflected Lambda is nonzero.
N_gcd=24
m_gcd=15
n_gcd=N_gcd-m_gcd
assert gcd(m_gcd,N_gcd)>1 and abs(mangoldt(n_gcd)-math.log(3))<1e-10
lg,hg=weights(m_gcd,4)
assert abs(mangoldt(n_gcd)*(lg+hg))<1e-10

# A concrete centering diagnostic. N=266, m=255=3*5*17, n=11, alpha=10.
# B={255}. Physical S2^B = -S1^B, but a B-restricted Route006-style mean is nonzero.
N=266; m0=255; n0=N-m0; alpha=10.0; K=(N-1)/alpha
assert n0==11 and gcd(m0,N)==1
S1B=mangoldt(n0)*weights(m0,alpha)[0]
S2B=mangoldt(n0)*weights(m0,alpha)[1]
assert abs(S1B+S2B)<1e-10

MB=0.0
PB=0.0
terms=[]
for k in range(1,math.ceil(K)):
    if not (k<K) or gcd(k,N)!=1:
        continue
    base=mu(k)*mangoldt(n0)*mu(m0)*math.log(k/m0)
    # physical progression includes this selected m only if k|m0; strict triangle is automatic iff d=m0/k>alpha
    physical = base if (m0%k==0 and m0/k>alpha) else 0.0
    mean = mu(k)/phi(k)*mangoldt(n0)*mu(m0)*math.log(k/m0)
    PB += physical
    MB += mean
    terms.append((k,physical,mean))
assert abs(PB-S2B)<1e-10
assert abs(MB)>1e-6
EB=PB-MB
assert abs((MB+EB)-PB)<1e-10

print('all assertions passed')
print(f'canonical m={m}, alpha={alpha:g}: W_low={lo:.12f}, log(p1p2)={math.log(p1*p2):.12f}, W_high={hi:.12f}')
print(f'equality alpha=p3={p3}: W_low={lo_eq3:.12f}, W_high={hi_eq3:.12f}')
print(f'equality alpha=p1p2={p1*p2}: W_low={lo_eq12:.12f}, W_high={hi_eq12:.12f}')
print(f'prime m={prime}: W_total={lp+hp:.12f}=Lambda(m)')
print(f'proper prime power m={pp}: raw W_total={lpp+hpp:.12f}=Lambda(m), mu^2(m)=0')
print(f'gcd example N={N_gcd}, m={m_gcd}, n={n_gcd}: Lambda(n)*(W_low+W_high)={mangoldt(n_gcd)*(lg+hg):.3e}')
print(f'centering example N={N}, B={{255}}, alpha={alpha:g}, K={K:.3f}')
print(f'  S1^B={S1B:.12f}, S2^B={S2B:.12f}, sum={S1B+S2B:.3e}')
print(f'  restricted physical P_B={PB:.12f}, restricted mean M_B={MB:.12f}, discrepancy E_B={EB:.12f}')
print('  M_B is nonzero: physical sector excision is not a pointwise cancellation of centered means.')

# General squarefree-composite low-side price is NOT sign-definite.
lo30,hi30=weights(30,10)
assert abs(lo30 + math.log(2))<1e-10
assert abs(hi30 - math.log(2))<1e-10
print(f'general-sign example m=30, alpha=10: W_low={lo30:.12f}=-log2, W_high={hi30:.12f}=+log2')
