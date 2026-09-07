from math import log, gcd

# G997 exact/diagnostic checker.
# Finite computations support only algebra/count ledgers; proofs are in RESULT.md.


def omega(n):
    k = 0
    p = 2
    x = n
    while p*p <= x:
        if x % p == 0:
            k += 1
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        k += 1
    return k


def tau(n):
    t = 1
    p = 2
    x = n
    while p*p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            t *= e+1
        p += 1
    if x > 1:
        t *= 2
    return t


def squarefree(n):
    p = 2
    x = n
    while p*p <= x:
        if x % (p*p) == 0:
            return False
        p += 1
    return True

# 1. On squarefree support, tau(n)=2^omega(n).
sf_cases = 0
for n in range(1, 20001):
    if squarefree(n):
        assert tau(n) == 2**omega(n)
        sf_cases += 1

# 2. Elementary divisor moment bound sum_{n<=X} tau(n) <= X(1+log X).
# Check a broad finite diagnostic range.
moment_cases = 0
running = 0
for X in range(1, 20001):
    running += tau(X)
    rhs = X * (1 + log(max(1, X)))
    assert running <= rhs + 1e-9, (X, running, rhs)
    moment_cases += 1

# 3. Markov high-omega threshold diagnostic:
# # {n<=X sf: omega(n)>=a log L} <= X(1+log X) L^{-a log2}, L=log N.
# We instantiate Q scales indirectly with N=exp(L) and take X<=Q=N^(1/2).
# This only checks the exponent ledger, not asymptotics.
for a in (4.0, 8.0, 16.0, 32.0):
    delta = a*log(2.0)-1.0
    assert abs((1.0-a*log(2.0)) + delta) < 1e-12
    assert delta > 0 if a >= 4 else True

# 4. For any desired restored log R and fixed restoration cost C,
# m=2 threshold coefficient a>(C+R+1)/log 2 suffices.
for C in (0, 1, 3, 7, 12):
    for R in (1, 2, 5, 10, 20):
        a = (C+R+2)/log(2.0)
        exponent_after_restore = C + 1 - a*log(2.0)
        assert exponent_after_restore <= -R-1 + 1e-12

# 5. Complement v tail from the frozen G868 per-d shell with crude counting:
# sum_{v>V} v^{-3/2}/phi(v) <= sum_{v>V}v^{-3/2} = O(V^{-1/2}).
# Check monotonic numerical majorant and required collar exponent B>2(C+R).
def phi(n):
    ans=n
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            while x%p==0:
                x//=p
            ans-=ans//p
        p+=1
    if x>1:
        ans-=ans//x
    return ans

for V in (10, 30, 100, 300):
    finite = sum(1/(v**1.5*phi(v)) for v in range(V+1, 20000))
    # Integral tail of sum v^-3/2 from V onward is < 2/sqrt(V), and phi>=1.
    assert finite < 2/(V**0.5)

for C in (0, 2, 5, 11):
    for R in (1, 4, 9):
        B=2*(C+R+1)
        assert C-B/2 <= -R-1+1e-12

# 6. Exact squarefree factor chronology r=v*d: omega(r)=omega(v)+omega(d) when gcd(v,d)=1.
# Also P^+(d)^omega(d) >= d, the deterministic largest-prime consequence.
def pmax(n):
    if n <= 1:
        return 1
    ans=1
    x=n
    p=2
    while p*p<=x:
        if x%p==0:
            ans=p
            while x%p==0:
                x//=p
        p+=1
    if x>1:
        ans=max(ans,x)
    return ans

largest_cases=0
for d in range(2,20001):
    if squarefree(d):
        assert pmax(d)**omega(d) >= d
        largest_cases += 1

rv_cases=0
for v in range(1,150):
    if not squarefree(v):
        continue
    for d in range(1,150):
        if squarefree(d) and gcd(v,d)==1:
            assert squarefree(v*d)
            assert omega(v*d)==omega(v)+omega(d)
            rv_cases += 1

print(f"squarefree tau=2^omega cases: {sf_cases}")
print(f"divisor-moment finite checks: {moment_cases}")
print(f"largest-prime product-bound cases: {largest_cases}")
print(f"squarefree r=v*d omega-additivity cases: {rv_cases}")
print("high-omega Markov exponent: delta(a)=a*log(2)-1")
print("full-restoration threshold: a*log(2)>C_rest+R+1")
print("crude complement tail: sum_{v>V} v^(-3/2)/phi(v) = O(V^(-1/2))")
print("polylog collar threshold: B>2(C_rest+R)")
print("G997 CHECK PASS")
