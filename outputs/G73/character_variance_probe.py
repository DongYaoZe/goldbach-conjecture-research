from collections import Counter,defaultdict
from math import gcd, log
P=800; J=8; H=P//J; p=809; r=811; q=p*r; phi=(p-1)*(r-1)

def pair_coeff(A,B,weighted=False):
    c=defaultdict(float)
    for a in A:
        for b in B:
            u=a*b
            if gcd(u,q)!=1: continue
            c[u] += log(a) if weighted else 1.0
    return c

def variance(c):
    res=defaultdict(float); l1=0.0; l2=0.0
    for u,v in c.items():
        res[u%q]+=v; l1+=v; l2+=v*v
    cong=sum(v*v for v in res.values())
    return cong-l1*l1/phi, l2, cong, l1

A=range(P,2*P)
g=pair_coeff(A,A,False); gw=pair_coeff(A,A,True)
V,L2,C,L1=variance(g); Vw,L2w,Cw,L1w=variance(gw)
localV=localL2=localVw=localL2w=0.0
for i in range(J):
    I=range(P+i*H,P+(i+1)*H)
    for j in range(J):
        K=range(P+j*H,P+(j+1)*H)
        c=pair_coeff(I,K,False); cw=pair_coeff(I,K,True)
        v,l2,_,_=variance(c); vw,l2w,_,_=variance(cw)
        localV+=v; localL2+=l2; localVw+=vw; localL2w+=l2w
print(f'P={P} J={J} H={H} q={q} phi={phi}')
print(f'unweighted global_V={V:.6f} global_L2={L2:.6f} local_square_V_sum={localV:.6f} ratio_global/local={V/localV:.6f}')
print(f'unweighted principal_fraction={(C-V)/C:.6f} V_over_L2={V/L2:.6f}')
print(f'weighted global_V={Vw:.6f} global_L2={L2w:.6f} local_square_V_sum={localVw:.6f} ratio_global/local={Vw/localVw:.6f}')
print(f'weighted principal_fraction={(Cw-Vw)/Cw:.6f} V_over_L2={Vw/L2w:.6f}')
