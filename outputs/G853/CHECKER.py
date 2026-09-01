from fractions import Fraction as F

# G853 exact-rational diagnostics.  The symbolic proof is in RESULT.md;
# these computations are consistency checks only.

e = F(1, 10000)          # literal Lichtman/source epsilon
eta = 4 * e              # independent Heath-Brown medium threshold
C = F(50, 1)             # vartheta_* = vartheta - C e
kap = F(7, 32)           # Kim-Sarnak spectral exponent

s_closed_lo = F(4,25)     # worst principal lower endpoint 2*(29/50)-1
s_closed_hi = F(19,96)
s_lo = s_closed_lo + e
s_hi = s_closed_hi - e
nu_lo = eta
nu_hi = F(1,3) - eta

f1 = lambda s: (1 + s) / 2
f2 = lambda s: (F(32) - 34*s) / 39
f3 = lambda s: F(57,64) - F(3,2)*s
vartheta = lambda s: min(f1(s), f2(s), f3(s))

# Critical points of the piecewise-affine minimum on the closed principal corridor.
def intersections():
    aff = [(F(1,2),F(1,2)), (F(32,39),-F(34,39)), (F(57,64),-F(3,2))]
    pts = {s_closed_lo, s_closed_hi, F(25,128)}
    for i in range(len(aff)):
        for j in range(i+1,len(aff)):
            a,b = aff[i]; c,d = aff[j]
            if b != d:
                s = (c-a)/(b-d)
                if s_closed_lo <= s <= s_closed_hi:
                    pts.add(s)
    return sorted(pts)

crit = intersections()
max_v = max(vartheta(s) for s in crit)
principal_d3_floor = min(vartheta(s)-s-F(1,3) for s in crit)
assert max_v == F(153,256), (max_v, crit)
assert principal_d3_floor == F(1,16), (principal_d3_floor, crit)
print(f'PASS max_vartheta: {max_v} = {float(max_v):.12f}')
print(f'PASS principal_D3_floor: {principal_d3_floor} = {float(principal_d3_floor):.12f}')

# Exact raw exponent margins at e=1e-4 before harmless dyadic/polylog o(1).
q1_positive = eta - 2*e
p52_1 = e
p52_2 = (2*C - 12) * e
p52_3 = (2*C - 17 - kap) * e
p52_4 = (2*(1+kap)*C - 17 - 4*kap) * e
q3_positive = principal_d3_floor - 44*e
p32_large = F(1,3) - eta - 3*e
p32_modulus = (1 - 10*eta)*(F(2,3)-3*e) - (F(153,256)-C*e)
s_window = s_hi - s_lo

geom = {
    'geom_r_all_small': F(21,50)-6*eta,
    'geom_q_all_small': F(1,2)-6*eta,
    'geom_r_two_large': F(2,3)-2*eta-F(1,2),
    'geom_q_two_large': F(2,3)-2*eta-F(29,50),
}
checks = {
    's_window': s_window,
    'Q1_positive': q1_positive,
    'P52_1': p52_1,
    'P52_2': p52_2,
    'P52_3': p52_3,
    'P52_4': p52_4,
    'Q3_positive': q3_positive,
    'P32_large': p32_large,
    'P32_modulus': p32_modulus,
    **geom,
}
for name,val in checks.items():
    assert val > 0, (name,val)
    print(f'PASS {name}: {val} = {float(val):.12f}')

# Direct hostile substitution into the literal four Prop. 5.2 inequalities,
# avoiding reuse of the simplified slack formulas.  A 501x501 rational grid
# is diagnostic only; continuity/symbolic facets in RESULT.md are load-bearing.
def direct_slacks(s,nu):
    vt = vartheta(s) - C*e
    q1 = nu - 2*e
    q2 = s
    q3 = vt - s - nu + 2*e
    # Source short variable is U=X^nu; fixed target obeys |N0|<X^(1+e).
    c1 = (nu-e) - q1
    c2 = (1-8*e) - (2*nu + q2 + 2*q3)
    c3 = (2-15*e) - (kap*(1+e) + nu + q1 + 5*q2 + 2*q3)
    c4 = (2-15*e) - (2*kap*(nu+q3-q2) + nu + q1 + 5*q2 + 2*q3)
    return q3,c1,c2,c3,c4

mins = [None]*5
argmins = [None]*5
for i in range(501):
    s = s_lo + (s_hi-s_lo)*F(i,500)
    for j in range(501):
        nu = nu_lo + (nu_hi-nu_lo)*F(j,500)
        vals = direct_slacks(s,nu)
        for k,v in enumerate(vals):
            if mins[k] is None or v < mins[k]:
                mins[k] = v; argmins[k]=(s,nu)

labels=['Q3 direct','P52 #1 direct','P52 #2 direct','P52 #3 direct','P52 #4 direct']
for lab,v,arg in zip(labels,mins,argmins):
    assert v > 0, (lab,v,arg)
    print(f'PASS {lab}: min={v} = {float(v):.12f} at s,nu={arg}')

# Prop. 3.2 worst case direct check.
p32_direct = (1-40*e)*(F(2,3)-3*e) - (F(153,256)-50*e)
assert p32_direct == p32_modulus and p32_direct > 0
print(f'PASS P32 direct worst modulus: {p32_direct} = {float(p32_direct):.12f}')
print('critical_s=', ', '.join(str(x) for x in crit))
print('G853 exact-rational diagnostics PASS')
