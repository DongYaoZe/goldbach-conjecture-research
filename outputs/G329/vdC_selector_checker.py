from math import prod


def primes_upto(n):
    ps=[]
    for x in range(2,n+1):
        if all(x%p for p in ps if p*p<=x):
            ps.append(x)
    return ps


def factor(n):
    out=[]
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p; e+=1
            out.append((p,e))
        p+=1
    if x>1: out.append((x,1))
    return out


def mu(n):
    f=factor(n)
    if any(e>1 for _,e in f): return 0
    return -1 if len(f)%2 else 1


def pplus(n):
    if n==1: return 1
    return factor(n)[-1][0]


def divisors(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return ds


def s_R(n,R):
    return prod([p for p,e in factor(n) if p<=R], start=1)


def c_R(q,R):
    if q==1:
        return 1
    if pplus(q)>R:
        return 0
    return sum(mu(s) for s in divisors(q) if s<=R)


def nu_direct(n,R):
    return mu(n) if s_R(n,R)<=R else 0


def nu_conv(n,R):
    return sum(c_R(q,R)*mu(n//q) for q in divisors(n))


def check(R=5,N=31,H=7):
    M=N-2
    # exact selector convolution
    for n in range(1,M+1):
        assert nu_direct(n,R)==nu_conv(n,R), (n,nu_direct(n,R),nu_conv(n,R))

    # arbitrary integer prime-side weights: the vdC/TT* algebra is weight-independent.
    W={n:(3*n*n+2*n+7)%17-8 for n in range(2,N)}
    a={y:nu_conv(y,R)*W[N-y] for y in range(1,M+1)}
    S=sum(a.values())
    C=[]
    for h in range(H):
        C_h=sum(a[y]*a[y+h] for y in range(1,M-h+1))
        C.append(C_h)

        # Signed q,r expansion with rn-qm=h.
        qr=0
        for y in range(1,M-h+1):
            left=sum(c_R(q,R)*mu(y//q) for q in divisors(y))
            z=y+h
            right=sum(c_R(r,R)*mu(z//r) for r in divisors(z))
            qr += left*right*W[N-y]*W[N-z]
        assert qr==C_h,(h,qr,C_h)

    # Exact zero-extension Fejer energy identity.
    def aval(j): return a.get(j,0)
    energy=0
    for t in range(1,M+H): # 1,...,M+H-1
        b=sum(aval(t-j) for j in range(H))
        energy += b*b
    corr_energy=H*C[0]+2*sum((H-h)*C[h] for h in range(1,H))
    assert energy==corr_energy,(energy,corr_energy)
    assert H*H*S*S <= (M+H-1)*energy
    return {
        'R':R,'N':N,'M':M,'H':H,'S':S,'C':C,
        'energy':energy,'corr_energy':corr_energy,
        'cauchy_lhs':H*H*S*S,'cauchy_rhs':(M+H-1)*energy,
    }

if __name__=='__main__':
    for args in [(3,23,5),(5,31,7),(7,41,9)]:
        print(check(*args))
    print('ALL EXACT CHECKS PASS')
