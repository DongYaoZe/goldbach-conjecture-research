import math
from itertools import combinations


def mu_squarefree_subset(size):
    return -1 if size % 2 else 1


def coeff_for_subset(primes, subset):
    d = math.prod(primes[i] for i in subset)
    mu = mu_squarefree_subset(len(subset))
    return -mu * math.log(d)

# Concrete Omega=3 model satisfying p1,p2<alpha<p1*p2,p3.
p1,p2,p3 = 101,149,20011
primes=[p1,p2,p3]
alpha=10000
m=math.prod(primes)

low=0.0
high=0.0
terms=[]
for r in range(1,4):
    for sub in combinations(range(3),r):
        d=math.prod(primes[i] for i in sub)
        c=coeff_for_subset(primes,sub)
        terms.append((sub,d,c,'low' if d<=alpha else 'high'))
        if d<=alpha: low+=c
        else: high+=c

A=p1*p2
root=math.log(p3/A)
lowcomp=-math.log(p3)

assert abs(low-math.log(A)) < 1e-12
assert abs(high+math.log(A)) < 1e-12
assert abs((root+lowcomp)-high) < 1e-12
assert abs((low+lowcomp)+root) < 1e-12
assert abs(low+high) < 1e-12

# Li/Wu factor-scale integral from g to 1/4.
g=0.5-3/11.49
I=2*math.log((0.5-g)/g)
assert 0.17 < I < 0.18

print('Omega=3 exact divisor-side probe')
print(f'p1={p1}, p2={p2}, p3={p3}, alpha={alpha}')
for sub,d,c,side in terms:
    print(f'{side:4s} d={d:>10d} coeff={c:+.12f} subset={sub}')
print(f'low total      = {low:+.12f} = log(p1*p2)')
print(f'high total     = {high:+.12f} = -log(p1*p2)')
print(f'root pair      = {root:+.12f} = log(p3/(p1*p2))')
print(f'low-complement = {lowcomp:+.12f} = -log(p3)')
print(f'low+lowcomp    = {low+lowcomp:+.12f} = -root pair')
print(f'all selected   = {low+root+lowcomp:+.12e}')
print()
print(f'g={g:.15f}')
print(f'I(g)=2 log((1/2-g)/g)={I:.15f}')
print('All assertions passed.')
