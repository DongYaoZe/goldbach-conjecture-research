import cmath
import math


def factor(n):
    out=[]
    d=2
    while d*d<=n:
        while n%d==0:
            out.append(d)
            n//=d
        d+=1
    if n>1:
        out.append(n)
    return out


def primitive_root(p):
    phi=p-1
    pf=set(factor(phi))
    for g in range(2,p):
        if all(pow(g,phi//q,p)!=1 for q in pf):
            return g
    raise RuntimeError('no primitive root')


def character_table_prime(p):
    g=primitive_root(p)
    log={1:0}
    x=1
    for k in range(1,p-1):
        x=(x*g)%p
        log[x]=k
    chars=[]
    for m in range(p-1):
        row={0:0j}
        for a in range(1,p):
            row[a]=cmath.exp(2j*math.pi*m*log[a]/(p-1))
        chars.append(row)
    return chars


def check_character_identities():
    p=29
    chars=character_table_prime(p)
    # Prime support of diameter < p, with nondegenerate smooth-ish weights.
    support=[5,7,11,13,17,19]
    b1={q:1.0+0.03*(q-12) for q in support}
    b2={q:0.9-0.02*(q-12)+0.01j*(q-10) for q in support}
    phi=p-1

    def P(b,chi):
        return sum(b[q]*chi[q] for q in support)

    vals1=[P(b1,c) for c in chars]
    vals2=[P(b2,c) for c in chars]

    s2=sum(abs(vals1[m])**2 for m in range(1,phi))/phi
    m4=sum(abs(vals1[m])**4 for m in range(1,phi))/phi
    lower_self=phi/(phi-1)*s2*s2
    assert m4+1e-8>=lower_self

    V=sum(abs(vals1[m]*vals2[m])**2 for m in range(1,phi))/phi
    M1=sum(b1.values())
    M2=sum(b2.values())
    S12=sum(b1[q]*complex(b2[q]).conjugate() for q in support)
    cross=abs(S12-M1*complex(M2).conjugate()/phi)
    lower_cross=phi/(phi-1)*cross*cross
    assert V+1e-8>=lower_cross

    # Exact nonprincipal second moment identity for b1.
    l2=sum(abs(z)**2 for z in b1.values())
    exact_s2=l2-abs(M1)**2/phi
    assert abs(s2-exact_s2)<1e-8
    return m4, lower_self, V, lower_cross


def check_log_exhaustion():
    # restored exponent = 1 + C_sp - B/2
    for C in (0.0,0.25,1.0):
        for delta in (0.01,0.2,0.75):
            B_needed=2+2*(C+delta)
            expn=1+C-B_needed/2
            assert abs(expn+delta)<1e-12
    # Genuine diagonal ceiling B=2 leaves no negative log even at zero overhead.
    assert abs(1-2/2)<1e-12


def check_direct_sum_gauge():
    # Multiplying orthogonal level blocks by +/-1 preserves Frobenius/Schatten-2 norm exactly.
    blocks=[[[1+2j,3-1j],[2+0j,-1j]], [[-2+1j,0.5],[4j,1-3j]]]
    signs=[-1,1]
    def frob(M):
        return sum(abs(z)**2 for row in M for z in row)
    before=sum(frob(M) for M in blocks)
    after=sum(frob([[signs[i]*z for z in row] for row in blocks[i]]) for i in range(len(blocks)))
    assert abs(before-after)<1e-12
    return before


if __name__=='__main__':
    m4,lower_self,V,lower_cross=check_character_identities()
    check_log_exhaustion()
    gauge=check_direct_sum_gauge()
    print('G927_CHECK=PASS')
    print(f'self_fourth={m4:.12g} self_floor={lower_self:.12g}')
    print(f'mixed_variance={V:.12g} mixed_cross_floor={lower_cross:.12g}')
    print('restored_exponent_formula=1+C_sp-B/2 verified')
    print('B_needed=2+2(C_sp+delta) verified')
    print(f'direct_sum_sign_gauge_frobenius_sq={gauge:.12g}')
    print('diagnostic_only=True')
