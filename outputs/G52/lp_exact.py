from fractions import Fraction as F
from itertools import combinations

THETA=F(7,32)
SUPPORTS=[(0,),(1,),(2,),(0,1),(0,2),(1,2)]

def solve_linear(A,b):
    n=len(b)
    M=[list(map(F,A[i]))+[F(b[i])] for i in range(n)]
    for col in range(n):
        pivot=next((r for r in range(col,n) if M[r][col]),None)
        if pivot is None: return None
        M[col],M[pivot]=M[pivot],M[col]
        z=M[col][col]
        M[col]=[v/z for v in M[col]]
        for r in range(n):
            if r!=col and M[r][col]:
                z=M[r][col]
                M[r]=[M[r][c]-z*M[col][c] for c in range(n+1)]
    return [M[i][-1] for i in range(n)]

def lp(nu,supp):
    idx={v:i for i,v in enumerate(supp)}; d=len(supp)
    cons=[]
    def add(coeff,b,name):
        cons.append(([F(coeff.get(v,0)) for v in supp],F(b),name))
    add({0:1},nu,'A')
    add({1:1,2:2},1-2*nu,'B')
    add({0:1,1:5,2:2},F(57,32)-nu,'C')
    add({0:16,1:73,2:39},32-23*nu,'D')
    for v in supp: add({v:-1},0,f'u{v+1}>=0')
    best=None; bestx=None; active=None
    for comb in combinations(range(len(cons)),d):
        sol=solve_linear([cons[i][0] for i in comb],[cons[i][1] for i in comb])
        if sol is None: continue
        if all(sum(a[j]*sol[j] for j in range(d))<=b for a,b,_ in cons):
            val=sum(sol)
            if best is None or val>best:
                best,bestx,active=val,sol,[cons[i][2] for i in comb]
    return best,bestx,active

def claimed(nu,supp):
    return {
      (0,):nu,
      (1,):F(57,160)-nu/F(5),
      (2,):F(1,2)-nu,
      (0,1):F(57,160)+3*nu/F(5),
      (0,2):F(1,2),
      (1,2):F(153,256)-7*nu/F(8),
    }[supp]

samples=[F(1,100),F(25,224),F(1,8),F(1,6),F(1,5),F(23,96),F(1,4),F(1,3)-F(1,1000)]
for nu in samples:
    print('nu=',nu,float(nu))
    vals=[]
    for s in SUPPORTS:
        b,x,a=lp(nu,s); c=claimed(nu,s)
        assert b==c,(nu,s,b,c,x,a)
        vals.append((b,s,a,x))
        print(' ',s,'T=',b,'active=',a,'x=',x)
    env=max(v[0] for v in vals)
    formula=max(F(153,256)-7*nu/F(8),F(1,2),F(57,160)+3*nu/F(5))
    assert env==formula
    print(' envelope',env,'formula',formula)

L=F(25,224); R=F(23,96)
assert F(153,256)-7*L/F(8)==F(1,2)
assert F(57,160)+3*R/F(5)==F(1,2)
print('left endpoint',L,'right endpoint',R)
print('bad window width',R-L)

# Exact slack of spectral D at the route-optimal B,C and A,C vertices.
# T23 vertex: u2=25/128+nu/4, u3=103/256-9nu/8.
# D RHS-LHS (multiplied-source form) = (525+672 nu)/256 >0.
# T12 vertex: u1=nu, u2=57/160-2nu/5.
# D RHS-LHS = 959/160 - 49 nu/5 >0 on 0<nu<1/3.
for nu in samples:
    d23=F(525,256)+F(672,256)*nu
    d12=F(959,160)-F(49,5)*nu
    assert d23>0 and d12>0
print('spectral D inactive on both envelope branches over sampled range; exact margins formulas verified positive on (0,1/3).')
