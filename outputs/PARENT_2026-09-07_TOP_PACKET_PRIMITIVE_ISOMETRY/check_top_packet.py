import cmath, math
from itertools import product

# Build the primitive-character Gauss matrix for m=15=3*5.
def units(m):
    return [x for x in range(1,m) if math.gcd(x,m)==1]

def dlog_table(p, g):
    out={1:0}; x=1
    for k in range(1,p-1):
        x=(x*g)%p; out[x]=k
    return out

def primitive_root(p):
    for g in range(2,p):
        seen=set(); x=1
        for _ in range(p-1):
            seen.add(x); x=x*g%p
        if len(seen)==p-1: return g
    raise ValueError(p)

def chi_value(x, m, local):
    v=1+0j
    for p,a in local:
        xp=x%p
        dl=dlog_table(p, primitive_root(p))[xp]
        v*=cmath.exp(2j*math.pi*a*dl/(p-1))
    return v

def gauss(m, local):
    return sum(chi_value(y,m,local)*cmath.exp(2j*math.pi*y/m) for y in units(m))

m=15; U=units(m); local_choices=[1,2] # a=1 for p=3, a=1,2,3 for p=5 below
chars=list(product([1],[1,2,3]))
M=[]
for x in U:
    row=[]
    for y in U:
        z=0j
        for a3,a5 in chars:
            loc=[(3,a3),(5,a5)]
            z += gauss(m,loc)*chi_value(x,m,loc)*chi_value(y,m,loc).conjugate()
        row.append(z/len(U))
    M.append(row)
# Gram eigenvalues via direct Hermitian matrix power iteration-free numpy is available in standard runtime.
import numpy as np
A=np.array(M,dtype=complex)
sv=np.linalg.svd(A,compute_uv=False)
sv=sorted([float(x) for x in sv], reverse=True)
target=math.sqrt(m)
assert sum(abs(x-target)<1e-8 for x in sv)==3
assert sum(x<1e-8 for x in sv)==5
print('TOP_PACKET_SPECTRUM_PASS')
print('nonzero singular value', target, 'multiplicity 3; zero multiplicity 5')

