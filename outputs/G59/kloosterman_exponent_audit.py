from fractions import Fraction as F

# Exact exponent audit for the only relevant balanced-semiprime MainProp orientation
# Q=Q1=x^(1/4), R=1, S=Q2=x^(1/4), N=x^nu, M=x^(1-nu).

def frac(x):
    return f"{x} = {float(x):.12f}"

def pascadi_factor(nu):
    C=nu+F(1,4)
    d=F(1,4)
    MK=F(1,4)
    Y=2*nu-F(1,4)
    big=max(MK,Y); small=min(MK,Y)
    # Theorem 7.1, optimistic squarefree c=n*s0, d=f=s0
    terms=[d+3*big+small-3*C, d+2*big-2*C, d-2*d]
    return C,MK,Y,terms,max(terms)/6

def bp52_squarefree(nu):
    C=nu+F(1,4); MK=F(1,4); Y=2*nu-F(1,4)
    # choose better orientation by testing both M,N
    outs=[]
    for M,N in [(MK,Y),(Y,MK)]:
        t0=max(M,N)+M+N-2*C # c2=1
        t1=M/F(2)+(max(C,M+N)+max(C,2*N))/4-C+min(C-M,C/2)/4
        inside=max(2*N-2*C, N/F(2)+M+max(C,2*N)-F(5,2)*C)
        t2=inside/4
        outs.append((M,N,[t0,t1,t2],max(t0,t1,t2)/4))
    return min(outs,key=lambda t:t[3])

def bp55_general(nu):
    C=nu+F(1,4); MK=F(1,4); Y=2*nu-F(1,4)
    vals=[]
    for M,N in [(MK,Y),(Y,MK)]:
        e1=M/8+(max(C,M+N)+max(C,2*N))/16-C/4+min(C-M,C/2)/16
        e2=max(2*N-2*C, N/2+M+max(C,2*N)-F(5,2)*C)/16
        e3=max(M,N)/3-C/5
        e4=max(M/2+N/6,M/6+N/2)-F(7,18)*C
        e5=max(M,N)/15-C/15
        vals.append((M,N,[e1,e2,e3,e4,e5],max(e1,e2,e3,e4,e5)))
    return min(vals,key=lambda t:t[3])

def bp57(nu):
    C=nu+F(1,4); MK=F(1,4); Y=2*nu-F(1,4)
    vals=[]
    for M,N in [(MK,Y),(Y,MK)]:
        terms=[(M+N)/2-F(3,4)*C, N/2-C/2, M/2-C/4]
        vals.append((M,N,terms,max(terms)))
    return min(vals,key=lambda t:t[3])

for nu in [F(1,5),F(3,10)]:
    print(f"nu={frac(nu)}")
    C,MK,Y,terms,save=pascadi_factor(nu)
    print("  C",frac(C),"MK",frac(MK),"Y",frac(Y))
    print("  Pascadi T7.1 G exponents:",*[frac(t) for t in terms],"factor",frac(save))
    print("  BP T5.2 best:",bp52_squarefree(nu))
    print("  BP T5.5 general best:",bp55_general(nu))
    print("  BP T5.7 best:",bp57(nu))

nu=F(3,10)
B=nu; C=nu+F(1,4); Z=F(1,2); H=F(1,20); S=F(1,4); FF=F(1,20)
bnorm=((H+S)*0) # placeholder to keep variables named
# ||B_{z,y}||_2^2 <= (H*S)^2 F means exponent 2(Hexp+Sexp)+Fexp.
bnorm2=2*(H+S)+FF
bnorm=bnorm2/2
sumz=Z/2+bnorm
fixed_pref=(B+C)/2
baseline=C+fixed_pref+sumz
target=2*nu+3*S
print("nu=3/10 restored outer audit")
print("  ||B||_2 exponent",frac(bnorm),"sum_z ||B_z|| exponent",frac(sumz))
print("  per-c sqrt(BC) exponent",frac(fixed_pref))
print("  no-saving restored Woff exponent",frac(baseline))
print("  W4 target exponent",frac(target),"required delta",frac(baseline-target))
actual=baseline-F(1,60)
print("  Pascadi delta",frac(F(1,60)),"restored",frac(actual),"gap",frac(actual-target))
print("  hypothetical c^-1/12 delta",frac(C/12),"remaining gap",frac(baseline-C/12-target))
print("  hypothetical c^-1/32 delta",frac(C/32),"remaining gap",frac(baseline-C/32-target))

# Pascadi Cor 7.9 fixed q=s0 average: first branch and second branch.
q=d=F(1,4); f=q; M=F(7,20); N=F(1,4)
branch1=max(d+3*M+N-3*C, f+2*M-2*C, f-2*d)/6
branch2=max(d+3*M+N-q-2*C, f+2*M-q-C, f+q-2*d-C)/6
print("Cor 7.9 fixed-q branches",frac(branch1),frac(branch2),"chosen",frac(min(branch1,branch2)))
