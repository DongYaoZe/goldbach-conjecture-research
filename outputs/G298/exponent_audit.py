from fractions import Fraction as F

# Route124, after gcd extraction d=(a,y), exact quotient isolation, Poisson,
# reciprocity, and a dyadic nonzero frequency block H.  The worst frequency
# block is H ~ A/d.  Wright's theorem variables at that block are
#   A_th = A/d, M_th = Y/d, N_th = A/d, theta = +/- N/d, R=1.
# The 1/m factor from Poisson is ~d/A.  Bounded separated coefficients have
# L2 norm product <= (A_th M_th N_th)^(1/2) times polylogs, so after the
# theorem's own (A_th M_th N_th)^(1/2) factor the length product occurs once.
# The conductor is (1+N/Y)^(1/4), whose power part in the Route124 polygon is
# N^(1/4)Y^(-1/4).  Thus before the five bracket terms the exponent vector
# (N,A,Y,d) is:
base = (F(1,4), F(1), F(3,4), F(-2))

# Five bracket terms of Wright 2026, Theorem 2.1, R=1, AS STATED on p.4.
# Vectors again mean exponents of (N,A,Y,d) after substituting
# A_th=N_th=A/d and M_th=Y/d.
brackets = [
    (F(0), F(-1,8), F(0),     F(1,8)),
    (F(0), F(1,8),  F(-1,4),  F(1,8)),
    (F(0), F(-1,5), F(1,10),  F(1,10)), # statement has A_th^{-1/20}
    (F(0), F(0),    F(-1,5),  F(1,5)),
    (F(0), F(3,8),  F(-1,2),  F(1,8)),
]

def add(u,v):
    return tuple(a+b for a,b in zip(u,v))

terms = [add(base,b) for b in brackets]
expected = [
    (F(1,4), F(7,8),  F(3,4),  F(-15,8)),
    (F(1,4), F(9,8),  F(1,2),  F(-15,8)),
    (F(1,4), F(4,5),  F(17,20),F(-19,10)),
    (F(1,4), F(1),    F(11,20),F(-9,5)),
    (F(1,4), F(11,8), F(1,4),  F(-15,8)),
]
assert terms == expected

# Wright's proof on p.7 has A_th^{-3/10} in term 3, not the theorem
# statement's A_th^{-1/20}.  This is stronger for A_th>=1.
proof3_bracket = (F(0), F(-9,20), F(1,10), F(7,20))
proof3 = add(base, proof3_bracket)
assert proof3 == (F(1,4), F(11,20), F(17,20), F(-33,20))

# The fifth exponent is E5 = 1/4 + (11/8) alpha + (1/4) gamma
#                     = (2 + 11 alpha + 2 gamma)/8.
# Hence E5=1 iff 11 alpha + 2 gamma = 6, and a margin delta gives delta/8.
assert F(1,4) == F(2,8)

# Exact differences E5-Ei.  In Route124's polygon alpha>=1/2,
# gamma>=0, 11 alpha+2 gamma<=6, we have alpha<=6/11 and gamma<=1/4.
diffs = []
for t in terms[:4]:
    diffs.append((terms[4][1]-t[1], terms[4][2]-t[2]))
assert diffs == [
    (F(1,2), F(-1,2)),
    (F(1,4), F(-1,4)),
    (F(23,40), F(-3,5)),
    (F(3,8), F(-3,10)),
]

# Verify positivity of each difference at the only possible worst gamma,
# gamma=(6-11 alpha)/2, on alpha in [1/2,6/11].  Each is affine; endpoints
# suffice.  (For differences with negative gamma coefficient, maximal gamma
# minimizes the difference.)
alpha_endpoints = [F(1,2), F(6,11)]
for ca,cg in diffs:
    vals=[]
    for alpha in alpha_endpoints:
        gamma=(F(6)-F(11)*alpha)/F(2)
        vals.append(ca*alpha+cg*gamma)
    assert min(vals) > 0

# Every d exponent is <-1, so summing over d|N costs O(1) at power level.
for t in terms:
    assert t[3] < -1
assert proof3[3] < -1

print('Route124 exact exponent audit: PASS')
for i,t in enumerate(terms,1):
    print(f'T{i}: N^{t[0]} A^{t[1]} Y^{t[2]} d^{t[3]}')
print(f'T3 (Wright proof-corrected): N^{proof3[0]} A^{proof3[1]} Y^{proof3[2]} d^{proof3[3]}')
print('E5 = (2 + 11 alpha + 2 gamma)/8')
print('E5 = 1  <=>  11 alpha + 2 gamma = 6')
print('11 alpha + 2 gamma <= 6-delta  =>  E5 <= 1-delta/8')
print('All d-powers are < -1; divisor-family summation has no power loss.')
