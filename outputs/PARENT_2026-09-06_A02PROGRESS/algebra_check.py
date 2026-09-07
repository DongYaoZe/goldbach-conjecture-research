"""Exact finite diagnostics for the new algebra; not an asymptotic proof."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import random,json
rng=random.Random(447)
primes=[29,31,37,41,43,47]
counts={'crt':0,'conductor':0,'inactive':0,'prime_mean':0}
for p in primes:
    for a in range(-2*p,2*p+1):
        residues=[a*pow(x,-1,p)%p for x in range(1,p)]
        if a%p==0: assert residues==[0]*(p-1)
        else: assert sorted(residues)==list(range(1,p))
        counts['prime_mean']+=1
for _ in range(12000):
    N=2*rng.randrange(1,5001)
    r1,r2=rng.randrange(2,25),rng.randrange(2,25)
    p1,p2=rng.sample(primes,2)
    q1,q2=r1*p1,r2*p2
    h1,h2=rng.choice([-1,1])*rng.randrange(1,100),rng.choice([-1,1])*rng.randrange(1,100)
    n=rng.randrange(1,2000)
    if gcd(n,q1)==1:
        x=(N*h1*pow(n,-1,q1))%q1
        y=(p1*(N*h1*pow(p1,-1,r1)*pow(n,-1,r1)%r1)
           +r1*(N*h1*pow(r1,-1,p1)*pow(n,-1,p1)%p1))%q1
        assert x==y
        counts['crt']+=1
    if (N*h1)%p1==0 or (N*h2)%p2==0:
        counts['inactive']+=1
        continue
    ell=lcm(q1,q2); Lr=lcm(r1,r2)
    A=N*(h1*(ell//q1)-h2*(ell//q2))
    div=gcd(A,ell); C=ell//div
    assert C%(p1*p2)==0 and C==p1*p2*(Lr//gcd(Lr,A))
    assert A!=0 and gcd(A//div,C)==1
    if gcd(n,ell)==1:
        assert (A*pow(n,-1,ell))%ell == div*((A//div)*pow(n,-1,C)%C)
    counts['conductor']+=1
for beta in [F(9,16),F(7,12)]:
    assert F(5,2)-4*beta>=F(1,6)   # G/R
    assert 3-5*beta>=F(1,12)       # G^2/P
    assert 3*beta-1<=F(3,4)        # linear principal giant component
    assert 2*beta-F(1,4)<=F(11,12) # quadratic restoration errors
out={'passed':True,'checks':counts,'scope':'exact finite algebra and rational endpoint checks only'}
(Path(__file__).resolve().parent/'algebra_check.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out))
