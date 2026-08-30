from collections import Counter
from math import log, pi

def energy(P,H):
    xs=range(P,P+H)
    c=Counter(a*b for a in xs for b in xs)
    E=sum(v*v for v in c.values())
    base=2*H*H-H
    return E, base, max(c.values()), len(c)

cases=[]
for P in [1000,3000,10000,30000]:
    L=log(P)
    for mult in [0.25,0.5,1,2,4]:
        H=max(2,int(mult*P/L))
        if H>1800: continue
        E,base,mx,distinct=energy(P,H)
        delta=H/P
        excess=E-base
        scale=delta*H*H*log(max(3,H*delta))
        pred=(4/pi**2)*scale
        cases.append((P,H,delta*log(P),E/(H*H),excess/(H*H),excess/scale if scale else 0,pred, mx,distinct/(H*H)))
print('P H delta_logP E/H^2 excess/H^2 excess/[delta H^2 log(Hdelta)] pred_excess maxmult distinct/H^2')
for row in cases:
    print('%6d %5d %9.4f %9.4f %11.4f %13.4f %12.1f %7d %10.4f'%row)
