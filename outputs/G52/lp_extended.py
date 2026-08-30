"""Exact rational audit of the semiprime MainProp envelope on 0 < nu < 1/2."""
from fractions import Fraction as F
from itertools import combinations

SUPPORTS=[(0,),(1,),(2,),(0,1),(0,2),(1,2)]
L=F(25,224); R=F(23,96); H=F(103,256)

def solve_linear(A,b):
    n=len(b); M=[[F(x) for x in A[i]]+[F(b[i])] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        z=M[c][c]; M[c]=[x/z for x in M[c]]
        for r in range(n):
            if r!=c and M[r][c]:
                z=M[r][c]
                M[r]=[M[r][j]-z*M[c][j] for j in range(n+1)]
    return [M[i][-1] for i in range(n)]

def support_opt(nu,supp):
    cons=[]
    def add(d,b,name): cons.append(([F(d.get(v,0)) for v in supp],F(b),name))
    add({0:1},nu,'A')
    add({1:1,2:2},1-2*nu,'B')
    add({0:1,1:5,2:2},F(57,32)-nu,'C')
    add({0:16,1:73,2:39},32-23*nu,'D')
    for v in supp: add({v:-1},0,f'Z{v+1}')
    best=None
    for I in combinations(range(len(cons)),len(supp)):
        x=solve_linear([cons[i][0] for i in I],[cons[i][1] for i in I])
        if x is None: continue
        if all(sum(a[j]*x[j] for j in range(len(supp)))<=b for a,b,_ in cons):
            cand=(sum(x),x,tuple(cons[i][2] for i in I))
            if best is None or cand[0]>best[0]: best=cand
    return best

def exact_envelope(nu):
    vals=[support_opt(nu,s) for s in SUPPORTS]
    vals=[v for v in vals if v is not None]
    return max(v[0] for v in vals)

def formula(nu):
    if not (0<nu<F(1,2)): raise ValueError(nu)
    if nu<=L: return F(153,256)-F(7,8)*nu
    if nu<=R: return F(1,2)
    if nu<=H: return F(57,160)+F(3,5)*nu
    return 1-nu

for i in range(1,500):
    nu=F(i,1000)
    assert exact_envelope(nu)==formula(nu),(nu,exact_envelope(nu),formula(nu))

checks={F(1,4):F(81,160),F(1,3):F(89,160),F(2,5):F(477,800),H:F(153,256)}
for nu,want in checks.items(): assert exact_envelope(nu)==want

print('verified 499 exact rational grid points in (0,1/2)')
print('breakpoints:',L,R,H,F(1,2))
for nu in checks: print('nu=',nu,'Tmax=',exact_envelope(nu))
