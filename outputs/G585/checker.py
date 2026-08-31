from __future__ import annotations

import cmath
import math
from fractions import Fraction
from itertools import combinations


def factor(n: int):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:
                n//=p;e+=1
            out.append((p,e))
        p += 1 if p==2 else 2
    if n>1: out.append((n,1))
    return out


def is_squarefree(n:int)->bool:
    return all(e==1 for _,e in factor(n))


def divisors(n:int):
    ds=[1]
    for p,e in factor(n):
        old=list(ds)
        ds=[]
        for a in old:
            for j in range(e+1):
                ds.append(a*p**j)
    return sorted(ds)


def phi(n:int)->int:
    x=n
    for p,_ in factor(n):
        x=x//p*(p-1)
    return x


def phi_star_squarefree(n:int)->int:
    # number of primitive Dirichlet characters for squarefree n
    if n==1: return 1
    if not is_squarefree(n): raise ValueError(n)
    z=1
    for p,_ in factor(n):
        z*=p-2
    return z


def mu_squarefree(n:int)->int:
    if not is_squarefree(n): return 0
    return -1 if len(factor(n))%2 else 1


def primitive_root_prime(p:int)->int:
    fac=[r for r,_ in factor(p-1)]
    for cand in range(2,p):
        if all(pow(cand,(p-1)//r,p)!=1 for r in fac):
            return cand
    raise RuntimeError(p)


def primitive_chars_squarefree(d:int):
    # Return callables for all primitive characters modulo odd squarefree d.
    # For squarefree d, primitiveness means every local prime component is nonprincipal.
    if d==1:
        return [lambda n: 1+0j]
    if not is_squarefree(d) or d%2==0:
        return []
    local=[]
    for p,_ in factor(d):
        g=primitive_root_prime(p)
        logs={}
        x=1
        for t in range(p-1):
            logs[x]=t
            x=x*g%p
        local.append((p,logs,list(range(1,p-1))))
    chars=[]
    def rec(i, chosen):
        if i==len(local):
            def psi(n, chosen=tuple(chosen)):
                if math.gcd(n,d)!=1: return 0j
                z=1+0j
                for (p,logs,_),m in zip(local,chosen):
                    z*=cmath.exp(2j*math.pi*m*logs[n%p]/(p-1))
                return z
            chars.append(psi); return
        for m in local[i][2]:
            rec(i+1,chosen+[m])
    rec(0,[])
    return chars


def ramanujan_sum(S:int,ell:int)->complex:
    return sum(cmath.exp(2j*math.pi*ell*x/S) for x in range(S) if math.gcd(x,S)==1)


def check_conductor_fourier_formula():
    # Directly verify the pre-Cauchy induced-character Fourier coefficient
    # for odd squarefree q, with DFT sign e_q(-ell*x).
    maxerr=0.0; cases=0
    for q in [15,21,33,35,55,65,77]:
        for d in divisors(q):
            if d%2==0: continue
            psis=primitive_chars_squarefree(d)
            if len(psis)!=phi_star_squarefree(d):
                raise AssertionError((d,len(psis),phi_star_squarefree(d)))
            S=q//d
            for N in range(1,min(q,8)):
                if math.gcd(N,q)!=1: continue
                for u in range(1,min(q,9)):
                    if math.gcd(u,q)!=1: continue
                    F=[]
                    for x in range(q):
                        total=0j
                        for psi in psis:
                            def chi(n):
                                if math.gcd(n,S)!=1: return 0j
                                return psi(n)
                            tau=sum(chi(y)*cmath.exp(2j*math.pi*y/q) for y in range(q))
                            total += tau*chi(N*x).conjugate()*chi(u)
                        F.append(mu_squarefree(q)*total/phi(q))
                    for ell in range(q):
                        lhs=sum(F[x]*cmath.exp(-2j*math.pi*ell*x/q) for x in range(q))
                        C=(u*ell*pow(N,-1,d))%d if d>1 else 0
                        Pi=sum(psi(C) for psi in psis) if d>1 else 1+0j
                        rhs=mu_squarefree(d)*d*ramanujan_sum(S,ell)*Pi/phi(q)
                        err=abs(lhs-rhs)
                        maxerr=max(maxerr,err); cases+=1
                        assert err<2e-9,(q,d,N,u,ell,lhs,rhs,err)
    print('PASS exact induced-conductor Fourier coefficient; cases',cases,'maxerr',maxerr)


def check_partition():
    tested=0
    for q in range(3,250):
        if not is_squarefree(q):
            continue
        lhs=sum(d*phi_star_squarefree(d) for d in divisors(q))
        rhs=phi(q)**2
        assert lhs==rhs,(q,lhs,rhs)
        for d in divisors(q):
            S=q//d
            w=Fraction(d*phi_star_squarefree(d),phi(q)**2)
            envelope=Fraction(1,phi(S)**2)
            assert w<=envelope,(q,d,w,envelope)
        tested+=1
    print('PASS squarefree top-face conductor partition + S^-2 envelope;',tested,'moduli')


def primitive_prime_reassembly(p:int,A:int,B:int):
    # enumerate multiplicative characters using a primitive root and verify
    # mu(p)/(p-1) * sum_{chi != 1} tau(chi) conj chi(A) chi(B)
    # = -e_p(A/B)-1/(p-1).
    assert all(A%p and B%p for _ in [0])
    # primitive root
    fac=[r for r,_ in factor(p-1)]
    g=None
    for cand in range(2,p):
        if all(pow(cand,(p-1)//r,p)!=1 for r in fac):
            g=cand;break
    assert g is not None
    logs={1:0}
    x=1
    for t in range(p-1):
        logs[x]=t
        x=x*g%p
    total=0j
    for m in range(1,p-1): # nonprincipal; all primitive for prime p
        def chi(x):
            if x%p==0:return 0j
            return cmath.exp(2j*math.pi*m*logs[x%p]/(p-1))
        tau=sum(chi(x)*cmath.exp(2j*math.pi*x/p) for x in range(1,p))
        total += tau*chi(A).conjugate()*chi(B)
    lhs=-total/(p-1)
    invB=pow(B,-1,p)
    rhs=-cmath.exp(2j*math.pi*((A*invB)%p)/p)-1/(p-1)
    return abs(lhs-rhs)


def check_prime_reassembly():
    errs=[]
    for p in [5,7,11,13,17,19,23,29,31]:
        for A in range(1,min(p,7)):
            for B in range(1,min(p,8)):
                errs.append(primitive_prime_reassembly(p,A,B))
    assert max(errs)<1e-10,max(errs)
    print('PASS prime full-conductor primitive Gauss reassembly; maxerr',max(errs))


def check_top_face_unit_and_no_repeat():
    # Exact implications used by G585, tested on many finite squarefree examples.
    checked_units=0
    for q in range(15,160):
        if not is_squarefree(q): continue
        for N in range(2,60):
            if math.gcd(N,q)!=1: continue
            for u in range(1,min(q,30)):
                if math.gcd(u,q)!=1: continue
                ell=(N*pow(u,-1,q))%q
                if ell==0: ell=q
                assert (u*ell-N)%q==0
                assert math.gcd(ell,q)==1
                for t2 in range(1,min(q,12)):
                    if math.gcd(t2,q)!=1: continue
                    a=ell*t2
                    assert math.gcd(a,q)==1
                    checked_units+=1
    assert checked_units>1000

    # Abstract affine no-repeat lemma: q_j=q0+a0*j, gcd(a0,d)=1,
    # d>J. A fixed d cannot divide two distinct q_j in a J-window.
    checked=0
    for a0 in range(2,30):
        for d in range(31,90):
            if math.gcd(a0,d)!=1: continue
            J=min(20,d-1)
            for q0 in range(1,d):
                hits=[j for j in range(J) if (q0+a0*j)%d==0]
                assert len(hits)<=1,(a0,d,J,q0,hits)
                checked+=1
    print('PASS top-face (a,q)=1 and near-full conductor no-repeat;',checked_units,checked)


def check_k_invariance_and_determinants():
    cases=0
    # Build exact determinant grids from N,a,c,q0 where q0*c == -N mod a.
    for N in [101,143,221,299]:
        for a in range(3,18):
            for c in range(1,a):
                if math.gcd(a,c)!=1: continue
                # q0 c == -N mod a
                q0=(-N*pow(c,-1,a))%a
                if q0==0: q0=a
                if (N+q0*c)%a: continue
                B0=(N+q0*c)//a
                for j in range(1,5):
                    qj=q0+a*j
                    Bj=B0+c*j
                    for k in range(1,5):
                        r=c+a*k
                        b=Bj+qj*k
                        assert a*b-qj*r==N
                        for d in divisors(qj):
                            if d>1:
                                assert (b-Bj)%d==0
                    # character/mask invariance is congruence invariance modulo every d|qj.
                    for d in divisors(qj):
                        if d<=1: continue
                        residues={(Bj+qj*k)%d for k in range(1,5)}
                        assert len(residues)==1
                    cases+=1
                # four-corner determinant
                for j1,j2 in combinations(range(1,5),2):
                    q1=q0+a*j1; q2=q0+a*j2
                    for k1,k2 in combinations(range(1,5),2):
                        def b(j,k):
                            q=q0+a*j
                            B=B0+c*j
                            return B+q*k
                        h=j1-j2; ell=k1-k2
                        assert b(j1,k1)*b(j2,k2)-b(j1,k2)*b(j2,k1)==N*h*ell
    print('PASS k-invariance modulo every conductor divisor + determinant identities;',cases,'rows')


def check_scale_separation():
    # In strict M1, K <= N^(1/12+o(1)); for S,e=K^o,
    # d~Q/S dominates the gcd-fiber j-length K e by N^(5/12-o(1)).
    # Exact exponent ledger with temporary fixed o-margins s,e <= eps*kappa.
    for eps in [Fraction(1,100),Fraction(1,50),Fraction(1,20)]:
        kappa=Fraction(1,12)
        d_exp=Fraction(1,2)-eps*kappa
        J_exp=kappa+eps*kappa
        margin=d_exp-J_exp
        assert margin>Fraction(2,5),margin
    print('PASS near-full d >> K e exponent ledger; limiting margin 5/12')


def check_triple_envelope():
    # Relative exponent in K for R=Q K^-sigma, S=K^rho, e=K^eta.
    samples=[
        (Fraction(1,10),0,0),
        (0,Fraction(1,20),0),
        (0,0,Fraction(1,30)),
        (Fraction(1,100),Fraction(1,100),Fraction(1,100)),
    ]
    for sigma,rho,eta in samples:
        saving=sigma+2*rho+eta
        assert saving>0
    print('PASS triple top-face envelope exponent: sigma + 2 rho + eta')


if __name__=='__main__':
    check_conductor_fourier_formula()
    check_partition()
    check_prime_reassembly()
    check_top_face_unit_and_no_repeat()
    check_k_invariance_and_determinants()
    check_scale_separation()
    check_triple_envelope()
    print('ALL G585 CHECKS PASS')
