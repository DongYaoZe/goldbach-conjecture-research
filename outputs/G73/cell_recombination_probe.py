from collections import Counter,defaultdict
from math import log

def stats(P,J):
    H=P//J
    # use exactly J equal cells [P+iH,P+(i+1)H), discard tail
    cells=[range(P+i*H,P+(i+1)*H) for i in range(J)]
    global_c=Counter()
    local_energy=0
    local_l1=0
    max_local_ratio=0.0
    for i,A in enumerate(cells):
        for j,B in enumerate(cells):
            c=Counter(a*b for a in A for b in B)
            e=sum(v*v for v in c.values())
            local_energy += e
            local_l1 += H*H
            max_local_ratio=max(max_local_ratio,e/(H*H))
            global_c.update(c)
    Eglobal=sum(v*v for v in global_c.values())
    pairs=(J*H)**2
    return H,Eglobal,local_energy,Eglobal-local_energy,max_local_ratio,pairs

print('P J H delta_logP global/P^2 local/P^2 cross/global max_localE/H^2')
for P in [240,480,960,1440]:
    for J in [4,8,12,16]:
        if P%J: continue
        H,Eg,El,Ec,mx,pairs=stats(P,J)
        d=H/P
        print(f'{P:4d} {J:2d} {H:3d} {d*log(P):9.4f} {Eg/(P*P):10.4f} {El/(P*P):10.4f} {Ec/Eg:11.4f} {mx:15.4f}')
