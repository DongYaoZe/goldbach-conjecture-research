from __future__ import annotations
import math

LIMIT = 5000

def primes_upto(n: int):
    is_p = [True]*(n+1)
    is_p[0:2] = [False, False]
    for p in range(2, int(n**0.5)+1):
        if is_p[p]:
            for k in range(p*p, n+1, p):
                is_p[k] = False
    return [i for i in range(2,n+1) if is_p[i]], is_p

PRIMES, IS_PRIME = primes_upto(LIMIT)

def mobius(n: int) -> int:
    x=n; mu=1
    for p in PRIMES:
        if p*p>x: break
        if x%p==0:
            x//=p; mu=-mu
            if x%p==0: return 0
            while x%p==0: x//=p
        while x%p==0: x//=p
    if x>1: mu=-mu
    return mu

def von_mangoldt(n: int) -> float:
    if n < 2: return 0.0
    x=n
    for p in PRIMES:
        if p*p>x: break
        if x%p==0:
            while x%p==0: x//=p
            return math.log(p) if x==1 else 0.0
    return math.log(n)  # n prime

def divisors(n: int):
    out=[]
    for d in range(1, int(math.isqrt(n))+1):
        if n%d==0:
            out.append(d)
            if d*d!=n: out.append(n//d)
    return out

def Lambda2(n: int) -> float:
    return sum(mobius(d)*math.log(n/d)**2 for d in divisors(n))

def conv_LL(n: int) -> float:
    return sum(von_mangoldt(d)*von_mangoldt(n//d) for d in divisors(n))

max_err=0.0
for n in range(2, LIMIT+1):
    lhs=Lambda2(n)
    rhs=von_mangoldt(n)*math.log(n)+conv_LL(n)
    max_err=max(max_err, abs(lhs-rhs))
assert max_err < 1e-9, max_err

# Exact branch-shape diagnostics on P2 states.
semiprime_cases=0
square_cases=0
for i,r in enumerate(PRIMES):
    if r*r>LIMIT: break
    for q in PRIMES[i:]:
        n=r*q
        if n>LIMIT: break
        w=conv_LL(n)
        if r==q:
            square_cases += 1
            target=math.log(r)**2
        else:
            semiprime_cases += 1
            target=2*math.log(r)*math.log(q)
        assert abs(w-target) < 1e-9
for p in PRIMES:
    assert abs(conv_LL(p)) < 1e-12

# Root of the Hardy--Littlewood calibration equation:
# 4(1/2-sigma) = 3.9456 sigma(1-sigma).
def bisect(f,a,b,it=100):
    fa=f(a); fb=f(b)
    assert fa*fb<0
    for _ in range(it):
        m=(a+b)/2; fm=f(m)
        if fa*fm<=0: b=m; fb=fm
        else: a=m; fa=fm
    return (a+b)/2

req=lambda s: 3.9456*s*(1-s)
hl=lambda s: 4*(0.5-s)
bv=lambda s: 16*math.log(2*(1-s))
root_hl=bisect(lambda s: hl(s)-req(s), 0.01, 0.49)
root_bv=bisect(lambda s: bv(s)-req(s), 0.01, 0.49)

a_hl=1/(1-root_hl)
a_bv=1/(1-root_bv)

# Geometry conversion rho >= sigma <=> r >= q^{sigma/(1-sigma)};
# a = 1/(1-sigma), so a-1 = sigma/(1-sigma).
for s in (0.1, 0.2948956659367489, 0.4, 0.42, 0.4683364512490297):
    a=1/(1-s)
    assert abs((a-1)-s/(1-s)) < 1e-14

print(f'identity_cases={LIMIT-1} max_identity_error={max_err:.3e}')
print(f'distinct_semiprime_cases={semiprime_cases} square_cases={square_cases}')
print(f'HL_sigma={root_hl:.15f} HL_a={a_hl:.15f}')
print(f'BV_sigma={root_bv:.15f} BV_a={a_bv:.15f}')
print(f'HL_kappa={hl(root_hl):.15f} requirement={req(root_hl):.15f}')
print(f'BV_kappa={bv(root_bv):.15f} requirement={req(root_bv):.15f}')
print('checks=PASS')
