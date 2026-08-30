import math
from collections import Counter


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
    s=1
    for p,e in factor(n):
        if e>1: return 0
        s=-s
    return s


def lam(n):
    if n<2: return 0.0
    fs=factor(n)
    if len(fs)==1:
        return math.log(fs[0][0])
    return 0.0


def block_raw(N, alpha, H):
    total=0.0
    for k in range(H, 2*H):
        if k >= (N-1)/alpha:
            continue
        mk=mu(k)
        if not mk: continue
        for n in range(1, N):
            if not (n < N-alpha*k):
                continue
            if (n-N)%k: continue
            m=N-n
            total += mk*lam(n)*mu(m)*math.log(k/m)
    return total


def block_kd(N, alpha, H):
    total=0.0
    for k in range(H,2*H):
        if k >= (N-1)/alpha:
            continue
        for d in range(1, N):
            if not d>alpha: continue
            if k*d>=N: break
            total += -mu(d)*(mu(k*d)**2)*math.log(d)*lam(N-k*d)
    return total


def block_dfirst(N, alpha, H):
    total=0.0
    for d in range(1,N):
        if not d>alpha: continue
        for k in range(H,2*H):
            if k >= (N-1)/alpha:
                continue
            if k*d>=N: continue
            total += -mu(d)*(mu(k*d)**2)*math.log(d)*lam(N-k*d)
    return total

# Exact Mobius identity.
for k in range(1,80):
    for d in range(1,80):
        assert mu(k)*mu(k*d) == mu(d)*(mu(k*d)**2), (k,d)

# Several exact triangular blocks.
cases=[(120,5,4),(200,7,5),(420,9,8),(840,11,12)]
for N,alpha,H in cases:
    a=block_raw(N,alpha,H)
    b=block_kd(N,alpha,H)
    c=block_dfirst(N,alpha,H)
    assert abs(a-b)<1e-9*(1+abs(a)), (N,alpha,H,a,b)
    assert abs(a-c)<1e-9*(1+abs(a)), (N,alpha,H,a,c)
    print(f'N={N} alpha={alpha} H={H}: raw={a:.12g} kd={b:.12g} dfirst={c:.12g}')

# A fixed reflected m can admit several k divisors, and the quotient d changes with k.
m=30
print('m=30 quotient table:')
for k in [1,2,3,5,6,10,15,30]:
    if m%k==0:
        d=m//k
        print(f'  k={k:2d}, d={d:2d}, mu(k)mu(m)={mu(k)*mu(m):2d}, mu(d)mu^2(m)={mu(d)*(mu(m)**2):2d}')

# Log-ledger model. Let L=log Q.  Exponents below mean a factor L^e.
# Balanced-semiprime moduli: family constant saves L^-2 on each quadratic form,
# hence L^-2 after Cauchy; derivative log d costs L^+1 -> L^-1.
# If semiprime d is moved to one coefficient side, its support density L^-2
# gives only an L^-1 reduction in its L2 norm; derivative log d costs L^+1,
# so the coefficient has net L^0. Dense k moduli give no family sparsity.
ledger={
    'd_as_modulus_generic_weighted': -2+1,
    'k_as_modulus_optimistic_semiprime_coefficient_weighted': (-1)+1,
    'd_as_modulus_F4_coarse_Route051': 0,
}
print('log-ledger exponents e in x*(log Q)^e:')
for key,val in ledger.items():
    print(f'  {key}: e={val:+d}')
assert ledger['d_as_modulus_generic_weighted']==-1
assert ledger['k_as_modulus_optimistic_semiprime_coefficient_weighted']==0
assert ledger['d_as_modulus_F4_coarse_Route051']==0


# Reciprocal-pair audit on the mutual-high region.
def pair_coeff(k,d):
    return -mu(d)*math.log(d) - mu(k)*math.log(k)

examples=[(5,6),(7,10),(6,35),(6,10),(15,14)]
print('reciprocal pair coefficients:')
for k,d in examples:
    if mu(k*d)==0:
        print(f'  k={k}, d={d}: nonsquarefree product, physical coefficient vanishes')
        continue
    c=pair_coeff(k,d)
    if mu(k)==-mu(d):
        target=mu(d)*math.log(k/d)
        kind='opposite parity -> log ratio'
    else:
        target=-mu(d)*math.log(k*d)
        kind='same parity -> log product'
    assert abs(c-target)<1e-12
    print(f'  k={k:2d}, d={d:2d}, mu(k)={mu(k):+d}, mu(d)={mu(d):+d}: {kind}, coeff={c:.12g}')

# General parity statement for squarefree coprime pairs.
for k in range(2,60):
    for d in range(2,60):
        if mu(k*d)==0:
            continue
        c=pair_coeff(k,d)
        omega=sum(e for _,e in factor(k*d))
        if omega%2==1:
            assert mu(k)==-mu(d)
            assert abs(c-mu(d)*math.log(k/d))<1e-12
        else:
            assert mu(k)==mu(d)
            assert abs(c+mu(d)*math.log(k*d))<1e-12

# Same-dyadic opposite-parity pair loses the derivative-sized log.
for k in range(50,100):
    for d in range(50,100):
        if mu(k*d)==0 or mu(k)!=-mu(d):
            continue
        assert abs(pair_coeff(k,d)) <= math.log(2)+1e-12

# Mutual-high ordered domain is exactly the domain on which both orientations exist.
N=10**6
alpha=800
K=(N-1)/alpha
for k in range(700,1300,37):
    for d in range(700,1300,41):
        if k*d>=N:
            continue
        original = (k<K and d>alpha)
        swapped  = (d<K and k>alpha)
        both = original and swapped
        mutual = (alpha<k<K and alpha<d<K)
        assert both==mutual
print('reciprocal parity/domain assertions passed.')

print('All assertions passed.')
