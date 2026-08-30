from fractions import Fraction as F

# G297 exact exponent checker.
# It certifies the polygon twice:
#   (S) using Wright Theorem 2.1 exactly as DISPLAYED on arXiv v2 p.4;
#   (P) using the stronger term that appears in Wright's proof (p.7) and
#       is consistent with the Bettin-Chandee Section-6 pre-simplified C1 bound.
# The two versions differ only in term T3 and have the same binding T5 face.

vertices=[(F(1,2),F(0)),(F(6,11),F(0)),(F(1,2),F(1,4))]

# Common post-base/conductor rows before H=M0:
# name, Hpow, Cpow, M0pow.
common = {
    "T1": (F(5,4), F(3,4), F(-3,8)),
    "T2": (F(5,4), F(1,2), F(-1,8)),
    "T4": (F(11,10), F(11,20), F(-1,10)),
    "T5": (F(5,4), F(1,4), F(1,8)),
}
# Wright displayed theorem has A_W^(-1/20) in T3.
T3_statement=(F(6,5), F(17,20), F(-2,5))
# Wright proof final normalization has A_W^(-3/10) in T3.
T3_proof=(F(19,20), F(17,20), F(-2,5))


def ledger(t3):
    rows=[("T1",*common["T1"]),("T2",*common["T2"]),("T3",*t3),("T4",*common["T4"]),("T5",*common["T5"])]
    out=[]
    for name,h,c,m in rows:
        assert h>0
        a=h+m                 # set H=M0
        g=c
        s=F(1,4)+a+g          # d exponent incl K^(1/4)
        assert s>1
        out.append((name,a,g,s,h))
    return out

for tag,t3 in [("DISPLAYED THEOREM",T3_statement),("PROOF-STRONG",T3_proof)]:
    print("\n==",tag,"==")
    led=ledger(t3)
    for name,a,g,s,h in led:
        ps=[F(1,4)+a*al+g*ga for al,ga in vertices]
        print(name,"Aexp",a,"Yexp",g,"dexp",s,"Hpow",h,"max_p",max(ps))
    assert max(F(1,4)+led[4][1]*al+led[4][2]*ga for al,ga in vertices)==1
    for row in led[:4]:
        _,a,g,_,_=row
        assert max(F(1,4)+a*al+g*ga for al,ga in vertices)<1

# Explicit saving inequalities for the DISPLAYED theorem.
conds_statement={
    "T1":(7,6,6),
    "T2":(9,4,6),
    "T3":(16,17,15),
    "T4":(20,11,15),
    "T5":(11,2,6),
}
print("\nDisplayed-theorem affine conditions on closed candidate triangle:")
for name,(u,v,rhs) in conds_statement.items():
    mx=max(u*a+v*g for a,g in vertices)
    print(name,"max lhs",mx,"rhs",rhs)
    if name=="T5": assert mx==rhs
    else: assert mx<rhs

# Auxiliary hypotheses: AY<X, Y<A on the whole closed triangle.
assert max(a+g for a,g in vertices)==F(3,4)<1
assert max(g-a for a,g in vertices)<0

print("\nCERTIFIED from the weaker DISPLAYED theorem itself:")
print("11 alpha + 2 gamma < 6 is the unique binding face.")
print("If 11 alpha+2 gamma <= 6-delta, T5 <= X^(1-delta/8).")
print("The proof-strong T3 only improves a nonbinding term.")
