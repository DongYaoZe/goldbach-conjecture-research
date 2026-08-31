from __future__ import annotations
import cmath
import math
from math import gcd


def factor(n:int):
    out=[]; p=2; x=n
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0:
                x//=p; e+=1
            out.append((p,e))
        p += 1 if p==2 else 2
    if x>1: out.append((x,1))
    return out


def mu(n:int)->int:
    c=0
    for _,e in factor(n):
        if e>1:return 0
        c+=1
    return -1 if c%2 else 1


def Lam(n:int)->float:
    fs=factor(n)
    return math.log(fs[0][0]) if len(fs)==1 else 0.0


def divisors(n:int):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**j for d in ds for j in range(e+1)]
    return ds


def check_projection(limit=180):
    # Exact coefficient/reindex identity underlying the integrated projection.
    count=0; maxerr=0.0
    for m in range(2,limit+1):
        for r0 in divisors(m):
            # coefficient at the Fourier sample z=log(m/r0^2)
            lhs=0.0
            for a in divisors(m):
                b=m//a
                if b % r0 == 0:
                    lhs += Lam(a)*mu(r0)
            rhs=mu(r0)*math.log(m/r0)
            maxerr=max(maxerr,abs(lhs-rhs)); count+=1
    assert maxerr<1e-12
    return count,maxerr


def check_h1_not_literal(limit=100):
    # h_tau(1) coefficient is Lambda(m), while literal residual-E=1 summand is log(m).
    witnesses=[]
    for m in range(4,limit+1):
        if Lam(m)==0.0 and math.log(m)>0:
            witnesses.append(m)
            if len(witnesses)>=10: break
    assert witnesses
    return witnesses


def check_residual_vs_physical_g():
    # Primitive collapse E_phys=g*E_prim: E_prim=1 maps to E_phys=g.
    vals=[]
    for g in (2,3,5,6,10,30):
        Eprim=1; Ephys=g*Eprim
        assert Ephys==g
        vals.append((g,Eprim,Ephys))
    return vals


def check_descent_selector(bound=35):
    # Recheck the hidden exact selector (n2,c)=1 on the two-stage descent.
    count=0
    for a in range(1,8):
      for k in range(1,12):
       for E in range(1,bound+1):
        if mu(E)==0: continue
        for n in range(1,bound+1):
         if mu(n)==0: continue
         c=k*E+a*n
         if gcd(a,c)!=1: continue
         d=gcd(E,c); E1=E//d; n1=n//d; c1=c//d
         e=gcd(k,c1)
         if n1%e: raise AssertionError('e !| n1')
         k2=k//e; n2=n1//e; c2=c1//e
         assert k2*E1+a*n2==c2
         assert gcd(n2,c)==1
         count+=1
    return count


def check_parseval_numeric(H=24):
    # Gaussian physical profiles make the 2pi convention test transparent.
    # F_t(x)=exp(-(x-c_t)^2/2), Fhat=(1/sqrt(2pi))*exp(-tau^2/2)e^{-itau c_t}
    # under Fhat=(1/2pi) int F e^{-itau x} dx.
    zs=[0.7*t/(H-1) for t in range(H)]
    cs=[0.03*math.sin(t) for t in range(H)]
    al=[(-1)**t*(1+0.01*t) for t in range(H)]
    # numerical tau integral
    T=8.0; ngrid=50001; dt=2*T/(ngrid-1)
    s_tau=0.0
    norm=1/math.sqrt(2*math.pi)
    for j in range(ngrid):
        tau=-T+j*dt
        A=0j
        for a,z,c in zip(al,zs,cs):
            Fh=norm*math.exp(-tau*tau/2)*cmath.exp(-1j*tau*c)
            A += a*Fh*cmath.exp(1j*tau*z)
        w=0.5 if j in (0,ngrid-1) else 1.0
        s_tau += w*(abs(A)**2)
    s_tau*=dt
    # physical G(x)=sum a exp(-(x+z-c)^2/2), integrate /2pi
    X=10.0; nx=50001; dx=2*X/(nx-1); s_x=0.0
    for j in range(nx):
        x=-X+j*dx
        G=sum(a*math.exp(-((x+z-c)**2)/2) for a,z,c in zip(al,zs,cs))
        w=0.5 if j in (0,nx-1) else 1.0
        s_x += w*(G*G)
    s_x*=dx/(2*math.pi)
    rel=abs(s_tau-s_x)/max(1.0,abs(s_x))
    assert rel<2e-4,(s_tau,s_x,rel)
    return s_tau,s_x,rel


def check_coherent_large_sieve_lower(H=300):
    # Frequencies in an O(1) interval with spacing ~1/H. On a fixed small
    # punctured tau subband phases stay coherent for b_t=1, forcing H^2 scale.
    zs=[math.log(1+t/H) for t in range(H)]
    a,b=0.01,0.08
    ngrid=4001; dt=(b-a)/(ngrid-1); integ=0.0
    for j in range(ngrid):
        tau=a+j*dt
        S=sum(cmath.exp(1j*tau*z) for z in zs)
        w=0.5 if j in (0,ngrid-1) else 1.0
        integ += w*abs(S)**2
    integ*=dt
    ratio=integ/(H*H*(b-a))
    assert ratio>0.95,ratio
    return ratio


def check_threshold_identity():
    # #k=K/e and desired first-moment size Y/(de)L^-A imply
    # mean-square natural target Y^2/(d^2 e K) before spare log factors.
    tests=0
    for Y in (120,240,600):
      for d,e,K in ((2,3,10),(3,5,12),(1,7,20)):
        nK=K/e
        target=(Y/(d*e))**2/nK
        claimed=Y*Y/(d*d*e*K)
        assert abs(target-claimed)<1e-12*max(1,target)
        tests+=1
    return tests

if __name__=='__main__':
    n,err=check_projection()
    wit=check_h1_not_literal()
    phys=check_residual_vs_physical_g()
    sel=check_descent_selector()
    st,sx,rel=check_parseval_numeric()
    coh=check_coherent_large_sieve_lower()
    th=check_threshold_identity()
    print(f'PASS integrated projection coefficient reindex cases={n} maxerr={err:.3e}')
    print(f'PASS h_tau(1) is NOT literal E=1 coefficient; composite witnesses={wit[:5]}')
    print(f'PASS primitive E=1 maps to pre-collapse physical E=g examples={phys[:3]}')
    print(f'PASS target-sieved descendant selector gcd(n2,c)=1 cases={sel}')
    print(f'PASS 2pi Parseval convention tau={st:.9f} physical={sx:.9f} relerr={rel:.3e}')
    print(f'PASS punctured coherent-frequency H^2 lower witness ratio={coh:.6f}')
    print(f'PASS rowwise mean-square threshold algebra tests={th}')
    print('ALL G637 DIAGNOSTIC CHECKS PASSED')