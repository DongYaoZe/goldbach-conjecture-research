from collections import defaultdict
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

def res_energy(c,m):
    rr=defaultdict(float)
    for u,v in c.items(): rr[u%m]+=v
    return sum(v*v for v in rr.values())

def moments(c):
    l1=sum(c.values()); l2=sum(v*v for v in c.values())
    Ep=res_energy(c,p); Er=res_energy(c,r); Eq=res_energy(c,q)
    Sprim=l1*l1-(p-1)*Ep-(r-1)*Er+phi*Eq
    Sall_nonprin=phi*Eq-l1*l1
    return l1,l2,Ep,Er,Eq,Sprim,Sall_nonprin

A=range(P,2*P)
for weighted in [False,True]:
    g=pair_coeff(A,A,weighted); M=moments(g)
    local_prim=0.0; local_l2=0.0
    for i in range(J):
        I=range(P+i*H,P+(i+1)*H)
        for j in range(J):
            K=range(P+j*H,P+(j+1)*H)
            c=pair_coeff(I,K,weighted); m=moments(c)
            local_prim += m[5]/phi
            local_l2 += m[1]
    tag='weighted' if weighted else 'unweighted'
    print(tag)
    print(f' L1={M[0]:.6f} L2={M[1]:.6f} Ep={M[2]:.6f} Er={M[3]:.6f} Eq={M[4]:.6f}')
    print(f' primitive_sum={M[5]:.6f} primitive_normalized={M[5]/phi:.6f}')
    print(f' local_primitive_normalized_sum={local_prim:.6f} ratio_global/local={M[5]/phi/local_prim:.6f}')
    print(f' local_L2_sum={local_l2:.6f} global_L2/local_L2={M[1]/local_l2:.6f}')
