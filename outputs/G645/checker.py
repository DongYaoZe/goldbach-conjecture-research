from fractions import Fraction
from math import gcd

# Diagnostic only: exact finite checks of the algebra used in G645.

hs = [-4, -3, -2, -1, 1, 2, 3, 4]
rs = [5, 6, 7, 10, 11]
ps = [13, 17, 19]
xs = [(h, r, p) for h in hs for r in rs for p in ps]

# k=0 iff the exact rational slopes h/(rp) agree.
for h1, r1, p1 in xs:
    for h2, r2, p2 in xs:
        det = h1 * r2 * p2 - h2 * r1 * p1
        same = Fraction(h1, r1 * p1) == Fraction(h2, r2 * p2)
        assert (det == 0) == same

# Once the giant prime agrees and the h-sign agrees, the reduced-ratio
# coordinates are unique: h1=sigma*a*d, h2=sigma*b*d,
# r1=a*s, r2=b*s, (a,b)=1.
ratio_checks = 0
for h1, r1, p1 in xs:
    for h2, r2, p2 in xs:
        if h1 * r2 * p2 != h2 * r1 * p1:
            continue
        if p1 != p2 or h1 * h2 <= 0:
            continue
        d = gcd(abs(h1), abs(h2))
        a = abs(h1) // d
        b = abs(h2) // d
        assert gcd(a, b) == 1
        assert r1 % a == 0 and r2 % b == 0
        s1, s2 = r1 // a, r2 // b
        assert s1 == s2
        sigma = 1 if h1 > 0 else -1
        assert h1 == sigma * a * d
        assert h2 == sigma * b * d
        assert r1 == a * s1 and r2 == b * s1
        ratio_checks += 1

# Ratio-fiber Gram equals the literal k=0 pair expansion.
coeff = {x: ((3 * x[0] + 2 * x[1] - x[2]) % 11) - 5 for x in xs}
fib = {}
for x in xs:
    h, r, p = x
    q = Fraction(h, r * p)
    fib[q] = fib.get(q, 0) + coeff[x]

gram = sum(v * v for v in fib.values())
pair_sum = 0
for x1 in xs:
    h1, r1, p1 = x1
    for x2 in xs:
        h2, r2, p2 = x2
        if h1 * r2 * p2 == h2 * r1 * p1:
            pair_sum += coeff[x1] * coeff[x2]
assert gram == pair_sum

# Candidate Route292 threshold arithmetic with B_eq=6.
B = 6

def linear_exp_full(J, b_proj_energy=0):
    return (-2 * J - 2 + B + b_proj_energy) / 2

def linear_exp_literal_only(J):
    return (-J - 2 + B) / 2

def linear_exp_no_zero_comp(J):
    return (-J - 1 + B) / 2

assert linear_exp_full(3) == -1
assert linear_exp_full(4) < -1
assert linear_exp_literal_only(6) == -1
assert linear_exp_literal_only(7) < -1
assert linear_exp_no_zero_comp(7) == -1
assert linear_exp_no_zero_comp(8) < -1

print(f"exact slope/k=0 checks: {len(xs) ** 2}")
print(f"reduced-ratio parameterization checks: {ratio_checks}")
print(f"ratio-fiber Gram: {gram}; pair expansion: {pair_sum}")
print("candidate B_eq=6 thresholds: full=4, literal-only=7, no-zero-compensation=8")
print("G645 CHECKER PASS")
