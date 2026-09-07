from math import gcd


def mobius(n):
    if n <= 0:
        return 0
    m=n
    p=2
    omega=0
    while p*p<=m:
        if m%p==0:
            m//=p
            omega+=1
            if m%p==0:
                return 0
            while m%p==0:
                m//=p
        p += 1 if p==2 else 2
    if m>1:
        omega+=1
    return -1 if omega%2 else 1


def liouville(n):
    if n <= 0:
        raise ValueError(n)
    m=n
    p=2
    Omega=0
    while p*p<=m:
        while m%p==0:
            m//=p
            Omega+=1
        p += 1 if p==2 else 2
    if m>1:
        Omega+=1
    return -1 if Omega%2 else 1


def R(c,x):
    assert 0 < x < 2*c
    return liouville(x)*liouville(2*c-x)

states=[]
for c in range(10,251):
    for a in range(1,13):
        if gcd(a,c)!=1:
            continue
        for k in range(1,21):
            if gcd(a,k)!=1 or gcd(k,c)!=1:
                continue
            for E in range(1,(c-1)//k+1):
                rem=c-k*E
                if rem<=0 or rem%a:
                    continue
                n=rem//a
                if mobius(E)==0 or mobius(n)==0:
                    continue
                if gcd(a,E)!=1 or gcd(E,c)!=1 or gcd(n,c)!=1:
                    continue
                # exact q=1 physical core conditions used by the checker
                states.append((a,k,c,E,n))

assert states
for a,k,c,E,n in states:
    assert gcd(E,n)==1
    lhs=mobius(E)*mobius(n)
    x=2*a*n
    assert lhs == liouville(a*k)*R(c,x)
    # The apparent outer lambda(k) in the reflected form is not a third sign:
    # it cancels the k already inside the reflected endpoint.
    assert liouville(a)*liouville(k)*R(c,2*k*E) == lhs
    assert lhs == mobius(E*n)
    z=k*E-a*n
    num=c*c-z*z
    assert num==4*a*k*E*n and num%(4*a*k)==0
    assert mobius(num//(4*a*k))==lhs
    # Q(t)=E_t n_t is a reducible quadratic whose discriminant is exactly c^2.
    # Using this point as t=0, its coefficients are A=-ak, B=a*n-k*E, C=E*n.
    A=-a*k; B=a*n-k*E; C=E*n
    assert B*B-4*A*C == c*c
    # reflection is even, not sign-reversing
    assert R(c,x)==R(c,2*c-x)
    # reflected point lies again on the n-side lattice 2a Z iff a | kE;
    # under gcd(a,kE)=1 this happens exactly when a=1.
    assert (((k*E)%a==0) == (a==1))

# Pair/determinant check on every pair on the same affine fibre.
byfiber={}
for st in states:
    a,k,c,E,n=st
    byfiber.setdefault((a,k,c),[]).append((E,n))
pairs=0
for (a,k,c), pts in byfiber.items():
    pts=sorted(set(pts))
    for i in range(len(pts)):
        E,n=pts[i]
        for j in range(i+1,len(pts)):
            Ep,np=pts[j]
            dE=Ep-E
            if dE%a:
                continue
            r=dE//a
            assert np-n == -k*r
            assert E*np-Ep*n == -c*r
            x=2*a*n
            xp=2*a*np
            assert xp==x-2*a*k*r
            lhs=mobius(E)*mobius(Ep)*mobius(n)*mobius(np)
            assert lhs==R(c,x)*R(c,xp)
            pairs+=1

# Generic Hermitian/endpoint-swap diagnostic for a Gram kernel.
# It checks the algebraic fact used in the obstruction: G(u,t)=conj(G(t,u)),
# so orientation reversal symmetrizes to 2 Re(G), not to an antisymmetric sign.
vec=[1+2j, -2+0.5j, 0.25-1.5j, 3-0.75j]
G=[[vec[i]*vec[j].conjugate() for j in range(len(vec))] for i in range(len(vec))]
for i in range(len(vec)):
    for j in range(len(vec)):
        assert abs(G[j][i]-G[i][j].conjugate())<1e-12
        if i!=j:
            assert abs((G[i][j]+G[j][i])-2*G[i][j].real)<1e-12
# PSD check for one deterministic real coefficient vector.
a=[1,-1,1,-1]
quad=sum(a[i]*a[j]*G[i][j] for i in range(4) for j in range(4))
assert abs(quad.imag)<1e-12 and quad.real>=-1e-12

print(f'PASS q=1 one-copy reflection identities states={len(states)}')
print(f'PASS q=1 pair/determinant identities pairs={pairs}')
print('PASS reducible quadratic Mobius form has exact discriminant c^2')
print('PASS apparent outer lambda(k) is algebraically gauge, not a third sign')
print('PASS reflection involution is even; same n-side lattice iff a=1 on legal core')
print('PASS Gram endpoint-swap is Hermitian, not antisymmetric')
print('G1003_CHECKER=PASS')
