from fractions import Fraction as F


def irving_I1(k, beta, x):
    # N-exponent after q~N^(1/2) averaging; x is the first grouped factor exponent.
    return F(1,2) + beta/F(2) + x/F(2) + (F(1)-2*x)/(4*k)


def irving_I2(k, beta, x):
    return F(1,2) + beta - x/(2*k)


def bg_d(k, lam):
    # Bourgain-Garaev general-modulus Theorem 3 ratio exponent in modulus q.
    # Interval size is q^lam.
    return max((k-1)*lam-F(1,2), F(1,2)-k*lam)


def bg_delta(beta, x, k1, k2):
    # q-power saving for a two-block grouping x | beta-x, if positive.
    lam1, lam2 = 2*x, 2*(beta-x)
    return -(bg_d(k1,lam1)+bg_d(k2,lam2))/(2*k1*k2)


def bg_best_envelope(beta):
    # Exact continuous optimum in M1: one side has k=1, the other k=2,
    # with the smaller q-exponent lambda=1/3, i.e. N-exponent x=1/6.
    return beta/F(2)-F(1,6)


def check_beta(beta):
    a=3*beta-F(3,2)
    mm=2-3*beta
    mp=4*beta-2
    b=F(3,2)-2*beta
    assert 0<a<mm<mp<b<beta
    assert mm-a == F(7,2)-6*beta
    assert mp-a == beta-F(1,2)
    assert b-mp == F(7,2)-6*beta
    assert b-mm == beta-F(1,2)

    # Irving higher Cayley moments.
    # k=1 has a split-independent fatal first term.
    for x_num in range(1,100):
        x=beta*F(x_num,100)
        assert irving_I1(1,beta,x) == F(3,4)+beta/F(2) > 1

    # k=2 is saving exactly on (m_+, b).
    for x in [mp, (mp+b)/2, b]:
        e1,e2=irving_I1(2,beta,x),irving_I2(2,beta,x)
        if x==mp:
            assert e2==1
        elif x==b:
            assert e1==1
        else:
            assert e1<1 and e2<1

    # For k>=3 the formal interval is already empty throughout M1.
    for k in range(3,40):
        lower=k*(2*beta-1)
        upper=(2*k*(1-beta)-1)/(2*(k-1))
        assert lower>=upper

    # Exact general-modulus Bourgain-Garaev two-block envelope.
    need=2*beta-1  # q-power saving needed to cancel H=M/Q.
    best=bg_best_envelope(beta)
    assert best < need
    assert need-best == (9*beta-5)/6
    # k=2 dominates every k>=3 once beta>=4/7.
    for k in range(3,80):
        dk=beta/F(k)-F(1,2*(2*k-1))
        assert best>=dk
    # Two k=1 blocks are also weaker.
    assert best >= (2*beta-1)/2

    # Nested Baker after restoring the full residual is uniformly supercritical.
    # E_B2 is minimized at tau=m_+.
    EB2min=beta+F(1,2)-mp/F(12)
    assert EB2min == F(2,3)*(beta+1)
    assert EB2min>1
    assert EB2min-1 == (2*beta-1)/3

    # Irving prime Theorem 1.1 requires P>=Q^(2/3), i.e. tau>=1/3.
    assert mp < F(1,3)

    # Direct missing theorem needs to save H=N^(beta-1/2).
    assert F(1,14) < beta-F(1,2) < F(1,12)

    return a,mm,mp,b


# Exact rational beta grid strictly inside M1.
count=0
for den in [840, 1260, 1680]:
    for num in range(1,den):
        beta=F(num,den)
        if not (F(4,7)<beta<F(7,12)):
            continue
        a,mm,mp,b=check_beta(beta)
        # Sample tau cells and the explicit robust two-tiny hostile face.
        for j in range(0,11):
            tau=mm+(mp-mm)*F(j,10)
            rho=beta-tau
            s20=b-tau
            assert 0<s20<a
            eps=min(a,s20,a-s20)/100
            s1=a-eps
            s2=s20+eps
            assert 0<s1<a and 0<s2<a
            assert tau+s1+s2==beta
            # The hostile t1 | p t2 grouping is just beyond Irving k=2's upper face.
            x=tau+s2
            assert x==b+eps
            assert irving_I1(2,beta,x)==1+eps/F(4)
            assert irving_I1(2,beta,x)>1

            # Short-frequency three-factor energy ledger after Cauchy in t2.
            # X=P*T1 has exponent beta-s2.
            target=1+beta-s2
            complete1=1+beta
            complete2=F(1,2)+2*beta-s2
            assert complete1-target==s2
            assert complete2-target==beta-F(1,2)
            count+=1

# Endpoint identities for the quantitative Bourgain-Garaev deficit.
assert ((2*F(4,7)-1)-bg_best_envelope(F(4,7))) == F(1,42)
assert ((2*F(7,12)-1)-bg_best_envelope(F(7,12))) == F(1,24)
# In N-exponents these are half as large.
assert F(1,84) == F(1,42)/2
assert F(1,48) == F(1,24)/2

print(f'G419 exact rational cells checked: {count}')
print('Irving k=2 = old FS window; k>=3 empty in M1: PASS')
print('Best explicit general-modulus BG bilinear saving misses by q^(1/42..1/24): PASS')
print('Hostile three-prime face and short-frequency energy ledger: PASS')
