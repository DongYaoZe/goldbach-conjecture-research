import cmath
import math
from collections import defaultdict


def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        ok=True
        for p in range(2,int(x**0.5)+1):
            if x%p==0:
                ok=False
                break
        if ok: out.append(x)
    return out


def factor(n):
    f=[]
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            f.append(p)
            while x%p==0: x//=p
        p+=1
    if x>1:f.append(x)
    return f


def primitive_root(q):
    fs=factor(q-1)
    for g in range(2,q):
        if all(pow(g,(q-1)//p,q)!=1 for p in fs):
            return g
    raise RuntimeError


def chars_prime(q):
    g=primitive_root(q)
    elog={1:0}
    x=1
    for e in range(q-1):
        elog[x]=e
        x=(x*g)%q
    chars=[]
    for j in range(q-1):
        vals={0:0j}
        for r,e in elog.items():
            vals[r]=cmath.exp(2j*math.pi*j*e/(q-1))
        chars.append(vals)
    return chars


def close(a,b,tol=1e-8):
    return abs(a-b)<=tol*max(1.0,abs(a),abs(b))

checks=0
maxerr=0.0
for q in [47,59,71,83]:
    ps=[p for p in primes_upto(q-1) if q//5 < p < q//2]
    if len(ps)<3:
        continue
    # deterministic complex weights; both prime vectors retained jointly
    b1={p:(1+0.07*(p%5))*cmath.exp(0.13j*p) for p in ps}
    b2={p:(0.8+0.05*(p%7))*cmath.exp(-0.09j*p) for p in ps}
    chars=chars_prime(q)
    phi=q-1

    def P(b,chi):
        return sum(b[p]*chi[p%q] for p in ps)

    P1=[P(b1,ch) for ch in chars]
    P2=[P(b2,ch) for ch in chars]

    # nonprincipal mixed character moment
    vchar=sum(abs(P1[j]*P2[j])**2 for j in range(1,phi))/phi

    # centered residue convolution variance
    F=defaultdict(complex)
    for p1 in ps:
        for p2 in ps:
            F[(p1*p2)%q]+=b1[p1]*b2[p2]
    T=sum(b1.values())*sum(b2.values())
    vres=sum(abs(F[r]-T/phi)**2 for r in range(1,q))
    maxerr=max(maxerr,abs(vchar-vres))
    assert close(vchar,vres)
    checks+=1

    # all-character energy
    mall=sum(abs(P1[j]*P2[j])**2 for j in range(phi))/phi
    econg=0j
    eshift=defaultdict(complex)
    e0_direct=0j
    for p1 in ps:
        for p2 in ps:
            A=b1[p1]*b2[p2]
            for r1 in ps:
                for r2 in ps:
                    B=b1[r1]*b2[r2]
                    w=A*B.conjugate()
                    if (p1*p2-r1*r2)%q==0:
                        econg+=w
                        k=(p1*p2-r1*r2)//q
                        eshift[k]+=w
    assert close(mall,econg)
    assert close(mall,sum(eshift.values()))
    assert close(vchar,mall-abs(T)**2/phi)
    checks+=3

    # exact self second moment and Cauchy lower floor
    for b in [b1,b2]:
        PB=[P(b,ch) for ch in chars]
        T0=sum(b.values())
        s2=sum(abs(PB[j])**2 for j in range(1,phi))/phi
        rhs2=sum(abs(z)**2 for z in b.values())-abs(T0)**2/phi
        assert close(s2,rhs2)
        m4=sum(abs(PB[j])**4 for j in range(1,phi))/phi
        floor=phi/(phi-1)*s2*s2
        assert m4+1e-9>=floor
        checks+=2

    # zero-shift equality = direct plus swapped minus duplicated p=p diagonal
    e0=sum(w for k,w in eshift.items() if k==0)
    direct=sum(abs(b1[p]*b2[r])**2 for p in ps for r in ps)
    swapped=sum(
        b1[p]*b2[r]*(b1[r]*b2[p]).conjugate()
        for p in ps for r in ps if p!=r
    )
    e0_formula=direct+swapped
    assert close(e0,e0_formula)
    checks+=1

print('ALL G878 FINITE IDENTITIES PASSED')
print('checks', checks)
print('max_abs_identity_error', f'{maxerr:.3e}')
