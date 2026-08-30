from math import gcd


def mobius(n: int) -> int:
    x=n
    s=0
    p=2
    while p*p<=x:
        if x%p==0:
            x//=p
            s+=1
            if x%p==0:
                return 0
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        s+=1
    return -1 if s%2 else 1


def sqfree(n: int) -> bool:
    return mobius(n)!=0

checked=0
for d in range(1,36):
    if not sqfree(d):
        continue
    for m in range(1,36):
        if not sqfree(m):
            continue
        g=gcd(d,m)
        D=d//g
        n=m//g
        if gcd(g,D*n)!=1 or gcd(D,n)!=1:
            raise AssertionError(('g split',d,m,g,D,n))
        for A in range(1,22):
            for v in range(1,22):
                if not sqfree(v):
                    continue
                q=A*v
                for k in (1,2,3,5):
                    N=d*k+q*m
                    # First normalization.
                    F=gcd(D,A)
                    if (N//g)%F:
                        raise AssertionError(('F target divisibility',d,m,A,v,k,N,F))
                    D1=D//F
                    A1=A//F
                    M1=N//(g*F)
                    if gcd(D1,A1)!=1:
                        raise AssertionError(('D1 A1',D1,A1))
                    H=gcd(D1,M1)
                    if v%H:
                        raise AssertionError(('H not forced into v',d,m,A,v,k,N,H))
                    E=D1//H
                    M2=M1//H
                    w=v//H
                    if gcd(E,M2)!=1:
                        raise AssertionError(('E M2',E,M2))
                    if gcd(E,A1)!=1:
                        raise AssertionError(('E A1',E,A1))
                    if gcd(E,n)!=1:
                        raise AssertionError(('E n',E,n))
                    if gcd(E,w)!=1:
                        raise AssertionError(('E w',E,w))

                    # Second normalization for the actual Route127 modulus.
                    C=gcd(g,A1)
                    L=g//C
                    J=gcd(L,w)
                    G=L//J
                    if w%J:
                        raise AssertionError
                    u=w//J
                    if gcd(G,u)!=1:
                        raise AssertionError(('G u',G,u))
                    if gcd(E,J)!=1:
                        raise AssertionError(('E J',E,J))

                    # Exact normalized equation and physical identities.
                    if E*k + A1*J*u*n != M2:
                        raise AssertionError(('eq',d,m,A,v,k,N,E,A1,J,u,n,M2))
                    if d//gcd(d,q) != G*E:
                        raise AssertionError(('actual modulus',d,q,d//gcd(d,q),G,E))
                    if q != A*H*J*u:
                        raise AssertionError(('q anatomy',q,A,H,J,u))
                    # The n progression is reduced modulo E.
                    if E>1:
                        coeff=(A1*J*u)%E
                        rhs=M2%E
                        if gcd(coeff,E)!=1 or gcd(rhs,E)!=1:
                            raise AssertionError(('reduced residue',coeff,rhs,E))
                        inv=pow(coeff,-1,E)
                        if n%E != (rhs*inv)%E:
                            raise AssertionError(('residue',n,E,rhs,coeff))

                    # Sign collapse on nonzero Möbius support.
                    lhs=mobius(d)*mobius(m)*mobius(v)
                    rhs_sign=mobius(F)*mobius(E)*mobius(J)*mobius(u)*mobius(n)
                    if lhs!=rhs_sign:
                        raise AssertionError(('sign',d,m,v,F,E,J,u,n,lhs,rhs_sign))
                    checked+=1

print('normalization tuples checked:',checked)
print('all exact normalization/sign/residue checks passed')
