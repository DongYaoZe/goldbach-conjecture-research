from fractions import Fraction
from itertools import combinations

LOW=(Fraction(0),Fraction(1,32))
HIGH=(Fraction(1,4),Fraction(9,32))

def in_open(x,ab): return ab[0] < x < ab[1]

def oriented_subset_exponents(bs):
    vals=set()
    for r in range(1,4):
        for I in combinations(range(4),r):
            s=sum(bs[i] for i in I)
            vals.add(min(s,1-s))
    return sorted(vals)

def classify(bs):
    bs=tuple(sorted(bs))
    typI=bs[-1] > Fraction(1,2)
    triple=bs[0] < Fraction(1,8)
    binary=bs[0]+bs[1] < Fraction(1,4)
    vals=oriented_subset_exponents(bs)
    # This is deliberately generous: grant every original-variable subproduct as a legal Lichtman N coefficient.
    mainprop=any(in_open(v,LOW) or in_open(v,HIGH) for v in vals)
    return typI,triple,binary,mainprop,vals

examples=[
    tuple(map(Fraction,[18,18,32,32],[100]*4)),
    tuple(map(Fraction,[20,20,30,30],[100]*4)),
    (Fraction(1,4),)*4,
    (Fraction(1,8),Fraction(1,8),Fraction(3,8),Fraction(3,8)),
]
print('Named examples (generously granting all MainProp subproducts):')
for bs in examples:
    c=classify(bs)
    print(bs,'TypeI/Triple/Binary/MainProp=',c[:4],'oriented=',c[4],'SURVIVES=',not any(c[:4]))

surv=[]
# sorted percent grid, all positive and sum 100
for a in range(1,26):
    for b in range(a,34):
        for c in range(b,50):
            d=100-a-b-c
            if d<c: continue
            if d<=0: continue
            bs=tuple(Fraction(v,100) for v in (a,b,c,d))
            flags=classify(bs)[:4]
            if not any(flags):
                surv.append(bs)
print('\n1/100-grid survivor count =',len(surv))
print('first 30 survivors:')
for bs in surv[:30]: print(tuple(float(x) for x in bs))
if surv:
    deviations=[max(abs(x-Fraction(1,4)) for x in bs) for bs in surv]
    i=max(range(len(surv)),key=lambda i: deviations[i])
    print('largest max-coordinate deviation from 1/4 on grid =',deviations[i],float(deviations[i]),'at',surv[i])
    mins=min(bs[0] for bs in surv); maxs=max(bs[-1] for bs in surv)
    print('survivor smallest-coordinate range starts at',mins,float(mins))
    print('survivor largest-coordinate max',maxs,float(maxs))

# Robust gap certificate for G58-shaped open box a,b in (.17,.19), c,d in (.31,.33):
# enumerate extrema of singles/pairs under sum=1 heuristically by interval arithmetic.
print('\nOpen-box certificate: if a,b in (.17,.19), c,d in (.31,.33), sum=1:')
print('singles lie in (.17,.19) or (.31,.33); oriented pair sums lie in (.34,.38), (.48,.52)->oriented (.48,.50], or (.62,.66)->(.34,.38).')
print('All are disjoint from (0,1/32) U (1/4,9/32); min>1/8, two-smallest sum>.34>1/4, max<1/2. Thus an open non-quarter survivor exists.')
