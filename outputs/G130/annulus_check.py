import math


def factor(n):
    fs=[]
    d=2
    while d*d<=n:
        if n%d==0:
            e=0
            while n%d==0:
                n//=d; e+=1
            fs.append((d,e))
        d+=1
    if n>1:
        fs.append((n,1))
    return fs


def mu(n):
    if n==1:
        return 1
    s=0
    for _,e in factor(n):
        if e>1:
            return 0
        s+=1
    return -1 if s%2 else 1


def phi(n):
    out=n
    for p,_ in factor(n):
        out=out//p*(p-1)
    return out


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[a*p**j for a in ds for j in range(e+1)]
    return sorted(ds)


N=1_000_000
eta1=0.24
eta2=1/3
alpha1=N**eta1
alpha2=N**eta2


def xcut(m,a):
    return math.ceil(m/a)-1


def pstar(m,a):
    x=xcut(m,a)
    return mu(m)*sum(mu(k)*math.log(k/m) for k in divisors(m)
                     if k<=x and math.gcd(k,N)==1)


def J(m,a):
    x=xcut(m,a)
    return sum(mu(k)/phi(k)*math.log(k/m) for k in range(1,x+1)
               if math.gcd(k,N)==1)


def centered(m,a):
    return pstar(m,a)-mu(m)*J(m,a)


def difference_rhs(m):
    annulus=sum(mu(d)*math.log(d) for d in divisors(m)
                if alpha1<d<=alpha2 and math.gcd(m//d,N)==1)
    x1=xcut(m,alpha1)
    x2=xcut(m,alpha2)
    shell=mu(m)*sum(mu(k)/phi(k)*math.log(k/m)
                    for k in range(x2+1,x1+1) if math.gcd(k,N)==1)
    return annulus+shell,annulus,shell

checked=0
maxerr=0.0
for m in range(2,5001):
    if mu(m)==0:
        continue
    lhs=centered(m,alpha2)-centered(m,alpha1)
    rhs,_,_=difference_rhs(m)
    maxerr=max(maxerr,abs(lhs-rhs))
    checked+=1

# Near-quarter rough classification: eps=.01<1/12, so any product of two
# alpha1-rough primes exceeds alpha2. Check that no annulus divisor of a
# rough squarefree composite up to 200000 has Omega(d)>=2.
violation=None
rough_counts={}
for m in range(2,200001):
    fs=factor(m)
    if any(e>1 for _,e in fs) or len(fs)<2:
        continue
    if min(p for p,_ in fs)<=alpha1:
        continue
    rough_counts[len(fs)]=rough_counts.get(len(fs),0)+1
    anns=[d for d in divisors(m) if alpha1<d<=alpha2]
    if any(len(factor(d))>=2 for d in anns):
        violation=(m,fs,anns)
        break

print(f'N={N} eta1={eta1} eta2={eta2}')
print(f'alpha1={alpha1:.15f} alpha2={alpha2:.15f}')
print(f'centered-difference checks={checked}')
print(f'max_abs_error={maxerr:.18e}')
print(f'rough_counts_up_to_200000={rough_counts}')
print(f'rough_annulus_composite_divisor_violation={violation}')
assert maxerr < 1e-12
assert violation is None
print('PASS')
