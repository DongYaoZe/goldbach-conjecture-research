from fractions import Fraction


def prime_factors_squarefree(n):
    fs=[]
    d=2
    x=n
    while d*d<=x:
        if x%d==0:
            fs.append(d)
            x//=d
            if x%d==0:
                return None
        d += 1 if d==2 else 2
    if x>1:
        fs.append(x)
    return fs


def kappa_sq(n):
    fs=prime_factors_squarefree(n)
    if fs is None:
        raise ValueError('not squarefree')
    return (-2)**len(fs)


def selector_lambda(u,p,G):
    fs=prime_factors_squarefree(u)
    assert fs is not None and p in fs and u>1
    good=[s for s in fs if s in G]
    if good:
        return Fraction(1,len(good)) if p in G else Fraction(0,1)
    return Fraction(1,len(fs))


def omega_G(n,G):
    fs=prime_factors_squarefree(n)
    assert fs is not None
    return sum(s in G for s in fs)


def rank_q(A):
    A=[[Fraction(x) for x in row] for row in A]
    m=len(A); n=len(A[0]) if m else 0
    r=0
    for c in range(n):
        piv=next((i for i in range(r,m) if A[i][c]),None)
        if piv is None:
            continue
        A[r],A[piv]=A[piv],A[r]
        z=A[r][c]
        A[r]=[x/z for x in A[r]]
        for i in range(m):
            if i!=r and A[i][c]:
                z=A[i][c]
                A[i]=[A[i][j]-z*A[r][j] for j in range(n)]
        r+=1
        if r==m: break
    return r

# finite exact selector check
G={5,7,11,13,17}
checked=0
for u in range(2,5000):
    fs=prime_factors_squarefree(u)
    if fs is None:
        continue
    lam=[selector_lambda(u,p,G) for p in fs]
    assert sum(lam,Fraction(0,1))==1
    rhs=sum((-2)*selector_lambda(u,p,G)*kappa_sq(u//p) for p in fs)
    assert rhs==kappa_sq(u)
    good=[p for p in fs if p in G]
    if good:
        for p in good:
            r=u//p
            assert selector_lambda(u,p,G)==Fraction(1,1+omega_G(r,G))
        for p in fs:
            if p not in G:
                assert selector_lambda(u,p,G)==0
    else:
        for p in fs:
            r=u//p
            assert omega_G(r,G)==0
            assert selector_lambda(u,p,G)==Fraction(1,1+len(prime_factors_squarefree(r)))
    checked+=1
print('finite selector identities OK:',checked,'squarefree u')

# exact moving-threshold rank obstructions
p_largest=[7,13,19,29]
s_largest=[5,11,17,23]
A=[[int(s<p) for s in s_largest] for p in p_largest]
print('largest-prime moving-threshold matrix:',A,'rank',rank_q(A))
assert rank_q(A)==4

T=3
p_first=[5,11,17,23]
s_first=[7,13,19,29]
B=[[int(not (T<s<p)) for s in s_first] for p in p_first]
print('first-crossing moving-threshold matrix:',B,'rank',rank_q(B))
assert rank_q(B)==4

# exact interval arithmetic from Route149 / Route150
for beta in [Fraction(10,19),Fraction(13,24),Fraction(15,28)]:
    a=3*beta-Fraction(3,2)
    b=Fraction(3,2)-2*beta
    c=12*beta-6
    print('beta',beta,'a',a,'b',b,'c',c,'a+b',a+b,'2b-beta',2*b-beta)
    assert a+b==beta

assert 3*Fraction(10,19)-Fraction(3,2)==Fraction(3,38)
assert Fraction(3,2)-2*Fraction(10,19)==Fraction(17,38)
assert 3*Fraction(13,24)-Fraction(3,2)==Fraction(1,8)
assert Fraction(3,2)-2*Fraction(13,24)==Fraction(5,12)
assert Fraction(3,2)-2*Fraction(15,28)==12*Fraction(15,28)-6==Fraction(3,7)

# diagonal p|r: Q R exponent = 1/2+beta-tau; at the lowest integrated good threshold tau=a,
# this is 2-2 beta <1 for beta>1/2.
for beta in [Fraction(10,19),Fraction(15,28),Fraction(13,24)]:
    a=3*beta-Fraction(3,2)
    diag=Fraction(1,2)+beta-a
    print('beta',beta,'diag exponent at tau=a:',diag)
    assert diag<1

print('all exact checks passed')
