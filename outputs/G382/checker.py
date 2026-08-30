from fractions import Fraction as F

B0=F(10,19)
B1=F(15,28)
B2=F(13,24)
B3=F(11,20)
B4=F(4,7)
B5=F(7,12)


def l1(b): return 3*b-F(3,2)
def u1(b): return 2-3*b
def l2(b): return 4*b-2
def u2(b): return F(3,2)-2*b
def baker1(b): return 5*b-F(9,4)
def baker2(b): return 12*b-6
def baker(b): return max(baker1(b),baker2(b))
def giant1(b): return F(5,2)*b-F(7,8)
def giant2(b): return 6*b-F(11,4)
def giant(b): return max(giant1(b),giant2(b))

# Exact crossover identities.
assert B0 < B1 < B2 < B3 < B4 < B5
assert baker1(B1)==baker2(B1)==F(3,7)
assert u2(B1)==F(3,7)
assert baker2(B2)==F(1,2)
assert giant2(B2)==F(1,2)
assert giant2(B3)==B3
assert u1(B4)==l2(B4)==F(2,7)
assert l1(B5)==u1(B5)==F(1,4)
assert l2(B5)==u2(B5)==F(1,3)

# Route149 reaches below tau=1/4 precisely up to beta=7/12.
for b in [F(53,100), F(13,24), F(11,20), F(4,7), F(29,50)]:
    assert b < B5
    assert l1(b) < F(1,4) < u1(b)
assert l1(B5)==u1(B5)==F(1,4)


def deleted(b,t):
    # Strict/open theorem regions only; exact boundary points return False.
    if b < B0:
        return True
    # direct FS Lemma 2.4 branches
    if b < B5 and ((l1(b) < t < u1(b)) or (l2(b) < t < u2(b))):
        return True
    # Baker: 1/4<t<1/2 and both exponent inequalities strict
    if F(1,4) < t < F(1,2) and t > baker(b):
        return True
    # Route143 exact tau-dependent primitive giant-prime branch
    if F(1,2) < t <= b and t > giant(b):
        return True
    return False


def predicted_survivor(b,t):
    # Only for open beta intervals, away from exact theorem boundaries.
    if b < B0:
        return False
    if B0 < b < B1:
        return 0 < t <= l1(b)
    if B1 < b < B2:
        return (0 < t <= l1(b)) or (u2(b) <= t <= baker2(b))
    if B2 < b < B3:
        return (0 < t <= l1(b)) or (u2(b) <= t <= giant2(b))
    if B3 < b < B4:
        return (0 < t <= l1(b)) or (u2(b) <= t <= b)
    if B4 < b < B5:
        return ((0 < t <= l1(b)) or
                (u1(b) <= t <= l2(b)) or
                (u2(b) <= t <= b))
    raise ValueError('beta outside checked open intervals')

# Rational-grid union/complement check, excluding exact theorem boundaries.
samples=[(B0+B1)/2,(B1+B2)/2,(B2+B3)/2,(B3+B4)/2,(B4+B5)/2]
for b in samples:
    boundaries={l1(b),u1(b),l2(b),u2(b),baker(b),giant(b),F(1,4),F(1,2),b}
    for k in range(1,1000):
        t=b*F(k,1000)
        if t in boundaries:
            continue
        assert predicted_survivor(b,t) == (not deleted(b,t)), (b,t)

# Reference values.
assert (l1(B0),u2(B0),baker1(B0))==(F(3,38),F(17,38),F(29,76))
assert (l1(B2),u2(B2))==(F(1,8),F(5,12))
assert (l1(B3),u2(B3))==(F(3,20),F(2,5))

print('CRITICAL_BETAS',B0,B1,B2,B3,B4,B5)
print('ROUTE149_BELOW_QUARTER_UNTIL',B5)
print('GRID_PARTITION_CHECK=PASS')
print('ALL_ASSERTIONS_PASSED')
