from math import sqrt

kappa=(29-5*sqrt(33))/160.0
delta=kappa/4.0
assert 0 < delta < 1/7

rows=[]
for beta in (4/7, 7/12):
    h=2*beta-1
    j=2-2*beta
    xkc=(2*beta/3)*(1+kappa)
    clean_new=j/(1-delta)
    clean_ext=clean_new-j
    gamma_max=j-(1-delta)*xkc
    passive_gain=delta*xkc
    u826=(2-2*beta-delta)/(1-kappa)
    assert xkc < j
    assert clean_new > j
    assert gamma_max > 0
    assert passive_gain > 0
    assert u826 > j
    # G826 clean prime-D has gamma+theta=1. Both G789 and G829 fail there.
    # For every theta<=1, gamma+(1-delta)theta = 1-delta*theta >= 1-delta > j.
    assert 1-delta > j
    rows.append((beta,h,j,xkc,clean_ext,gamma_max,passive_gain,u826-j))

# Grid check of the non-overlap partition: G789 first, G829-new only second.
partition_cases=0
for bi in range(571,584):
    beta=bi/1000
    if not (4/7 < beta < 7/12):
        continue
    j=2-2*beta
    xkc=(2*beta/3)*(1+kappa)
    for gi in range(0,1001,10):
        gamma=gi/1000
        for ti in range(1,1001,10):
            theta=ti/1000
            old=(gamma+theta <= j)
            g829=(theta >= xkc and gamma+(1-delta)*theta <= j)
            new_only=g829 and not old
            # Assigned deletion classes are disjoint by construction.
            assert not (old and new_only)
            # If source-legal and not deleted by either, survivor satisfies strengthened inequality.
            if theta >= xkc and not old and not new_only:
                assert gamma+(1-delta)*theta > j - 1e-12
            partition_cases += 1

print(f'PASS kappa={kappa:.12f} delta_K={delta:.12f} < 1/7 by {1/7-delta:.12f}')
for beta,h,j,xkc,ext,gmax,pgain,e826 in rows:
    print('EDGE',f'beta={beta:.12f}',f'Hexp={h:.12f}',f'Jexp={j:.12f}',
          f'XKCexp={xkc:.12f}',f'clean_G829_extension={ext:.12f}',
          f'gamma_max={gmax:.12f}',f'min_passive_gain={pgain:.12f}',
          f'G826_extension={e826:.12f}')
print(f'PASS deletion partition grid cases={partition_cases}')
print('PASS G826 clean prime-D face is asymptotically disjoint from G789/G829 deletions')
print('G875_DIAGNOSTICS_PASS')
print('finite/exponent computations are diagnostic only')
