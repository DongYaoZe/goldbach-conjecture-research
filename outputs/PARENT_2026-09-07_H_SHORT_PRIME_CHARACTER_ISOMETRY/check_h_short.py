import cmath, math, random

def chars(p):
    # multiplicative chars using a primitive root
    for g in range(2,p):
        vals=[]; x=1
        for k in range(p-1): vals.append(x); x=x*g%p
        if len(set(vals))==p-1: break
    log={x:k for k,x in enumerate(vals)}
    U=list(range(1,p))
    out=[]
    for j in range(p-1):
        out.append({x: cmath.exp(2j*math.pi*j*log[x]/(p-1)) for x in U})
    return out

p=101; S=[-20,-13,-7,-3,2,9,17]
random.seed(7)
a={h: complex(random.random(),random.random()) for h in S}
cs=chars(p)
F=[]; FG=[]
for j,ch in enumerate(cs):
    if j==0: continue
    f=sum(a[h]*ch[h%p].conjugate() for h in S)
    tau=sum(ch[y]*cmath.exp(2j*math.pi*y/p) for y in range(1,p))
    F.append(abs(f)**2)
    FG.append(abs(tau/(p-1)*f)**2)
energy=sum(abs(z)**2 for z in a.values())
exact=(p-1)*energy-abs(sum(a.values()))**2
assert abs(sum(F)-exact)<1e-8
assert abs(sum(FG)-p/(p-1)**2*exact)<1e-8
print('H_SHORT_CHARACTER_ISOMETRY_PASS')
print('raw_identity_error',abs(sum(F)-exact))
print('gauss_identity_error',abs(sum(FG)-p/(p-1)**2*exact))
