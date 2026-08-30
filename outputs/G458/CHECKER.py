from fractions import Fraction
from math import gcd

# G458 exact/rational checker: algebraic evidence only.

def invmod(a,m):
    return pow(a,-1,m)

# Rational exponent ledger.
a=Fraction(1,2)
E1=lambda a,n: Fraction(15,8)*a+Fraction(5,4)*n
E2=lambda a,n: Fraction(19,10)*a+n
E3=lambda a,n: Fraction(17,9)*a+Fraction(7,6)*n

# Corner of E2=1 and E3=1.
ac=Fraction(30,59); nc=Fraction(2,59)
assert E2(ac,nc)==1 and E3(ac,nc)==1
assert E1(ac,nc)<1
assert Fraction(10,19)-Fraction(17,33)==Fraction(7,627)
assert (Fraction(18)-34*Fraction(1,2))/21==Fraction(1,21)
assert (Fraction(10)-19*Fraction(17,33))/10==Fraction(7,330)

# Witness outside old Route166, inside Irving.
aw=Fraction(13,25); nw=Fraction(1,100)
assert 33*aw+36*nw>17
assert E1(aw,nw)==Fraction(79,80)
assert E2(aw,nw)==Fraction(499,500)
assert E3(aw,nw)==Fraction(1789,1800)

# Redundancy and theorem-range checks on a rational grid inside the effective polygon.
count_grid=0
for ai in range(501,527):
    a=Fraction(ai,1000)
    for ni in range(1,55):
        n=Fraction(ni,1000)
        if 19*a+10*n < 10 and 34*a+21*n < 18:
            count_grid += 1
            assert 15*a+10*n < 8
            assert a > 2*n  # Irving x >= Q^(2/3)
            assert a+n < 1
            assert n < a

# Exact theorem-facing CRT-main-phase to Irving orientation on finite prime samples.
# Starting from the already-certified Route166 main reciprocal term
#   C * inv(p1*s2 mod q) / q, q=s1*p2,
# verify it is exactly
#   a(q) * inv(p1 mod q) / q,
# with a(q)=C*inv(s2 mod q) (mod q).
# This deliberately does not reinterpret the separate flat CRT term.

def primes_upto(n):
    out=[]
    for x in range(2,n+1):
        if all(x%p for p in range(2,int(x**0.5)+1)):
            out.append(x)
    return out

ps=primes_upto(47)
crt_cases=0
for d in [1,2,3,5,7]:
    for s1 in ps:
        for s2 in ps:
            if s1==s2 or (s1-s2)%d: continue
            if s1<=d or s2<=d: continue
            for p1 in ps:
                for p2 in ps:
                    if p1==p2: continue
                    if min(p1,p2)<=max(s1,s2): continue
                    q=s1*p2
                    if gcd(p1*s2,q)!=1: continue
                    for Np in [1,11,13,17,19,23,29]:
                        C=Np*((s1-s2)//d)
                        lhs=(C*invmod((p1*s2)%q,q))%q
                        a=(C*invmod(s2%q,q))%q
                        rhs=(a*invmod(p1%q,q))%q
                        assert lhs==rhs
                        crt_cases += 1
                        if crt_cases>=5000: break
                    if crt_cases>=5000: break
                if crt_cases>=5000: break
            if crt_cases>=5000: break
        if crt_cases>=5000: break
    if crt_cases>=5000: break

print(f"OK: rational Irving polygon checks on {count_grid} strict grid cells")
print(f"OK: corner={ac},{nc}; right endpoint=10/19; old/new width=7/627")
print(f"OK: witness (13/25,1/100) exponents={E1(aw,nw)},{E2(aw,nw)},{E3(aw,nw)}")
print(f"OK: exact Route166 main reciprocal phase -> q=s1*p2 Irving orientation on {crt_cases} finite cases")
