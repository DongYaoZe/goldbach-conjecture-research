import cmath
import random


def energy_direct(slices):
    q = 0.0
    mtotal = 0.0
    diag = 0.0
    for vals in slices:
        # vals: list of (weight >=0, unit/contractive phase)
        mh = sum(w for w, z in vals)
        if mh == 0:
            continue
        ch = sum(w*z for w, z in vals)
        q += abs(ch)**2 / mh
        diag += sum(w*w for w, z in vals) / mh
        mtotal += mh
    return q, diag, mtotal


def bias_energy(slices):
    q = 0.0
    d = 0.0
    m = 0.0
    for vals in slices:
        mh = sum(w for w, z in vals)
        if mh == 0:
            continue
        probs = [w/mh for w,z in vals]
        bias = sum(p*z for p,(w,z) in zip(probs, vals))
        nu = 1.0 / sum(p*p for p in probs)
        q += mh * abs(bias)**2
        d += mh / nu
        m += mh
    return q,d,m

# 1. Exact slice-bias / participation identity on random weighted complex data.
rng = random.Random(1067)
for _ in range(500):
    slices=[]
    for h in range(rng.randint(1,12)):
        vals=[]
        for _ in range(rng.randint(1,15)):
            w=10**rng.uniform(-2,2)
            theta=rng.random()*2*3.141592653589793
            z=cmath.exp(1j*theta)
            vals.append((w,z))
        slices.append(vals)
    a=energy_direct(slices)
    b=bias_energy(slices)
    assert all(abs(x-y) <= 1e-9*max(1.0,abs(x),abs(y)) for x,y in zip(a,b)), (a,b)
print('PASS exact physical slice-bias and participation identities')

# 2. Bad-mass participation inequalities.
for _ in range(500):
    slices=[]
    for h in range(rng.randint(1,15)):
        vals=[]
        for _ in range(rng.randint(1,20)):
            w=10**rng.uniform(-3,3)
            vals.append((w,1.0+0j))
        slices.append(vals)
    _,D,M=bias_energy(slices)
    R=10**rng.uniform(0,1.2)
    bad=0.0
    for vals in slices:
        mh=sum(w for w,z in vals)
        probs=[w/mh for w,z in vals]
        nu=1.0/sum(p*p for p in probs)
        if nu<R:
            bad += mh
    assert D <= M/R + bad + 1e-9*max(1.0,M)
    assert bad <= R*D + 1e-9*max(1.0,M)
print('PASS aggregate bad-mass participation inequalities')

# 3. Diffuse weights are not sufficient: flat J-point slice, coherent phase.
for J in [2,5,17,101]:
    s=[[(1.0,1.0+0j) for _ in range(J)]]
    Q,D,M=bias_energy(s)
    assert abs(Q-M)<1e-10
    assert abs(D-M/J)<1e-10
print('PASS diffuse-but-coherent saturation: nu_eff=J while Q=M')

# 4. Diffuseness is not necessary for signed cancellation: two points, opposite phases.
s=[[(1.0,1.0+0j),(1.0,-1.0+0j)]]
Q,D,M=bias_energy(s)
assert abs(Q)<1e-12 and abs(D-1.0)<1e-12 and abs(M-2.0)<1e-12
print('PASS low-participation exact phase cancellation example')

# 5. Raw equal-interval determinant slices have one-point edge fibres.
for J in range(2,50):
    lengths=[J-abs(h) for h in range(-(J-1),J)]
    assert lengths[0]==1 and lengths[-1]==1 and max(lengths)==J
print('PASS raw C4 u=t+h geometry contains one-point edge fibres')

# 6. Unit-phase variance identity 1-|E z|^2 = (1/2)E|z-z'|^2.
for _ in range(500):
    n=rng.randint(1,20)
    ws=[10**rng.uniform(-2,2) for _ in range(n)]
    ps=[w/sum(ws) for w in ws]
    zs=[cmath.exp(1j*rng.random()*2*3.141592653589793) for _ in range(n)]
    b=sum(p*z for p,z in zip(ps,zs))
    pair=sum(ps[i]*ps[j]*abs(zs[i]-zs[j])**2 for i in range(n) for j in range(n))
    assert abs((1-abs(b)**2)-0.5*pair)<1e-10
print('PASS exact unit-phase pair-variance identity')

# 7. Direct shared-displacement diagonal/off-diagonal dichotomy is algebraic: O=Q-D.
# If Q<=eps M and D>2 eps M then O<-eps M, so an absolute-O<=eps M route is impossible.
for eps in [1e-1,1e-2,1e-3]:
    M=100.0
    D=10.0
    Q=eps*M/2
    O=Q-D
    if D>2*eps*M:
        assert O < -eps*M
print('PASS signed diagonal-compensation dichotomy')

print('ALL_G1067_DIAGNOSTIC_CHECKS_PASSED')
