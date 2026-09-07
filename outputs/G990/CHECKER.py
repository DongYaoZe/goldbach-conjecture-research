import cmath
import math


def primes_upto(n):
    sieve=[True]*(n+1)
    sieve[0]=sieve[1]=False
    for p in range(2,int(n**0.5)+1):
        if sieve[p]:
            for k in range(p*p,n+1,p):
                sieve[k]=False
    return [p for p in range(2,n+1) if sieve[p]]


def e(z,d):
    return cmath.exp(2j*math.pi*(z%d)/d)


def close(a,b,tol=2e-8):
    return abs(a-b) <= tol*(1+abs(a)+abs(b))


def main():
    d=101
    P=16
    H=3
    ps=[p for p in primes_upto(2*P) if P <= p < 2*P and math.gcd(p,d)==1]
    hs=list(range(H,2*H))
    S=[pow(p,-1,d) for p in ps]
    n=len(S)

    # G867 hard-cell model: occupied frequencies u=h*inv(p1) are injective.
    cols=[]
    for ih,h in enumerate(hs):
        for ip,p in enumerate(ps):
            u=(h*pow(p,-1,d))%d
            # deterministic factorized coefficient a_h b_p
            ah=[1.0, -0.7+0.2j, 0.45-0.1j][ih]
            bp=[1.0+0.1j, -0.8, 0.55+0.3j, -0.35+0.15j, 0.2-0.25j][ip]
            cols.append((u,ah*bp))
    U=[u for u,c in cols]
    assert len(set(U))==len(U)
    m=len(U)

    E=sum(abs(c)**2 for u,c in cols)
    A=[]
    for x in range(d):
        A.append(sum(c*e(u*x,d) for u,c in cols))
    full=sum(abs(z)**2 for z in A)
    assert close(full,d*E)

    sample=set(S)
    M=sum(abs(A[x])**2 for x in S)
    D=sum(((1.0 if x in sample else 0.0)-n/d)*abs(A[x])**2 for x in range(d))
    assert close(M,n*E+D)

    # Exact difference spectrum and G933 covariance identity.
    C=[0j]*d
    for u,c in cols:
        for v,cv in cols:
            C[(u-v)%d] += c*cv.conjugate()
    mhat=[sum(e(k*x,d) for x in S) for k in range(d)]
    D2=sum(C[k]*mhat[k] for k in range(1,d))
    assert close(D,D2)
    assert close(sum(abs(z)**2 for z in mhat[1:]), d*n-n*n)

    # Finite Kloosterman completion of the centered sampling Fourier coefficients.
    B=[sum(e(-b*p,d) for p in ps) for b in range(d)]
    assert close(sum(abs(z)**2 for z in B),d*n)
    units=[y for y in range(1,d) if math.gcd(y,d)==1]
    max_kerr=0.0
    for k in range(1,d):
        rhs=0j
        for b in range(d):
            Skl=sum(e(k*pow(y,-1,d)+b*y,d) for y in units)
            rhs += Skl*B[b]
        rhs/=d
        max_kerr=max(max_kerr,abs(rhs-mhat[k]))
    assert max_kerr < 2e-8

    # Row-Gram trace/rank obstruction for an arbitrary coefficient vector on U.
    # R has n rows and m columns, all entries of modulus one.
    # tr(R R*)=n*m, so lambda_max >= m exactly; m>n here.
    trace_rr=n*m
    assert trace_rr==sum(m for _ in range(n))
    assert m>n
    centered_generic_floor=max(n,m-n)

    # A small power-iteration diagnostic for lambda_max(R R*).
    G=[]
    for x in S:
        row=[]
        for y in S:
            row.append(sum(e(u*(x-y),d) for u in U))
        G.append(row)
    v=[1/math.sqrt(n)]*n
    lam=0.0
    for _ in range(80):
        w=[sum(G[i][j]*v[j] for j in range(n)) for i in range(n)]
        norm=math.sqrt(sum(abs(z)**2 for z in w))
        v=[z/norm for z in w]
    lam=sum(v[i].conjugate()*sum(G[i][j]*v[j] for j in range(n)) for i in range(n)).real
    assert lam+1e-7 >= m

    # M2 endpoint exponent ledger.
    for beta,eta,wexp in [(4/7,1/7,-2/7),(7/12,1/6,-1/4)]:
        assert abs((2*beta-1)-eta)<1e-12
        assert abs((3*beta-2)-wexp)<1e-12

    print('d P H n m =',d,P,H,n,m)
    print('M_minus_nE_minus_D =',abs(M-n*E-D))
    print('D_difference_spectrum_error =',abs(D-D2))
    print('Kloosterman_completion_max_error =',max_kerr)
    print('sum_nonzero_mhat_sq =',sum(abs(z)**2 for z in mhat[1:]),' expected=',d*n-n*n)
    print('trace_RRstar =',trace_rr,' lambda_power_iter =',lam,' exact_lower_bound=',m)
    print('centered_generic_operator_floor =',centered_generic_floor)
    print('m_over_n =',m/n)
    print('G990_SAMPLING_SPECTRAL_CHECK_PASS')

if __name__=='__main__':
    main()
