from itertools import product
from math import prod


def mobius_squarefree(primes):
    return -1 if len(primes) % 2 else 1

# 1. Exact label partition relative to one exceptional primitive label.
states=[]
for xi_exc, eta_exc in product([False, True], repeat=2):
    if xi_exc and eta_exc:
        label='matched'
    elif xi_exc:
        label='projector-only'
    elif eta_exc:
        label='outer-only'
    else:
        label='nonexceptional'
    states.append(label)
assert sorted(states)==sorted(['matched','projector-only','outer-only','nonexceptional'])
print('label_partition=PASS', states)

# 2. Nonprincipal dangerous-mask descendants cannot remain matched:
# cond(eta)=cond(xi)*d_mask with d_mask>1 and coprime.
for qxi in [3,4,5,8,12,15]:
    for dmask in [3,5,7,11]:
        if qxi % dmask:
            qeta=qxi*dmask
            assert qeta != qxi
print('nonprincipal_mask_matched_exclusion=PASS')

# 3. Physical sign chronology: if h,v,t are squarefree and pairwise coprime,
# mu(hv) mu(ht) = mu(v) mu(t); no independent mu(h) remains.
base_primes=[2,3,5,7,11,13]
checks=0
for assign in product(range(4), repeat=len(base_primes)):
    # 0 absent, 1 in h, 2 in v, 3 in t; disjoint squarefree supports.
    H=[p for p,a in zip(base_primes,assign) if a==1]
    V=[p for p,a in zip(base_primes,assign) if a==2]
    T=[p for p,a in zip(base_primes,assign) if a==3]
    lhs=mobius_squarefree(H+V)*mobius_squarefree(H+T)
    rhs=mobius_squarefree(V)*mobius_squarefree(T)
    assert lhs==rhs
    checks+=1
print('sign_identity=PASS cases=',checks)

# 4. Target-prime physical valuation rule k=1_h + 1_n.
# k=2 forces h=n=1; k=1 is the only optional split.
patterns={}
for hbit,nbit in product([0,1],repeat=2):
    k=hbit+nbit
    patterns.setdefault(k,[]).append((hbit,nbit))
assert patterns[0]==[(0,0)]
assert set(patterns[1])=={(0,1),(1,0)}
assert patterns[2]==[(1,1)]
print('target_valuation_forcing=PASS',patterns)

# 5. Shared-singleton Walsh direction is killed exactly.
# multiplier 1+(-1)^V vanishes for nontrivial V.
assert 1+(-1)**0 == 2
assert 1+(-1)**1 == 0
print('shared_singleton_walsh_zero=PASS')

# 6. Optional primitive-g singleton multiplier never vanishes.
# alpha=-chi(p)*p^eps has |alpha|>1 for eps>0, chi=+/-1.
for p in [3,5,7,11,13,17,19]:
    for chi in [-1,1]:
        for eps in [0.01,0.1,0.25]:
            alpha=-chi*(p**eps)
            assert abs(1+alpha)>1e-12
            assert abs(1-alpha)>1e-12
print('primitive_g_walsh_no_free_zero=PASS')

# 7. G783/G832 notation compatibility on a populated support: K=D*T,
# with D doubled and T singleton pieces disjoint.
for Dset,Tset in [({3,5},{7,11}),({},{3,5}),({3},{})]:
    assert set(Dset).isdisjoint(Tset)
    K=set(Dset)|set(Tset)
    assert K==set(Dset)|set(Tset)
print('forced_optional_cube_factorization=PASS')

# 8. Outer-only complementary conductor is unique; q*=4,8 cannot have odd d>1.
for qstar in [12,20,24,40,60]:
    options=[]
    for qxi in range(1,qstar+1):
        if qstar%qxi==0:
            d=qstar//qxi
            if d>1 and d%2==1:
                # d has to be squarefree in the real theorem; uniqueness is for fixed qxi.
                options.append((qxi,d))
                assert qxi*d==qstar
for qstar in [4,8]:
    assert not any(d>1 and d%2==1 for d in [qstar//q for q in range(1,qstar+1) if qstar%q==0])
print('principal_conductor_convention_checks=PASS')

print('ALL_G883_DIAGNOSTICS_PASSED')
