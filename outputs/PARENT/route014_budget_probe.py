import math
primes=[3,5,7,11,13,17,19,23,29,31,37,41,43]
C2=1.0; A0=1.0
for p in primes:
    C2*=1-1/(p-1)**2
    A0*=1-1/(p*(p-1))
def a(p): return (p-1)/(p-2)
def b(p): return 1-1/(p*(p-1))
def F(D):
    S=2*C2; den=1.0
    for p in D:S*=a(p);den*=b(p)
    return S*(1-A0/den)
def cost(D): return sum(math.log(p) for p in D)
def is_prefix_hole(D,q):
    above=sorted(p for p in D if p>q)
    if not above:return True
    y=above[-1]
    return above==[p for p in primes if q<p<=y]
viol=[]
for q in [3,5,7,11,13,17]:
    req={p for p in primes if p<q}; opts=[p for p in primes if p>q]
    rows=[]
    for mask in range(1<<len(opts)):
        D=req|{opts[i] for i in range(len(opts)) if mask>>i&1}
        rows.append((cost(D),F(D),is_prefix_hole(D,q),tuple(sorted(D))))
    rows.sort()
    best_all=(float('inf'),None); best_pref=(float('inf'),None)
    bad=None
    for c,f,pref,D in rows:
        if f<best_all[0]:best_all=(f,D)
        if pref and f<best_pref[0]:best_pref=(f,D)
        # At this exact support-cost budget, every previously seen row is feasible.
        if best_all[0] < best_pref[0]-1e-11:
            bad=(c,best_all,best_pref);break
    if bad:viol.append((q,bad))
    print('q',q,'supports',len(rows),'violation',bad)
print('violations count',len(viol))
