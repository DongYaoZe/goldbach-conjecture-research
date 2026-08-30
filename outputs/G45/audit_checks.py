import math

def primes_upto(n):
    sieve = bytearray(b"\x01")*(n+1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(n**0.5)+1):
        if sieve[p]:
            sieve[p*p:n+1:p] = b"\x00"*(((n-p*p)//p)+1)
    return [i for i in range(2,n+1) if sieve[i]]

P = primes_upto(200000)
ODD = [p for p in P if p>2]
C2 = math.prod(1.0-1.0/(p-1)**2 for p in ODD)
A0 = math.prod(1.0-1.0/(p*(p-1)) for p in ODD)
EG = math.exp(0.5772156649015329)

def a(p): return (p-1)/(p-2)
def b(p): return 1-1/(p*(p-1))
def c(p): return 1-1/(p-1)**2

def L(q):
    return 2*C2*math.prod(a(p) for p in ODD if p<q)/(q*(q-1))

def F_support(D):
    D=set(D)
    S=2*C2*math.prod(a(p) for p in D)
    A=A0/math.prod(b(p) for p in D)
    return S*(1-A)

def B_gt(q):
    return math.prod(b(p) for p in ODD if p>q)

# 1. p=2 product-convention identity and asymptotic constant.
for q in [5,11,31,101,1009,10007]:
    if q not in P: continue
    lhs=2*C2*math.prod(a(p) for p in ODD if p<q)
    rhs=math.prod(p/(p-1) for p in P if p<q)*math.prod(c(p) for p in ODD if p>=q)
    assert abs(lhs-rhs) <= 5e-11*max(1.0,abs(lhs))
    ratio=L(q)*q*q/math.log(q)
    print(f"q={q:5d} identity_relerr={abs(lhs-rhs)/lhs:.3e}  L*q^2/logq={ratio:.12f}  e^gamma={EG:.12f}")

# 2. Finite support falsification: all supports from first 8 odd primes.
small=[3,5,7,11,13,17,19,23]
checked=0
for mask in range(1<<len(small)):
    D={small[i] for i in range(len(small)) if (mask>>i)&1}
    # least missing odd prime within this finite prefix
    missing=[p for p in small if p not in D]
    if not missing:
        continue
    q=missing[0]
    if any(p<q and p not in D for p in small):
        continue
    F=F_support(D)
    assert F+1e-12 >= L(q)
    # strengthened bound uses an approximated B_gt; truncation makes B_gt too large,
    # hence L/B_gt slightly smaller than the true strengthened RHS only by the omitted tail.
    # We therefore use it only as corroboration, not proof.
    assert F+1e-10 >= L(q)/B_gt(q)
    checked+=1
print('finite supports checked:',checked)

# 3. Exact support statement for sample even N and k.
def isprime(n):
    if n<2:return False
    for p in range(2,int(n**0.5)+1):
        if n%p==0:return n==p
    return True
for N in range(4,500,2):
    q=next(p for p in P if p>2 and N%p)
    for k in range(2,500):
        if math.gcd(k,N)==1:
            assert k>=q
print('support exclusion checked for even N<500, k<500')

# 4. Primorial divisibility exactness.
for N in range(4,5000,2):
    q=next(p for p in P if p>2 and N%p)
    prod=2
    for p in P:
        if 2<p<q: prod*=p
    assert N%prod==0
print('primorial divisibility checked for even N<5000')

# 5. Exact dyadic count, strict endpoint 2H>q.
def exact_J(q,H0):
    H=2
    c=0
    while H < H0:
        if 2*H>q: c+=1
        H*=2
    return c

def formula_J(q,H0):
    return max(0, math.ceil(math.log(H0,2))-math.floor(math.log(q/2,2))-1)
for q in [3,5,7,31,97,127,193,199,257]:
    for H0 in [8,9,16,17,64,100,128,129,256]:
        j=exact_J(q,H0)
        assert j==formula_J(q,H0),(q,H0,j,formula_J(q,H0))
        if q>=2*H0: assert j==0
print('dyadic exact-count formula checked on endpoint grid')

# 6. One-hole primorial scans: exploratory evidence only.
for q in [5,7,11,31,101]:
    prefix=[p for p in ODD if p<q]
    S=2*C2*math.prod(a(p) for p in prefix)
    den=math.prod(b(p) for p in prefix)
    best=(S*(1-A0/den),q)
    for p in ODD:
        if p<=q: continue
        if p>5*q*q: break
        S*=a(p); den*=b(p)
        f=S*(1-A0/den)
        if f<best[0]: best=(f,p)
    print(f"one-hole q={q:3d}: best_y={best[1]:6d}, y/q^2={best[1]/q**2:.3f}, F/L={best[0]/L(q):.6f}")

print('all G45 finite audit checks passed')
