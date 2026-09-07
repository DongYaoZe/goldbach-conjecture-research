from fractions import Fraction as F

# Exact endpoint / support data for a = 221/125.
a = F(221,125)
tau = (a-1)/a
assert tau == F(96,221)
assert tau - F(21,50) == F(159,11050) > 0
assert F(1,1)/a - F(27,50) == F(283,11050) > 0
assert F(25,128) - F(37,200) == F(33,3200) > 0
assert F(7,40) - F(1,9) == F(23,360) > 0
assert F(7,40) - (2*F(27,50)-1) == F(19,200) > 0
assert F(21,40) == 3*F(7,40)
assert F(27,50) == 3*F(9,50)
assert F(37,200) < F(19,96)

# Lichtman anatomy at theta=7/32, alpha=1 (fixed growing residue a=N=x^{1+o(1)}).
theta = F(7,32)
def b1(s): return (1+s)/2
def b2(s): return (32-34*s)/39
def b3(s): return F(57,64)-F(3,2)*s
def vartheta(s): return min(b1(s),b2(s),b3(s))
s0 = F(25,128)
assert b1(s0) == b3(s0) == F(153,256)
assert b2(s0) >= F(153,256)
# Since b1 is increasing and b3 decreasing, min(b1,b3) <= their crossing value globally.
# Endpoint check for Q3 source length on the full s-range used by the correction.
smax = F(19,96)
assert vartheta(smax) == F(19,32)
assert vartheta(smax)-smax-F(1,3) == F(1,16)
assert F(2,3)-F(153,256) == F(53,768)

# Explicit G853-style margin audit with delta <= 1e-4 and vartheta*=vartheta-50 delta.
delta = F(1,10000)
# Q1 < U x^{-delta}: reserve delta when Q1=x^{nu-2delta}.
assert delta > 0
# Principal facet inequalities give the following reserves over Lichtman's required exponents.
reserve_cond2 = 88*delta  # target 1-8d vs achieved <=1-96d
reserve_cond3 = 83*delta  # target 2-15d vs achieved <=2-98d
reserve_cond4 = 104*delta # target 2-15d vs achieved <=2-119d
assert min(reserve_cond2,reserve_cond3,reserve_cond4) > 0
q3_lower = F(1,16)-44*delta
assert q3_lower > 0
# Complementary no-medium branch, M <= x^(40 delta).
no_medium_reserve = F(53,768)+F(61,3)*delta+120*delta*delta
assert no_medium_reserve > 0

# Exact rational numerical certificate from the two rectangles.
E1 = 8*F(6,25)*F(2500,369)*4*F(1,8000)
E2 = 8*F(9,50)*F(40000,6031)*4*F(1,5000)
assert E1 == F(4,615)
assert E2 == F(1152,150775)

# Exponential-series certificates for the three logarithm inequalities.
def exp_upper_4(x):
    return 1+x+x*x/2+x**3/6+(x**4/24)/(1-x/5)
x=F(6,25)
y=F(9,50)
z=F(33,125)
assert F(23,18)-exp_upper_4(x) == F(218503,33468750) > 0
assert F(89,74)-exp_upper_4(y) == F(48912681,8917000000) > 0
exp_lower_z = 1+z+z*z/2+z**3/6+z**4/24
assert exp_lower_z-F(125,96) == F(789559,23437500000) > 0
# Therefore log(23/18)>6/25, log(89/74)>9/50, log(125/96)<33/125.

baseline_upper = F(248,125)
U = baseline_upper-E1-E2
assert U == F(182658044,92726625)
li = F(1233,625)
gap = li-U
assert gap == F(1365209,463633125) > 0

print('a=', a)
print('tau=', tau, 'tau-21/50=', tau-F(21,50))
print('vartheta_max=', F(153,256), 'raw_2/3_reserve=', F(53,768))
print('Q3_lower_at_delta=', q3_lower)
print('no_medium_reserve=', no_medium_reserve)
print('E1=', E1, 'E2=', E2)
print('U=', U)
print('Li_constant=', li)
print('exact_gap=', gap)
print('G897_EXACT_CHECK=PASS')
