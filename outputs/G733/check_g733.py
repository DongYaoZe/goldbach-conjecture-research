from math import gcd

# G733 exact finite diagnostics only. The displayed RESULT proofs, not this script,
# establish the infinite/algebraic statements.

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

def rad(n):
    r = 1
    for p in factor(n):
        r *= p
    return r

def is_squarefree(n):
    return all(e == 1 for e in factor(n).values())

def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1

def liouville(n):
    return -1 if sum(factor(n).values()) % 2 else 1

def divisors(n):
    ds = [1]
    for p,e in factor(n).items():
        ds = [d*(p**j) for d in ds for j in range(e+1)]
    return sorted(ds)

def tau(n):
    ans = 1
    for e in factor(n).values():
        ans *= e+1
    return ans

def vp(n,p):
    e=0
    while n%p==0:
        e+=1
        n//=p
    return e

param_cases = 0
empty_cells = 0
char_argument_cases = 0
target_switch_cases = 0
count_cases = 0

for B in range(1, 81):
    for C in range(1, 101):
        d = gcd(B,C)
        rC = rad(C)
        hs = divisors(rC)
        good_h = []
        for h in hs:
            g = gcd(B*h, C)
            if is_squarefree(g):
                good_h.append(h)
        if not is_squarefree(d):
            assert not good_h, (B,C,d,good_h)
            empty_cells += 1
            continue

        # Pperp: target primes not dividing B. S: shared primes whose C-adic exponent is exactly one.
        Pperp = 1
        for p in factor(C):
            if B % p != 0:
                Pperp *= p
        S = 1
        for p in factor(d):
            if vp(C,p) == 1:
                S *= p
        assert gcd(Pperp,S) == 1

        expected_h = sorted(e*a for e in divisors(Pperp) for a in divisors(S))
        assert sorted(good_h) == expected_h, (B,C,d,Pperp,S,good_h,expected_h)

        for h in good_h:
            g = gcd(B*h,C)
            t = g//h
            e = g//d
            a = h//e
            assert h == e*a
            assert Pperp % e == 0
            assert S % a == 0
            assert g == d*e
            assert t == d//a
            assert B % t == 0
            assert gcd(h,t) == 1
            param_cases += 1

            # z must be a multiple of h in the Route361 compression.
            for n in range(1, 9):
                z = h*n
                # Exact character-argument compression, before applying any Dirichlet character.
                lhs_arg = (-B//t) * (z//h)
                rhs_arg = -(B*z)//g
                assert lhs_arg == rhs_arg, (B,C,h,g,t,z,lhs_arg,rhs_arg)
                char_argument_cases += 1

                # Reindex z=e*y: the Liouville x Mobius sign loses all e-parity.
                y = z//e
                assert liouville(z)*mu(g) == mu(d)*liouville(y)
                target_switch_cases += 1

        # Exact row-state count and universal harmonic average bound.
        H0 = Pperp*S
        for Z in (10, 25, 60):
            exact_total = 0
            raw_total = 0
            for z in range(1,Z+1):
                c1 = sum(1 for h in divisors(H0) if z % h == 0)
                c2 = sum(1 for h in good_h if z % h == 0)
                assert c1 == c2
                exact_total += c1
                raw_total += sum(tau(z//h) for h in good_h if z % h == 0)
            harmonic = sum(1/k for k in range(1,Z+1))
            assert exact_total <= Z*harmonic + 1e-9
            assert raw_total <= Z*harmonic*harmonic + 1e-9
            count_cases += 1

print(f"squarefree-g parametrization cases: {param_cases}")
print(f"non-squarefree gcd(B,C) empty cells checked: {empty_cells}")
print(f"character-argument compression cases: {char_argument_cases}")
print(f"target-factor Liouville/Mobius switch cases: {target_switch_cases}")
print(f"average row/raw-complexity bounds checked: {count_cases}")
print("G733 CHECK PASS")
