#!/usr/bin/env python3
"""Finite sanity checks for G944 exact algebra. No infinite theorem is inferred."""
from itertools import product

# Abstract character annihilation. On a nonzero outer-only term eta=xi*psi,
# B carries s=sigma_xi(r_h)xi(-a_h), while the affine eigenrelation makes
# xi(M)=s xi(v)xi(n). Hence s^2 xi(v)^2 xi(n)^2=1.
count=0
for xiv,xin,psiv,psin,s in product((-1,1), repeat=5):
    etav=xiv*psiv
    etan=xin*psin
    lhs=s*etav*etan*(s*xiv*xin)
    rhs=psiv*psin
    assert lhs==rhs
    count += 1
print('abstract character-annihilation cases:', count)

# Cubefree product sign compression. For each exponent vector e_p in {0,1,2},
# enumerate all squarefree splits e_p=e_v+e_n with e_v,e_n in {0,1}.
# Every split has mu(v)mu(n)=(-1)^Omega(w)=lambda(w).
primes=5
states=0
splits=0
for exps in product((0,1,2), repeat=primes):
    opts=[]
    for e in exps:
        if e==0: opts.append(((0,0),))
        elif e==1: opts.append(((1,0),(0,1)))
        else: opts.append(((1,1),))
    target=(-1)**sum(exps)
    for choices in product(*opts):
        ev=sum(a for a,b in choices)
        en=sum(b for a,b in choices)
        assert (-1)**ev * (-1)**en == target
        splits += 1
    states += 1
print('cubefree product states:', states, 'squarefree divisor splits:', splits)
print('G944 CHECK PASS')
