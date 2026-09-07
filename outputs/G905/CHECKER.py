from fractions import Fraction as F

# G905 exact rational checker.

# --- Wall conversions ---
rho_cur = F(21, 50)
a_cur = 1 / (1 - rho_cur)
assert a_cur == F(50, 29)

rho_base = F(103, 256)
a_base = 1 / (1 - rho_base)
assert a_base == F(256, 153)

s_wall = F(19, 96)
assert F(57, 64) - F(3, 2) * s_wall == 3 * s_wall
rho_geom = (1 - s_wall) / 2
assert rho_geom == F(77, 192)
a_geom = 1 / (1 - rho_geom)
assert a_geom == F(192, 115)

s_ideal = F(1, 3)
rho_ideal = (1 - s_ideal) / 2
assert rho_ideal == F(1, 3)
a_ideal = 1 / (1 - rho_ideal)
assert a_ideal == F(3, 2)

assert a_ideal < a_geom < a_base < a_cur
assert rho_ideal < rho_geom < rho_base < rho_cur

# Frozen G856 root lies above current first-correction support.
a_star_lo = F(17510558011, 10_000_000_000)
a_star_hi = F(17510558012, 10_000_000_000)
assert a_star_lo < a_star_hi
assert a_star_lo > a_cur
assert (a_star_lo - 1) / a_star_lo > rho_cur

# --- General two-/multi-exposed lower-sieve algebra ---
s = F(1, 5)
t = F(1, 10)
Theta_boundary = s + 3*t
assert Theta_boundary == F(1, 2)
assert (Theta_boundary - s - t) / t == 2
assert (F(51,100) - s - t) / t > 2

ss = [F(1,5), F(1,10), F(1,20)]
Theta_j_boundary = sum(ss) + 2*ss[-1]
assert (Theta_j_boundary - sum(ss)) / ss[-1] == 2

# --- Runbo Li / Lichtman exact multi-variable source-interface diagnostic ---
# Goldbach parameters in Li Section 2: alpha=1, spectral theta=7/32.
alpha = F(1)
spectral_theta = F(7, 32)
s1 = F(9, 50)
s2 = F(3, 25)
u = F(1, 500)

def theta_one(x):
    return min(
        (1+x)/2,
        (1-(F(3,2)-2*spectral_theta)*x)/(1+spectral_theta),
        1-(alpha*spectral_theta+3*x)/2,
    )

def psi(x, y):
    return x if x >= y else F(0)

def w(t1, t2, t3):
    inner = min(
        ((5-4*spectral_theta)-(3-4*spectral_theta)*t3)/(8-6*spectral_theta),
        (5-alpha*spectral_theta-3*t3)/8,
        1-2*t2,
    )
    return psi(inner, (1+t1)/2)

def theta_three(t1, t2, t3):
    vals = [
        theta_one(t1),
        theta_one(t2),
        theta_one(t1+t2),
        theta_one(t1+t2+t3),
        w(t1,t2,t3),
        w(t1,t3,t2),
        psi(theta_one(t1+t3), t1+2*t2+t3),
        psi(theta_one(t2+t3), 2*t1+t2+t3),
    ]
    return max(vals), vals

mu = min(
    (1-spectral_theta)/(4-3*spectral_theta),
    (1-alpha*spectral_theta)/4,
)
assert mu == F(25,128)
assert s1 < mu

Theta2, branches = theta_three(s1, s2, u)
assert theta_one(s1) == F(59,100)
assert Theta2 == F(19101,32000)
assert Theta2 - theta_one(s1) == F(221,32000)
assert s1 + 3*s2 == F(27,50)
assert Theta2 - (s1 + 3*s2) == F(1821,32000)
assert (Theta2 - s1 - s2) / s2 > 2

print('G905_EXACT_CHECK=PASS')
print('current_support: rho=', rho_cur, 'a=', a_cur)
print('ordinary_baseline: rho=', rho_base, 'a=', a_base)
print('current_vartheta_geometry: rho=', rho_geom, 'a=', a_geom)
print('ideal_same_geometry: rho=', rho_ideal, 'a=', a_ideal)
print('G856_root_bracket=', float(a_star_lo), float(a_star_hi))
print('Li_test_mu=', mu)
print('Li_test_theta1(s)=', theta_one(s1))
print('Li_test_Theta2=', Theta2)
print('Li_test_gain_over_1var=', Theta2-theta_one(s1))
print('Li_test_threshold=', s1+3*s2)
print('Li_test_margin=', Theta2-(s1+3*s2))
print('Li_test_u2=', float((Theta2-s1-s2)/s2))
