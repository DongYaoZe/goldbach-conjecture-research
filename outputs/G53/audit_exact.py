from fractions import Fraction as F
from itertools import combinations, product

th = F(7,32)
nu = F(2,5)
T = F(1,2)

# Part I: all nonempty subproducts of five x^(1/5) variables.
# Sizes 1..4 give the 30 oriented nontrivial bilinear splits; size 5 is the
# degenerate all-on-one-side case and is audited separately.
vars_ = range(5)
by_size = {s: [] for s in range(1,6)}
for s in range(1,6):
    for S in combinations(vars_, s):
        by_size[s].append(S)
assert [len(by_size[s]) for s in range(1,6)] == [5,10,10,5,1]
# MainProp B already forces 2 nu < 1 even if Q2=Q3=1.
assert F(1,5) < F(1,2) and F(2,5) < F(1,2)
assert not (F(3,5) < F(1,2)) and not (F(4,5) < F(1,2)) and not (F(1,1) < F(1,2))
# Complementing sizes 3 and 4 gives sizes 2 and 1. For size 5 the swapped
# side has exponent 0; then A would require Q1 < x^(-eps), impossible for Q1>=1.
assert F(1,1)-F(3,5) == F(2,5)
assert F(1,1)-F(4,5) == F(1,5)
assert F(1,1)-F(1,1) == 0

# MainProp closure for Goldbach-sized residue rho=1.
def closure_ok(nu, u1, u2, u3):
    return (
        u1 <= nu
        and 2*nu + u2 + 2*u3 <= 1
        and th + nu + u1 + 5*u2 + 2*u3 <= 2
        and 2*th*(nu + u3-u2) + nu + u1 + 5*u2 + 2*u3 <= 2
    )

# Intersect affine inequalities in a for T=1/2, 0<=a<=1/4.
def affine_value(ass, a):
    b = T-a
    u = [F(0),F(0),F(0)]
    u[ass[0]] += a
    u[ass[1]] += b
    return tuple(u)

def inequalities(ass, a):
    u1,u2,u3=affine_value(ass,a)
    return [
        u1-nu,
        2*nu+u2+2*u3-1,
        th+nu+u1+5*u2+2*u3-2,
        2*th*(nu+u3-u2)+nu+u1+5*u2+2*u3-2,
    ]

def interval_for_assignment(ass):
    lo, hi = F(0), F(1,4)
    for k in range(4):
        v0 = inequalities(ass,F(0))[k]
        v1 = inequalities(ass,F(1))[k]
        c = v1-v0
        # require v0+c*a <= 0
        if c == 0:
            if v0 > 0:
                return None
        elif c > 0:
            hi=min(hi,-v0/c)
        else:
            lo=max(lo,-v0/c)
    if lo>hi:
        return None
    return lo,hi

intervals={ass:interval_for_assignment(ass) for ass in product(range(3),repeat=2)}
expected={
    (0,0):None,
    (0,1):None,
    (0,2):None,
    (1,0):(F(1,10),F(1,5)),
    (1,1):None,
    (1,2):None,
    (2,0):(F(1,10),F(1,10)),
    (2,1):None,
    (2,2):None,
}
assert intervals==expected,(intervals,expected)

# Repeat the exact interval intersection at nu=1/5.
nu_saved=nu
nu=F(1,5)
intervals_15={ass:interval_for_assignment(ass) for ass in product(range(3),repeat=2)}
expected_15={ass:None for ass in product(range(3),repeat=2)}
expected_15[(0,2)]=(F(1,5),F(1,5))  # small factor in Q1, large in Q3
assert intervals_15==expected_15,(intervals_15,expected_15)
nu=nu_saved

# Balanced point fails at nu=1/5 and 2/5 for all nine maps.
for nnu in (F(1,5),F(2,5)):
    assert not any(closure_ok(nnu,*affine_value(ass,F(1,4))) for ass in product(range(3),repeat=2))

# Source-epsilon restoration for the only open zero-slack family: small factor in Q2,
# large factor in Q1 at nu=2/5,T=1/2.
# A gives a > 1/10+eps. B gives a < 1/5-8eps.
# C and D are weaker for every eps>=0 in the small-epsilon regime.
e=F(1,10000)
lo=F(1,10)+e
hi=F(1,5)-8*e
assert lo<hi
# Q1/Q3 endpoint a=1/10 is destroyed immediately: A requires >1/10+e,
# while B requires <1/10-4e.
assert F(1,10)+e > F(1,10)-4*e

# Balanced margins in the zero-epsilon closure.
# At nu=2/5, best separated Q1/Q2 assignment violates B by 1/20.
assert 2*F(2,5)+F(1,4)-1 == F(1,20)
# At nu=1/5, any Q1-involving separated balanced assignment violates A by 1/20.
assert F(1,4)-F(1,5) == F(1,20)

# Concrete open beyond-square-root box used in TRACE/RESULT.
nu1_lo,nu1_hi=F(195,1000),F(205,1000)
nu2_lo,nu2_hi=F(395,1000),F(405,1000)
mod_lo,mod_hi=F(251,1000),F(252,1000)
assert 2*mod_lo > F(1,2)
# nu1: any Q1 factor fails A; without Q1, any Q3 fails B; Q2-bundled fails C.
assert mod_lo > nu1_hi
assert 2*nu1_lo + mod_lo + 2*mod_lo > 1
assert th + nu1_lo + 5*(2*mod_lo) > 2
# nu2: any Q2 factor fails B already; if no Q2 but Q3 present B is worse;
# if both factors bundled in Q1 then A fails.
assert 2*nu2_lo + mod_lo > 1
assert 2*nu2_lo + 2*mod_lo > 1
assert 2*mod_lo > nu2_hi

print('PASS G53 exact audit')
print('nonempty subset counts sizes 1..5:', [len(by_size[s]) for s in range(1,6)])
print('sizes 1..4 give 30 oriented nontrivial splits; size 5 is degenerate and fails in both orientations')
print('after complement/N-M orientation, only nu=1/5 or 2/5 can enter MainProp')
for ass in product(range(3),repeat=2):
    print('small->Q%d large->Q%d:'%(ass[0]+1,ass[1]+1), intervals[ass])
print('zero-epsilon union at nu=2/5,T=1/2 is [1/10,1/5]')
print('zero-epsilon union at nu=1/5,T=1/2 is singleton a=1/5 via Q1(small),Q3(large)')
print('with source epsilon, open family Q2(small),Q1(large): (1/10+eps, 1/5-8eps)')
print('Q1/Q3 endpoint disappears for every eps>0')
print('balanced point has fixed 1/20 zero-epsilon violation at both nu=1/5 and 2/5')
print('explicit robust box: nu1 in (0.195,0.205), nu2 in (0.395,0.405), each modulus exponent in (0.251,0.252)')
