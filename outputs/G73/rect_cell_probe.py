from collections import Counter
from math import log

def rect_energy(P,H,i,j):
    A=range(P+i*H,P+(i+1)*H)
    B=range(P+j*H,P+(j+1)*H)
    c=Counter(a*b for a in A for b in B)
    return sum(v*v for v in c.values())
for P in [5000,10000,20000]:
    J=max(4,round(log(P)))
    H=P//J
    print('P,J,H,dlog=',P,J,H,(H/P)*log(P))
    for i,j in [(0,0),(0,1),(0,J-1),(J//3,2*J//3),(J-2,J-1)]:
        if i>=J or j>=J: continue
        E=rect_energy(P,H,i,j)
        print(i,j,E/(H*H))
