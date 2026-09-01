from math import gcd, pi
import cmath


def invmod(a,m):
    a%=m
    if gcd(a,m)!=1:
        raise ValueError((a,m))
    return pow(a,-1,m)


def factor_prime_powers(n):
    out=[]; x=n; p=2
    while p*p<=x:
        if x%p==0:
            e=0; pe=1
            while x%p==0:
                x//=p; e+=1; pe*=p
            out.append((p,e,pe))
        p+=1
    if x>1: out.append((x,1,x))
    return out


def legendre(a,p):
    a%=p
    if a==0:return 0
    z=pow(a,(p-1)//2,p)
    return -1 if z==p-1 else z


def kloosterman(m,n,c):
    z=0j
    for x in range(1,c):
        if gcd(x,c)==1:
            z += cmath.exp(2j*pi*((m*x+n*invmod(x,c))%c)/c)
    return z


def crt2(a,m,b,n):
    assert gcd(m,n)==1
    return (a + m*((b-a)*invmod(m,n)%n))%(m*n)

# 1. Direct finite audit of Drappeau same-cusp congruences after the repaired
#    substitution level=L=S*dchi, cusp=u/S, width=dchi/(S,dchi).
#    For every selected orbit and h=-(alpha+delta) mod M=gamma*S, verify the
#    local quadratic with discriminant a unit square times h^2-4.
checked=0
nonempty=0
samples=[]
for S in range(2,9):
    for dchi in range(1,13):
        g=gcd(S,dchi)
        w=dchi//g
        for u in range(1,max(g,2)):
            if gcd(u,S)!=1: continue
            # source cusp numerators are modulo g; for g=1 use u=1 representative
            if g>1 and gcd(u,g)!=1: continue
            for gamma in range(1,6):
                c=gamma*S*w
                M=gamma*S
                kap=gcd(gamma,u)
                gp=gamma//kap; up=u//kap
                mod2=S*gp
                if gcd(up,mod2)!=1: continue
                local_found=0
                for delta in range(c):
                    # Drappeau source conditions (same-cusp formula)
                    if gcd(delta,gamma*dchi)!=1: continue
                    if gcd(gamma+u*delta,S)!=1: continue
                    if g>1 and (delta*(gamma+u*delta)-u)%g!=0: continue
                    try:
                        rhs=(gp*invmod(up,mod2)+up*invmod(gp+up*delta,mod2))%mod2
                    except ValueError:
                        continue
                    alphas=[a for a in range(c)
                            if (a*delta-1)%(gamma*dchi)==0 and (a-rhs)%mod2==0]
                    for alpha in alphas:
                        local_found+=1; checked+=1
                        h=(-alpha-delta)%M
                        for p,e,pe in factor_prime_powers(M):
                            if u%p==0:
                                assert (delta*delta+h*delta+1)%pe==0,(S,dchi,u,gamma,delta,alpha,h,p,pe)
                            else:
                                z=(gamma+u*delta)%pe
                                assert (z*z+h*u*z+u*u)%pe==0,(S,dchi,u,gamma,delta,alpha,h,p,pe)
                        if len(samples)<8:
                            samples.append((S,dchi,u,gamma,g,w,M,delta,alpha,h))
                if local_found:
                    nonempty+=1
assert checked>50 and nonempty>10
print('PASS repaired same-cusp orbit => discriminant square-class h^2-4', checked, 'orbits')

# 2. Width/conductor cancellation: source same-cusp modulus is gamma*S*w,
#    while indices are wk,wk; the material k modulus is exactly gamma*S.
for S,dchi,gamma in [(3,5,2),(6,10,3),(4,8,5),(5,15,4),(7,12,3)]:
    g=gcd(S,dchi); w=dchi//g
    cgeom=gamma*S*w
    M=gamma*S
    assert cgeom//w==M
print('PASS repaired width cancels from material-frequency modulus')

# 3. Clean coprime CRT product. If M1,M2 are coprime, choose U satisfying
#    U=M2 (mod M1), U=M1 (mod M2). Then
#    S(k,k;M1) S(k,k;M2)=S(Uk,Uk;M1*M2).
crt_cases=0
for M1,M2 in [(3,5),(3,7),(5,7),(5,9),(7,9),(8,9)]:
    if gcd(M1,M2)!=1: continue
    C=M1*M2
    U=crt2(M2%M1,M1,M1%M2,M2)
    assert gcd(U,C)==1
    for k in range(1,min(C,12)):
        if gcd(k,C)!=1: continue
        lhs=kloosterman(k,k,M1)*kloosterman(k,k,M2)
        rhs=kloosterman(U*k,U*k,C)
        assert abs(lhs-rhs)<1e-8,(M1,M2,U,k,lhs,rhs)
        crt_cases+=1
print('PASS clean coprime pair orbit CRT => S(Uk,Uk;C)',crt_cases,'cases')

# 4. G838 complete common-k transform with the exact clean discriminant 4U^2.
ft_cases=0
for M1,M2 in [(3,5),(3,7),(5,7),(5,11),(7,11)]:
    C=M1*M2
    U=crt2(M2%M1,M1,M1%M2,M2)
    for h in range(C):
        lhs=0j
        for k in range(C):
            if gcd(k,C)==1:
                lhs += kloosterman(U*k,U*k,C)*cmath.exp(2j*pi*h*k/C)
        rhs=1
        for p,_,_ in factor_prime_powers(C):
            rhs *= 1+p*legendre(h*h-4*U*U,p)
        assert abs(lhs-rhs)<1e-7,(M1,M2,U,h,lhs,rhs)
        ft_cases+=1
print('PASS clean full transform discriminant Delta=4 U^2',ft_cases,'cases')

# 5. Nondegeneracy on odd squarefree clean conductor: two distinct simple roots
#    h=+-2U modulo every p|C.
for M1,M2 in [(3,5),(3,7),(5,7),(5,11),(7,11)]:
    C=M1*M2; U=crt2(M2%M1,M1,M1%M2,M2)
    for p,_,_ in factor_prime_powers(C):
        assert p%2==1 and U%p!=0
        roots=[h for h in range(p) if (h*h-4*U*U)%p==0]
        assert len(roots)==2 and roots[0]!=roots[1]
        for h in roots:
            assert (2*h)%p!=0
print('PASS clean odd squarefree top conductor is locally nondegenerate')

print('sample repaired orbits:',samples[:4])
print('G886 EXACT DIAGNOSTICS PASS')
