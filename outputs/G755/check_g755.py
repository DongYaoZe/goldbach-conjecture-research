from math import gcd

# G755 hostile exact finite diagnostics. These checks are diagnostic only;
# the RESULT contains the proofs.

def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out

def vp(n,p):
    e=0
    while n % p == 0 and n:
        e += 1
        n //= p
    return e

def rad(n):
    r=1
    for p in factor(n): r*=p
    return r

def is_squarefree(n):
    return all(e==1 for e in factor(n).values())

def mu(n):
    f=factor(n)
    if any(e>1 for e in f.values()): return 0
    return -1 if len(f)%2 else 1

def liouville(n):
    return -1 if sum(factor(n).values())%2 else 1

def divisors(n):
    ds=[1]
    for p,e in factor(n).items():
        ds=[d*p**j for d in ds for j in range(e+1)]
    return sorted(ds)

def chi_real(q,n):
    n %= q
    if gcd(n,q) != 1:
        return 0
    if q == 4:
        return 1 if n % 4 == 1 else -1
    if q == 8:
        return 1 if n % 8 in (1,7) else -1
    # Legendre symbol for odd prime q used by this diagnostic.
    x=pow(n,(q-1)//2,q)
    return 1 if x==1 else -1

def sigma(r):
    if r==1: return 1
    if r==2: return -1
    raise ValueError(r)

def Pperp_of(B,C):
    out=1
    for p in factor(C):
        if B%p: out*=p
    return out

def S_of(B,C,d):
    out=1
    for p in factor(d):
        if vp(C,p)==1: out*=p
    return out

def good_hs(B,C):
    return [h for h in divisors(rad(C)) if is_squarefree(gcd(B*h,C))]

def E_set(B,C,z,q0):
    d=gcd(B,C)
    if not is_squarefree(d): return []
    Pp=Pperp_of(B,C)
    R=C-B*z
    if R<=0: return []
    ans=[]
    for e in divisors(gcd(z,Pp)):
        g=d*e
        if C%g or (B*z)%g: continue
        r=q0//gcd(q0,C//g)
        if r not in (1,2): continue
        if gcd(R//g,g)!=1: continue
        if gcd((B*z)//g,q0)!=1: continue
        ans.append(e)
    return ans

def refined_support(B,C,z,q0):
    d=gcd(B,C)
    if not is_squarefree(d): return []
    Pp=Pperp_of(B,C)
    R=C-B*z
    if R<=0: return []
    qrad=rad(q0)
    eq=gcd(gcd(z,Pp),qrad)
    g0=d*eq
    if C%g0 or (B*z)%g0: return []
    r=q0//gcd(q0,C//g0)
    if r not in (1,2): return []
    if gcd(R//g0,g0)!=1: return []
    if gcd((B*z)//g0,q0)!=1: return []
    Pfree=1
    for p in factor(Pp):
        if q0%p: Pfree*=p
    K=1
    for p in factor(gcd(z,Pfree)):
        if vp(R,p)==1: K*=p
    return [eq*f for f in divisors(K)]

def A_weight(B,C,z,h):
    w=z//h
    # Arbitrary signed localizer stand-in. Equality must hold for every A_h(w).
    return ((17*h + 13*w + 5*B + 3*C + 7*z) % 19) - 9

param_cases=0
support_cases=0
coeff_cases=0
forced_conductor_cases=0
global_gate_nonempty=0
non_squarefree_empty=0

qvals=[3,4,5,7,8,11]
for B in range(1,36):
  for C in range(2,72):
    d=gcd(B,C)
    hs=good_hs(B,C)
    if not is_squarefree(d):
        assert not hs
        non_squarefree_empty += 1
        continue
    Pp=Pperp_of(B,C)
    S=S_of(B,C,d)
    expected=sorted(e*a for e in divisors(Pp) for a in divisors(S))
    assert sorted(hs)==expected
    for h in hs:
        g=gcd(B*h,C)
        t=g//h
        e=g//d
        a=h//e
        assert h==e*a and g==d*e and t==d//a
        param_cases += 1

    for q0 in qvals:
      for z in range(1, min(45,(C-1)//B if B<C else 0)+1):
        R=C-B*z
        if R<=0: continue
        E=E_set(B,C,z,q0)
        if E:
            rd=q0//gcd(q0,C//d)
            assert rd in (1,2)
            assert gcd(B//d,q0)==1
            global_gate_nonempty += 1
        Er=refined_support(B,C,z,q0)
        assert E==Er, (B,C,z,q0,E,Er)
        support_cases += 1

        # Forced-conductor state: e intersects rad(q0) exactly in gcd(z,Pperp,rad(q0)).
        eq=gcd(gcd(z,Pp),rad(q0))
        for e in E:
            assert gcd(e,rad(q0))==eq
            for p in factor(eq):
                assert vp(z,p)==1
            forced_conductor_cases += 1

        # Original G705 fixed-z bare outer coefficient with arbitrary signed A_h.
        orig=0
        for h in hs:
            if z%h: continue
            g=gcd(B*h,C)
            t=g//h
            if C%g or (B*z)%g: continue
            r=q0//gcd(q0,C//g)
            if r not in (1,2): continue
            if gcd(R//g,g)!=1: continue
            ch=chi_real(q0,-B//t)*chi_real(q0,z//h)
            orig += liouville(z)*sigma(r)*mu(g)*g*ch*A_weight(B,C,z,h)

        # G733 compression via e and B_e.
        comp=0
        for e in E:
            g=d*e
            r=q0//gcd(q0,C//g)
            Be=0
            for a in divisors(S):
                h=e*a
                if z%h==0:
                    Be += A_weight(B,C,z,h)
            comp += liouville(z)*sigma(r)*mu(g)*g*chi_real(q0,-(B*z)//g)*Be
        assert orig==comp, (B,C,z,q0,orig,comp,E)

        # G755 refined factorization: conductor part forced; only nonconductor f cube remains.
        ref=0
        if E:
            eq=gcd(gcd(z,Pp),rad(q0))
            g0=d*eq
            r0=q0//gcd(q0,C//g0)
            basechi=chi_real(q0,-(B*z)//g0)
            inner=0
            for e in E:
                assert e%eq==0
                f=e//eq
                Be=0
                for a in divisors(S):
                    h=e*a
                    if z%h==0:
                        Be += A_weight(B,C,z,h)
                inner += mu(f)*chi_real(q0,f)*f*Be
            ref=liouville(z)*sigma(r0)*mu(g0)*g0*basechi*inner
        assert orig==ref, (B,C,z,q0,orig,ref,E)
        coeff_cases += 1

print('G755 parametrization cases:', param_cases)
print('G755 non-squarefree-d empty cells:', non_squarefree_empty)
print('G755 exact E(z) factorization cases:', support_cases)
print('G755 forced conductor-state rows:', forced_conductor_cases)
print('G755 nonempty states satisfying global conductor gates:', global_gate_nonempty)
print('G755 arbitrary-localizer coefficient identities:', coeff_cases)
print('G755 HOSTILE CHECK PASS')


