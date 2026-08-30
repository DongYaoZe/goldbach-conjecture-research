import math
from collections import Counter


def squarefree_sieve(nmax: int):
    sf = [True] * (nmax + 1)
    sf[0] = sf[1] = False
    for p in range(2, int(nmax**0.5) + 1):
        pp = p * p
        for n in range(pp, nmax + 1, pp):
            sf[n] = False
    return sf


print("Hard dyadic pair coefficient C_P(u)=#{P<=a,b<2P: ab=u}")
print("Energy should have order P^2 log P.")
for P in (50, 100, 200, 400, 800):
    c = Counter(a*b for a in range(P, 2*P) for b in range(P, 2*P))
    E = sum(v*v for v in c.values())
    print(P, E/(P*P*math.log(P)), E/(P*P))

print("\nIf only the individual a,b are squarefree, the same numerical log-growth persists.")
for P in (100, 200, 400, 800):
    sf = squarefree_sieve(2*P)
    vals = [n for n in range(P, 2*P) if sf[n]]
    c = Counter(a*b for a in vals for b in vals)
    E = sum(v*v for v in c.values())
    print(P, E/(P*P*math.log(P)), E/(P*P))

print("\nStronger artificial condition: the product ab itself is squarefree (so a,b are squarefree and coprime).")
print("This is NOT a property of the pure F4 cell; it is shown only to prevent silently treating squarefreeness as free.")
for P in (100, 200, 400, 800, 1600):
    sf = squarefree_sieve(2*P)
    vals = [n for n in range(P, 2*P) if sf[n]]
    c = Counter()
    for a in vals:
        for b in vals:
            if math.gcd(a,b) == 1:
                c[a*b] += 1
    E = sum(v*v for v in c.values())
    print(P, E/(P*P*math.log(P)), E/(P*P), max(c.values(), default=0))
