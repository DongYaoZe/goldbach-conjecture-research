#!/usr/bin/env python3
"""Dependency-free exact exponent audit for Goldbach child G50."""
from fractions import Fraction as F
from itertools import combinations

TH = F(7, 32)
NU = F(1, 5)

def constraints(rho):
    # Zero-epsilon closure of Lichtman MainProp at N=x^NU.
    return [
        ((F(1),F(0),F(0)), NU, "Q1<N"),
        ((F(0),F(1),F(2)), F(1)-2*NU, "N^2 Q2 Q3^2<x"),
        ((F(1),F(5),F(2)), F(2)-NU-TH*rho, "|a|^theta N Q1 Q2^5 Q3^2<x^2"),
        ((F(1),F(5)-2*TH,F(2)+2*TH), F(2)-NU-2*TH*NU,
         "(NQ3/Q2)^(2theta) N Q1 Q2^5 Q3^2<x^2"),
    ]

def feasible(x, cs):
    return all(sum(a[i]*x[i] for i in range(3)) <= b for a,b,_ in cs) and all(z >= 0 for z in x)

def max_total(support, rho):
    inds=sorted(support)
    cs=constraints(rho)
    rcs=[]
    for a,b,name in cs:
        rcs.append(([a[i] for i in inds], b, name))
    for j,i in enumerate(inds):
        aa=[F(0)]*len(inds); aa[j]=F(-1)
        rcs.append((aa,F(0),f"q{i+1}>=0"))
    verts=[]
    d=len(inds)
    for chosen in combinations(range(len(rcs)), d):
        if d == 1:
            aa=rcs[chosen[0]][0][0]; bb=rcs[chosen[0]][1]
            if aa == 0: continue
            y=[bb/aa]
        elif d == 2:
            a1,b1,_=rcs[chosen[0]]; a2,b2,_=rcs[chosen[1]]
            det=a1[0]*a2[1]-a1[1]*a2[0]
            if det == 0: continue
            y=[(b1*a2[1]-a1[1]*b2)/det, (a1[0]*b2-b1*a2[0])/det]
        else:
            raise AssertionError("semiprime support has at most two nontrivial slots")
        x=[F(0),F(0),F(0)]
        for j,i in enumerate(inds): x[i]=y[j]
        if feasible(x,cs):
            verts.append((sum(x),tuple(x),tuple(rcs[k][2] for k in chosen)))
    return max(verts, key=lambda z:z[0])

def exact_str(x):
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)

expected_rho1 = {
    (0,): F(1,5), (1,): F(253,800), (2,): F(3,10),
    (0,1): F(381,800), (0,2): F(1,2), (1,2): F(541,1280),
}
expected_rho0 = {
    (0,): F(1,5), (1,): F(9,25), (2,): F(3,10),
    (0,1): F(13,25), (0,2): F(1,2), (1,2): F(239,535),
}
for rho, expected in [(F(1),expected_rho1),(F(0),expected_rho0)]:
    print(f"rho={exact_str(rho)}")
    for support,want in expected.items():
        got,x,active=max_total(set(support),rho)
        assert got == want, (rho,support,got,want,x,active)
        print(f"  slots {tuple(i+1 for i in support)}: sup T={exact_str(got)} = {float(got):.12f}; x={tuple(exact_str(z) for z in x)}")

# General Q1-Q2 zero-slack maximum and threshold.
# s1<=NU and C gives s1+5s2<=2-NU-rho*TH, so
# T<= (2+3NU-rho*TH)/5 = 13/25 - 7rho/160.
rho_star=F(16,35)
formula=lambda rho: F(13,25)-F(7,160)*rho
assert formula(rho_star) == F(1,2)
print(f"rho threshold for Q1-Q2: {exact_str(rho_star)} = {float(rho_star):.12f}")

# Strict source-inequality counterexample for fixed/small residue rho=0.
eps=F(1,1000); s1=F(19,100); s2=F(63,200); s3=F(0); rho=F(0)
T=s1+s2+s3
assert T == F(101,200) and T > F(1,2)
checks = [
    ("A", s1, NU-eps),
    ("B", 2*NU+s2+2*s3, F(1)-8*eps),
    ("C", rho*TH+NU+s1+5*s2+2*s3, F(2)-15*eps),
    ("D", 2*TH*(NU+s3-s2)+NU+s1+5*s2+2*s3, F(2)-15*eps),
]
print(f"strict counterexample eps={exact_str(eps)}, rho=0, (s1,s2,s3)=({exact_str(s1)},{exact_str(s2)},0), T={exact_str(T)}")
for name,lhs,rhs in checks:
    assert lhs < rhs, (name,lhs,rhs)
    print(f"  {name}: {exact_str(lhs)} < {exact_str(rhs)}")

# Goldbach rho=1: every one- or two-slot integer support has zero-slack sup <=1/2.
for support in [(0,),(1,),(2,),(0,1),(0,2),(1,2)]:
    assert max_total(set(support),F(1))[0] <= F(1,2)
print("PASS: exact rational audit assertions all hold.")
