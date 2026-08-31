from math import gcd


def factor(n):
    fs=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p; e+=1
            fs.append((p,e))
        p += 1 if p==2 else 2
    if n>1: fs.append((n,1))
    return fs


def squarefree(n):
    return all(e==1 for _,e in factor(n))


def mu(n):
    fs=factor(n)
    if any(e>1 for _,e in fs): return 0
    return -1 if len(fs)%2 else 1


def prime(n):
    return n>=2 and len(factor(n))==1 and factor(n)[0]==(n,1)


def composite(n):
    return n>1 and not prime(n)


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*(p**k) for d in ds for k in range(e+1)]
    return sorted(ds)

clean=0
for q in range(6,500):
    if not squarefree(q):
        continue
    for j in range(1,q):
        g=gcd(q,j)
        d=q//g
        # Full sum over conductor lifts s|g whose primitive conductor q/s is composite.
        lhs=sum(mu(q//s) for s in divisors(g) if composite(q//s))
        if g==1:
            rhs=mu(q) if composite(q) else 0
        elif prime(d):
            rhs=1
        else:
            rhs=0
        assert lhs==rhs,(q,j,g,d,lhs,rhs)
        clean+=1

# Check the equivalent Mobius-selector form and the common-frequency gcd map.
desc=0
for q in range(6,300):
    if not squarefree(q):
        continue
    for j in range(1,q):
        g=gcd(q,j)
        d=q//g
        sel=sum(mu(s) for s in divisors(g) if composite(q//s))
        lhs=mu(q)*sel
        rhs=sum(mu(q//s) for s in divisors(g) if composite(q//s))
        assert lhs==rhs
        # For every state s, v=g/s recovers q=s*v*d and j=s*v*k exactly.
        for s in divisors(g):
            v=g//s
            k=j//g
            assert q==s*v*d
            assert j==s*v*k
            assert gcd(d,k)==1
            assert gcd(q,j)==s*v
            desc+=1

print('G712 EXACT DIAGNOSTICS PASS')
print('composite-selector states checked =',clean)
print('state/common-frequency identities checked =',desc)
print('selector: g=1 composite q -> mu(q); g>1,d prime -> +1; g>1,d composite -> 0')
print('finite checks are diagnostic only')
