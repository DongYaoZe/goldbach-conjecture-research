import cmath, math, random

# 1. Exact four-corner logarithmic identity.
for _ in range(5000):
    L = random.uniform(-5, 20)
    a = random.uniform(0.1, 6)
    b = random.uniform(0.1, 6)
    K = [complex(random.uniform(-3,3), random.uniform(-3,3)) for _ in range(4)]
    K00,K10,K01,K11 = K
    lhs = L*K00 - (L+a)*K10 - (L+b)*K01 + (L+a+b)*K11
    rhs = L*(K00-K10-K01+K11) + a*(K11-K10) + b*(K11-K01)
    assert abs(lhs-rhs) < 1e-10

# Covariant coefficient implies exact cancellation.
for _ in range(1000):
    L = random.uniform(-5, 20)
    a = random.uniform(0.1, 6)
    b = random.uniform(0.1, 6)
    K = complex(random.uniform(-3,3), random.uniform(-3,3))
    val = L*K - (L+a)*K - (L+b)*K + (L+a+b)*K
    assert abs(val) < 1e-10

# 2. G672 ratio-gate toggle covariance algebra.
# Source comparison uses d/e vs E0^2/Y; moving p d->e gives both p^-2.
for _ in range(2000):
    d = random.uniform(1,100)
    e = random.uniform(1,100)
    E0 = random.uniform(1,100)
    Y = random.uniform(1,100)
    p = random.uniform(1.1,10)
    lhs_ratio = (d/p)/(e*p)
    rhs_scale = (E0/p)**2/Y
    assert abs(lhs_ratio/(d/e) - 1/p**2) < 1e-12
    assert abs(rhs_scale/(E0**2/Y) - 1/p**2) < 1e-12

# 3. Finite verification of large-prime-factor union bound.
primes = [2,3,5,7,11,13,17,19]
for _ in range(500):
    S = random.sample(primes, random.randint(1,len(primes)))
    P = random.choice(S)
    total = 0.0
    n = len(S)
    for mask in range(1,1<<n):
        q=1; w=0; has=False
        for i,p in enumerate(S):
            if mask>>i & 1:
                q*=p; w+=1
                if p>=P: has=True
        if has:
            total += 2**w/q
    prod = math.prod(1+2/p for p in S)
    ub = 2*prod*sum(1/p for p in S if p>=P)
    assert total <= ub + 1e-12

# 4. q=6 material multiplier is not identically zero.
def C_pr(tau, logk, p=2, r=3):
    q=p*r
    Z=(1-cmath.exp(2j*tau*math.log(p)))*(1-cmath.exp(2j*tau*math.log(r)))
    # analytic derivative of Z
    ep=cmath.exp(2j*tau*math.log(p)); er=cmath.exp(2j*tau*math.log(r))
    Zp=(-2j*math.log(p)*ep)*(1-er) + (1-ep)*(-2j*math.log(r)*er)
    return cmath.exp(-1j*tau*math.log(q))*(logk*Z + Zp/(2j))
assert abs(C_pr(1.0, 10.0)) > 1e-6

print('G1063 CHECKER PASS')
print('four-corner affine/log identity PASS')
print('ratio-gate toggle covariance PASS')
print('large-prime-factor union bound PASS')
print('q=6 fixed-frequency nonvanishing PASS')
