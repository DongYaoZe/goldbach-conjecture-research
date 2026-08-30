from fractions import Fraction as F

# Hostile M1 definitions.
# beta in (4/7,7/12), tau in (m_-,m_+), eps>0.
# For upper/lower affine bounds below it suffices to check tau=m_+, eps=0.

def vals(beta):
    a = 3*beta - F(3,2)
    mm = 2 - 3*beta
    mp = 4*beta - 2
    kmax = mp-mm
    # strict-cell margins at the hostile closure tau=mp, eps=0
    t1_minus_3k = a + 3*mm - 3*mp
    p_minus_4k = 4*mm - 3*mp
    q_minus_6k = F(1,2) - 6*(mp-mm)
    pk_over_q = 2*mp-mm-F(1,2)      # exponent of PK/Q, eps=0
    t1k_over_q = mp+a-mm-F(1,2)     # exponent of T1*K/Q, eps=0
    # local induced-character coprimality correction ratios
    # K P^2/(Q P T1)=KP/(QT1)
    corr_p = (mp-mm)+mp-F(1,2)-a
    # K T1^2/(Q P T1)=K T1/(QP)
    corr_t = (mp-mm)+a-F(1,2)-mp
    return locals()

samples = [F(4,7)+F(1,1000), F(23,40), F(7,12)-F(1,1000)]
for b in samples:
    v=vals(b)
    print('beta=', b, float(b))
    for name in ['kmax','t1_minus_3k','p_minus_4k','q_minus_6k','pk_over_q','t1k_over_q','corr_p','corr_t']:
        x=v[name]
        print(f'  {name:16s} = {x} = {float(x): .8f}')

# Exact endpoint identities at beta=7/12.
top=vals(F(7,12))
assert top['kmax'] == F(1,12)
assert top['t1_minus_3k'] == 0
assert top['p_minus_4k'] == 0
assert top['q_minus_6k'] == 0
assert top['pk_over_q'] == -F(1,12)
assert top['t1k_over_q'] == -F(1,6)
assert top['corr_p'] == -F(1,3)
assert top['corr_t'] == -F(1,2)

# Affine functions: verify signs at both endpoints; strict beta<7/12 then gives
# T1>K^3, P>K^4, Q>K^6 on every strict fixed-margin cell.
for b in [F(4,7), F(7,12)]:
    v=vals(b)
    assert v['t1_minus_3k'] >= 0
    assert v['p_minus_4k'] >= 0
    assert v['q_minus_6k'] >= 0
    assert v['pk_over_q'] <= -F(1,12)
    assert v['t1k_over_q'] <= -F(1,6)
    assert v['corr_p'] <= -F(1,3)
    assert v['corr_t'] <= -F(1,2)

print('CHECK=PASS')
print('Top limiting balance: K=N^(1/12), Q=K^6, P=K^4, T1=K^3, X=K^7.')
print('Uniform closure margins: PK/Q <= N^(-1/12), T1*K/Q <= N^(-1/6).')
print('Induced-local-coprimality correction ratios <= N^(-1/3), N^(-1/2).')
