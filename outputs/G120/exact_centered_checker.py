from fractions import Fraction
from math import gcd


def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p-1)
    return r


def add(A, B, scale=Fraction(1)):
    C = dict(A)
    for p, c in B.items():
        C[p] = C.get(p, Fraction(0)) + scale*c
        if C[p] == 0:
            del C[p]
    return C


def scale(A, q):
    return {p:q*c for p,c in A.items() if q*c}


def log_ratio_vec(k, m):
    # exact formal vector for log(k/m) in the basis {log p}
    v = {}
    for p,e in factor(k).items():
        v[p] = v.get(p, Fraction(0)) + e
    for p,e in factor(m).items():
        v[p] = v.get(p, Fraction(0)) - e
    return {p:c for p,c in v.items() if c}


def x_strict(m, alpha):
    # alpha is Fraction; largest integer k with k < m/alpha
    t_num = m * alpha.denominator
    t_den = alpha.numerator
    return (t_num - 1) // t_den


def P(m, N, alpha, coprime=True, weak_endpoint=False):
    mm = mu(m)
    out = {}
    if mm == 0:
        return out
    if weak_endpoint:
        # intentionally wrong: k <= m/alpha
        xmax = (m*alpha.denominator)//alpha.numerator
    else:
        xmax = x_strict(m, alpha)
    for k in range(1, xmax+1):
        if m % k: continue
        if coprime and gcd(k,N) != 1: continue
        mk = mu(k)
        if mk:
            out = add(out, log_ratio_vec(k,m), Fraction(mm*mk))
    return out


def J(m, N, alpha):
    out = {}
    xmax = x_strict(m, alpha)
    for k in range(1, xmax+1):
        if gcd(k,N) != 1: continue
        mk = mu(k)
        if mk:
            out = add(out, log_ratio_vec(k,m), Fraction(mk, phi(k)))
    return out


def centered_direct(m,N,alpha):
    # exact switched coefficient of Lambda(N-m) in sum mu(k) D_k,
    # restricted to (k,N)=1 as in Route006.
    out = {}
    mm = mu(m)
    xmax = x_strict(m, alpha)
    for k in range(1,xmax+1):
        if gcd(k,N) != 1: continue
        mk = mu(k)
        if not mk: continue
        v = log_ratio_vec(k,m)
        if m % k == 0:
            out = add(out, v, Fraction(mk*mm))
        out = add(out, v, Fraction(-mk*mm, phi(k)))
    return out


def fmt(v):
    if not v: return '0'
    return ' + '.join(f'({c})log({p})' for p,c in sorted(v.items()))


def check_case(N,m,a):
    alpha=Fraction(a)
    pc=P(m,N,alpha,True)
    j=J(m,N,alpha)
    rhs=add(pc, scale(j, Fraction(-mu(m))))
    direct=centered_direct(m,N,alpha)
    assert direct==rhs
    print(f'N={N} alpha={alpha} m={m} mu(m)={mu(m)} x={x_strict(m,alpha)}')
    print('  P_coprime =', fmt(pc))
    print('  J          =', fmt(j))
    print('  E coeff    =', fmt(direct))
    print('  k=1 cancels exactly:', 'yes' if m>alpha else 'vacuous')


def squarefree(n):
    return mu(n) != 0


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def S1_total(N, alpha):
    out={}
    for m in range(1,N):
        if not squarefree(m): continue
        for d in divisors(m):
            if Fraction(d) <= alpha:
                out=add(out, log_ratio_vec(1,d), Fraction(mu(d)))
    return out


def S2_full(N, alpha):
    out={}
    for m in range(1,N):
        if not squarefree(m): continue
        for d in divisors(m):
            if Fraction(d) > alpha:
                out=add(out, log_ratio_vec(1,d), Fraction(mu(d)))
    return out


def S2_coprime(N, alpha):
    out={}
    for m in range(1,N):
        if not squarefree(m): continue
        out=add(out, P(m,N,alpha,True))
    return out


def M_total(N, alpha):
    out={}
    for m in range(1,N):
        if mu(m):
            out=add(out, J(m,N,alpha), Fraction(mu(m)))
    return out


def E_total(N, alpha):
    return add(S2_coprime(N,alpha), M_total(N,alpha), scale=Fraction(-1))


def Rnc_total(N, alpha):
    return add(S2_full(N,alpha), S2_coprime(N,alpha), scale=Fraction(-1))


if __name__ == '__main__':
    # Clean coprime examples: rough m=35 and unique-small-prime m=105=3*35.
    check_case(202,35,3)
    check_case(202,105,3)
    # No high divisors at m<=alpha.
    check_case(202,3,3)

    print('\nEndpoint test m=105, alpha=3:')
    print('  strict P_full =', fmt(P(105,202,Fraction(3),False,False)))
    print('  WRONG <= P   =', fmt(P(105,202,Fraction(3),False,True)))
    assert P(105,202,Fraction(3),False,False)=={3:Fraction(-1)}
    assert P(105,202,Fraction(3),False,True)=={}

    print('\nNoncoprime exception N=30, m=21, n=9=3^2, alpha=2:')
    pfull=P(21,30,Fraction(2),False)
    pcop=P(21,30,Fraction(2),True)
    print('  P_full      =', fmt(pfull))
    print('  P_coprime   =', fmt(pcop))
    print('  deleted     =', fmt(add(pfull,pcop,scale=Fraction(-1))))
    assert pfull=={}
    assert pcop=={7:Fraction(-1)}

    print('\nAlpha-decomposition test with unit outer weights, N=30:')
    a1,a2=Fraction(2),Fraction(7)
    for a in (a1,a2):
        lhs=S2_full(30,a)
        rhs=add(add(M_total(30,a),E_total(30,a)),Rnc_total(30,a))
        assert lhs==rhs
        print(f'  alpha={a}: R_nc = {fmt(Rnc_total(30,a))}, E = {fmt(E_total(30,a))}')
    dE=add(E_total(30,a1),E_total(30,a2),scale=Fraction(-1))
    dS1=add(S1_total(30,a1),S1_total(30,a2),scale=Fraction(-1))
    dM=add(M_total(30,a1),M_total(30,a2),scale=Fraction(-1))
    dR=add(Rnc_total(30,a1),Rnc_total(30,a2),scale=Fraction(-1))
    inv_rhs=scale(add(add(dS1,dM),dR),Fraction(-1))
    assert dE==inv_rhs
    print('  E(2)-E(7) =',fmt(dE))
    print('  exact RHS -DeltaS1-DeltaM-DeltaR_nc =',fmt(inv_rhs))
    print('  Delta R_nc =',fmt(dR))

    print('\nAll exact coefficient identities passed.')
