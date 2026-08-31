from fractions import Fraction
from itertools import combinations

def coeff(xs, cut=Fraction(1,2)):
    # root-adjacent alpha=sqrt(x)/polylog: exponent sum ==1/2 is on HIGH side asymptotically
    r=len(xs); c=Fraction(0)
    for mask in range(1,1<<r):
        s=sum((xs[i] for i in range(r) if mask>>i&1), Fraction(0))
        if s>=cut:
            mu=-1 if (mask.bit_count()%2) else 1
            c += mu*s
    return c

def scan(r,den):
    vals=[];neg=[];zero=[];pos=[]
    def rec(pre,last,rem,k):
        if k==1:
            a=rem
            if a<last:return
            xs=tuple(Fraction(v,den) for v in pre+[a]); c=coeff(xs)
            vals.append((c,xs));(neg if c<0 else zero if c==0 else pos).append((c,xs));return
        for a in range(last,rem//k+1):rec(pre+[a],a,rem-a,k-1)
    rec([],1,den,r);return vals,neg,zero,pos
for r in range(2,7):
    vals,neg,zero,pos=scan(r,80)
    print('r',r,'total',len(vals),'neg',len(neg),'zero',len(zero),'pos',len(pos))
    if neg:
        print(' most negative',min(neg,key=lambda z:z[0]));print(' first negative',neg[:12])
    if pos: print(' min positive',min(pos,key=lambda z:z[0]))
print('\nr4 named:')
for xs in [(18,18,32,32),(20,20,30,30),(25,25,25,25),(13,16,21,50),(12,12,38,38),(10,20,30,40)]:
    q=tuple(Fraction(a,100) for a in xs);print(q,coeff(q))
# characterize r4 by count high singleton/pairs under >= half
from collections import defaultdict
vals,*_=scan(4,80);cats=defaultdict(lambda:[0,0,0,[]])
for c,xs in vals:
    ns=sum(x>=Fraction(1,2) for x in xs)
    np=sum(xs[i]+xs[j]>=Fraction(1,2) for i,j in combinations(range(4),2))
    v=cats[(ns,np)];v[0]+=1;v[1]+=c<0;v[2]+=c==0
    if len(v[3])<4:v[3].append((c,xs))
for k,v in sorted(cats.items()):print('cat',k,'tot neg zero',v[:3],'examples',v[3])
