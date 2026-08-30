from fractions import Fraction as F

# G440 exact fixed-power checker for residual-free U1: Q=N^(1/2), x=P=N^beta.

def n_exp_terms(beta):
    # k=2, U=x^(1/3), orient larger Type-II factor as L.
    return {
        'TII_A': F(5,8) + F(2,3)*beta,       # Q^(5/4) x^(2/3)
        'TII_B': F(1,2) + F(7,8)*beta,       # Q x^(7/8)
        'TI_x': beta,
        'TI_Q32U': F(3,4) + beta/F(3),       # Q^(3/2) x^(1/3)
        'prime_powers': F(1,2) + beta/F(2),  # Q x^(1/2)
    }

def mandatory_block_q_exponents(k, orient):
    # At beta=9/16, x=Q^sigma with sigma=9/8.
    # Mandatory Vaughan Type-II dyadic cell has factor lengths x^(2/3), x^(1/3).
    sigma=F(9,8)
    big=F(2,3)*sigma
    small=F(1,3)*sigma
    if orient=='bigL':
        L,M=big,small
    else:
        L,M=small,big
    A=F(1) + F(1,2*k) + (F(1)-F(1,2*k))*L + M/F(2)
    B=F(1) + (F(1)-F(1,2*k))*L + M
    return A,B

# Strict-range sanity at representative rational betas.
for beta in [F(551,1000),F(5,9)-F(1,10000),F(9,16)-F(1,10000)]:
    terms=n_exp_terms(beta)
    assert max(terms.values()) < 1, (beta,terms)

# At beta=9/16 the first k=2 Type-II exponent is exactly 1 in N-units.
edge=n_exp_terms(F(9,16))
assert edge['TII_A']==1
assert all(edge[k] < 1 for k in edge if k!='TII_A')

# Hostile sharpness: no integer moment k in a wide range, in either orientation,
# gives both Lemma-3.1 terms < Q^2 on the mandatory x^(2/3) x x^(1/3) cell.
rows=[]
for k in range(1,101):
    for orient in ('bigL','smallL'):
        A,B=mandatory_block_q_exponents(k,orient)
        rows.append((k,orient,A,B,max(A,B)))
        assert not (A < 2 and B < 2), (k,orient,A,B)

# Exact analytic partition of the obstruction at the edge.
A1,B1=mandatory_block_q_exponents(1,'bigL')
A2,B2=mandatory_block_q_exponents(2,'bigL')
A3,B3=mandatory_block_q_exponents(3,'bigL')
assert A1>2 and A2==2 and B3==2
for k in range(4,101):
    assert mandatory_block_q_exponents(k,'bigL')[1] > 2
A1s,B1s=mandatory_block_q_exponents(1,'smallL')
assert A1s>2
for k in range(2,101):
    assert mandatory_block_q_exponents(k,'smallL')[1] > 2

# Top beta=7/12 deficit and optimality on the same mandatory cell.
top=F(7,12)
topA=n_exp_terms(top)['TII_A']
assert topA==F(73,72)

def top_mandatory_q_exponents(k, orient):
    sigma=F(7,6)
    big=F(2,3)*sigma; small=F(1,3)*sigma
    L,M=(big,small) if orient=='bigL' else (small,big)
    A=F(1)+F(1,2*k)+(F(1)-F(1,2*k))*L+M/F(2)
    B=F(1)+(F(1)-F(1,2*k))*L+M
    return A,B

vals=[]
for k in range(1,101):
    for orient in ('bigL','smallL'):
        A,B=top_mandatory_q_exponents(k,orient)
        vals.append((max(A,B),k,orient,A,B))
best=min(vals)
assert best[0]==F(73,36) and best[1]==2 and best[2]=='bigL'

deficit=topA-1
assert deficit==F(1,72)
# Convert N^(-1/72) to P^{-theta} at P=N^(7/12): theta=(1/72)/(7/12)=1/42.
theta=deficit/top
assert theta==F(1,42)

print('PASS')
print('edge_terms_N', {k:str(v) for k,v in edge.items()})
print('bigL k=1,2,3 Q-exponents', [(k,str(mandatory_block_q_exponents(k,'bigL')[0]),str(mandatory_block_q_exponents(k,'bigL')[1])) for k in (1,2,3)])
print('smallL k=1,2 Q-exponents', [(k,str(mandatory_block_q_exponents(k,'smallL')[0]),str(mandatory_block_q_exponents(k,'smallL')[1])) for k in (1,2)])
print('top_binding_N_exponent', topA)
print('top_missing_N_power', deficit)
print('equivalent_P_power', theta)
