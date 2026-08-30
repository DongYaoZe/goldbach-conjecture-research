from math import log


def mobius(n):
    m=n
    p=2
    sign=1
    while p*p<=m:
        if m%p==0:
            m//=p
            sign=-sign
            if m%p==0:
                return 0
            while m%p==0:
                m//=p
        p+=1
    if m>1:
        sign=-sign
    return sign


def von_mangoldt(n):
    if n < 2:
        return 0.0
    # n=p^k iff after finding the first prime divisor, all factors are p.
    p=2
    while p*p<=n and n%p:
        p+=1
    if p*p>n:
        return log(n)
    x=n
    while x%p==0:
        x//=p
    return log(p) if x==1 else 0.0


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def M(R,n):
    return sum(mobius(d) for d in divisors(n) if d<=R)


def A(R,n):
    return sum(mobius(d)*log(n//d) for d in divisors(n) if d<=R and n//d>=1)


def Q(R,n):
    return sum(mobius(d)*log(n//d) for d in divisors(n) if d>R and n//d>=1)


def addconv(f,g,N):
    return sum(f(x)*g(N-x) for x in range(1,N))


def kpp_direct(R,N):
    z=0.0
    for m1 in range(2,N):
        a=M(R,m1)
        if a==0: continue
        for m2 in range(2,N):
            b=M(R,m2)
            if b==0: continue
            for r in range(1,N):
                rem=N-m1*r
                if rem<=0 or rem%m2: continue
                s=rem//m2
                z += a*b*von_mangoldt(r)*von_mangoldt(s)
    return z


def kpm_direct(R,N):
    z=0.0
    for m in range(2,N):
        a=M(R,m)
        if a==0: continue
        for r in range(1,N):
            y=N-m*r
            if y<=0: break
            z += a*von_mangoldt(r)*mobius(y)
    return z


def check():
    tol=1e-9
    count=0
    for R in range(2,8):
        for N in range(6,55):
            # Route102 coefficient relation A=Lambda-Q.
            for n in range(1,N):
                assert abs(A(R,n) - (von_mangoldt(n)-Q(R,n))) < tol
            AA=addconv(lambda x:A(R,x),lambda x:A(R,x),N)
            PA=addconv(von_mangoldt,lambda x:A(R,x),N)
            LL=addconv(von_mangoldt,von_mangoldt,N)
            AM=addconv(lambda x:A(R,x),mobius,N)
            LM=addconv(von_mangoldt,mobius,N)
            kpp=kpp_direct(R,N)
            kpm=kpm_direct(R,N)
            assert abs(kpp-(AA-2*PA+LL)) < 2e-8
            assert abs(kpm-(AM-LM)) < 2e-8
            # Same K_PP as Q_R additive square.
            QQ=addconv(lambda x:Q(R,x),lambda x:Q(R,x),N)
            assert abs(kpp-QQ) < 2e-8
            count += 1
    print(f'PASS: {count} (R,N) cases; exact boundary identities agree numerically.')

if __name__=='__main__':
    check()