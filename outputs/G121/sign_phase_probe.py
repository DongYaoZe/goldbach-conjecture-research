import math

def factor(n):
    f=[]
    d=2
    while d*d<=n:
        while n%d==0:
            f.append(d); n//=d
        d += 1 if d==2 else 2
    if n>1: f.append(n)
    return f

def is_prime(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True

def squarefree(n):
    f=factor(n)
    return len(f)==len(set(f))

def mu(n):
    f=factor(n)
    if len(f)!=len(set(f)): return 0
    return -1 if len(f)%2 else 1

def phi(n):
    z=n
    for p in set(factor(n)):
        z=z//p*(p-1)
    return z

def divisors(n):
    ds=[1]
    for p in factor(n):
        ds += [d*p for d in ds]
    return sorted(set(ds))

def Wlow(m,alpha):
    return -sum(mu(d)*math.log(d) for d in divisors(m) if d<=alpha)

def Whigh(m,alpha):
    return -sum(mu(d)*math.log(d) for d in divisors(m) if d>alpha)

def Lambda(n):
    if n==1: return 0.0
    f=factor(n)
    if f and all(p==f[0] for p in f): return math.log(f[0])
    return 0.0

def core(m,alpha):
    a=1
    for p in sorted(set(factor(m))):
        if p<=alpha: a*=p
    return a, m//a

def J(N,m,alpha):
    x=math.ceil(m/alpha)-1
    return x, sum(mu(k)/phi(k)*math.log(k/m) for k in range(1,x+1) if math.gcd(k,N)==1)

# 1) Exact threshold illustration: strict roughness P^-(m)>N^eta.
N=100000
for eta in (1/3,0.32):
    alpha=N**eta
    rough3=[]
    for m in range(2,N):
        if not squarefree(m): continue
        fs=factor(m)
        if len(fs)>=3 and min(fs)>alpha:
            rough3.append((m,fs))
            break
    print(f'threshold N={N} eta={eta:.12f} alpha={alpha:.6f} first_rough_Omega>=3={rough3[:1]}')
assert not any(squarefree(m) and len(factor(m))>=3 and min(factor(m))>N**(1/3) for m in range(2,N))
assert 41*43*47 < N and 41 > N**0.32

# 2) Exhaustive smooth-core identity at a nonintegral alpha.
alpha=73.4
checked=0
for m in range(2,20000):
    if not squarefree(m) or len(factor(m))<2: continue
    a,r=core(m,alpha)
    if a<=alpha:
        assert abs(Wlow(m,alpha)-Lambda(a))<1e-10
        checked+=1
print(f'smooth_core_identity_checked={checked}')

# 3) eta=.4: favorable primitive rough semiprime with prime reflected n.
N=1_000_000; eta=0.4; alpha=N**eta
m=257*313; n=N-m
assert is_prime(n) and math.gcd(m,N)==1 and min(factor(m))>alpha and mu(m)==1
x,j=J(N,m,alpha)
assert abs(Whigh(m,alpha))<1e-12
C=-mu(m)*j # exact primitive centered coefficient P-mu*J, P=0
print(f'rough_example alpha={alpha:.6f} m={m}=257*313 n={n} prime={is_prime(n)} x={x} J={j:.12f} C={C:.12f}')
assert C>0

# 4) eta=.4: negative centered term with composite smooth core a<=alpha and NO smooth-core crossing.
# a=7*31=217<=alpha, r=311>alpha, m is squarefree Omega=3, primitive, N-m prime.
m=7*31*311; n=N-m; a,r=core(m,alpha)
assert a==217 and a<=alpha and r==311 and r>alpha
assert is_prime(n) and math.gcd(m,N)==1 and mu(m)==-1
wl,wh=Wlow(m,alpha),Whigh(m,alpha)
assert abs(wl)<1e-12 and abs(wh)<1e-12 # Lambda(217)=0
x,j=J(N,m,alpha)
C=wh-mu(m)*j # exact primitive centered coefficient
print(f'noncrossing_negative alpha={alpha:.6f} m={m}=7*31*311 a={a}<=alpha r={r}>alpha n={n} prime={is_prime(n)} Wlow={wl:.3e} Whigh={wh:.3e} mu={mu(m)} x={x} J={j:.12f} C={C:.12f}')
assert C<0

print('ALL_ASSERTIONS_PASS')
