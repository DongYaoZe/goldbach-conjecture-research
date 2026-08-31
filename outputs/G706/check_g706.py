from fractions import Fraction
from math import gcd


def inv(a,m):
    return pow(a,-1,m)

# 1. exact constant local projection for odd low primes
for ell in [3,5,7,11,13,17,19]:
    for c in [1,2,3,5,6,10,15]:
        vals=[]
        for a1 in range(ell):
            for a2 in range(ell):
                if a1==0 and a2==0:
                    continue
                if c % ell == 0:
                    # (AB,C)=1 forces both material slopes units.
                    if a1==0 or a2==0:
                        continue
                    sig=Fraction(ell,ell-1)
                else:
                    if a1==0 or a2==0:
                        sig=Fraction(ell,ell-1)
                    else:
                        sig=Fraction(ell*(ell-2),(ell-1)**2)
                vals.append(sig)
        avg=sum(vals,Fraction(0,1))/len(vals)
        want=Fraction(ell,ell-1) if c%ell==0 else Fraction(ell*ell,ell*ell-1)
        assert avg==want,(ell,c,avg,want)

# 2. exact reciprocal-phase collapse on incidence h2*q1-h1*q2=k*n
phase_cases=0
for n in [101,103,107,109]:
    N=2*1009*1013  # arbitrary fixed target, only modular/rational algebra matters
    for q1 in range(17,45):
        if gcd(q1,n)>1: continue
        for q2 in range(19,49):
            if gcd(q2,n)>1: continue
            for k in [-3,-2,-1,1,2,3]:
                for h1 in range(-25,26):
                    num=h1*q2+k*n
                    if num%q1: continue
                    h2=num//q1
                    if h2==0: continue
                    # incidence orientation: h2 q1 - h1 q2 = k n
                    assert h2*q1-h1*q2==k*n
                    # product of modular phases is trivial modulo n
                    expo=(-N*h1*inv(q1,n)+N*h2*inv(q2,n))%n
                    assert expo==0,(n,q1,q2,k,h1,h2,expo)
                    # archimedean phase exponent after conjugating copy 2
                    lhs=Fraction(N,n)*(Fraction(h1,q1)-Fraction(h2,q2))
                    rhs=Fraction(-N*k,q1*q2)
                    assert lhs==rhs,(lhs,rhs)
                    phase_cases+=1
assert phase_cases>100

# 3. swap is Hermitian on the surviving phase: k -> -k conjugates exponent
for q1 in [101,127,149]:
    for q2 in [103,131,151]:
        for k in [1,2,3,5]:
            f=Fraction(-k,q1*q2)
            fswap=Fraction(-(-k),q2*q1)
            assert fswap==-f

# 4. dyadic slow-phase range. If Q<=q_i<=2Q and N=Q^2,
#    |N k/(q1 q2)| lies between |k|/4 and |k|.
for Q in [50,100,250]:
    N=Q*Q
    for k in [1,2,3,7]:
        vals=[Fraction(N*k,q1*q2) for q1 in [Q,2*Q] for q2 in [Q,2*Q]]
        assert max(vals)==Fraction(k,1)
        assert min(vals)==Fraction(k,4)
        assert max(vals)-min(vals)==Fraction(3*k,4)

# 5. bounded c=k/e fibres when e|k.
for Kmax in [4,6,8,12]:
    cs=set()
    pairs=[]
    for k in range(-Kmax,Kmax+1):
        if k==0: continue
        for e in range(1,abs(k)+1):
            if k%e==0:
                c=k//e
                cs.add(c); pairs.append((k,e,c))
    assert all(c!=0 for c in cs)
    assert len(cs)<=2*Kmax

print('G706 CHECK PASS')
print('constant local projections: PASS')
print('exact reciprocal phase-collapse cases:',phase_cases)
print('incidence phase = exp(-2pi i N k/(q1 q2)): PASS')
print('swap k->-k conjugation: PASS')
print('dyadic target-phase total argument variation <= 3|k|/4: PASS')
print('bounded c=k/e fibre count: PASS')
