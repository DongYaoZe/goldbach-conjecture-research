from fractions import Fraction
from collections import defaultdict


def invariants(data):
    # data[u] = [(d, delta, weight), ...]
    global_f = defaultdict(Fraction)
    W = Fraction(0)
    omega_sum = Fraction(0)
    per = {}
    for u, rows in data.items():
        f = defaultdict(Fraction)
        Wu = Fraction(0)
        for d, delta, w in rows:
            assert w >= 0
            f[delta] += w
            global_f[delta] += w
            Wu += w
        if Wu:
            ou = max(f.values())
            Du = Wu / ou
            per[u] = (Wu, ou, Du)
            W += Wu
            omega_sum += ou
    omega = max(global_f.values()) if W else Fraction(0)
    D_eff = W / omega if W else Fraction(0)
    D_d_harm = W / omega_sum if W else Fraction(0)
    U_sep = omega_sum / omega if W else Fraction(0)
    return W, omega, D_eff, D_d_harm, U_sep, per

# Nonuniform exact example.
data = {
    'u1': [(0,0,Fraction(2)), (1,1,Fraction(1)), (2,2,Fraction(3,2)), (3,0,Fraction(1,2))],
    'u2': [(0,1,Fraction(3)), (1,2,Fraction(1)), (2,3,Fraction(2)), (3,1,Fraction(1))],
    'u3': [(0,0,Fraction(1)), (1,3,Fraction(4)), (2,4,Fraction(1)), (3,4,Fraction(2))],
}
W, omega, D, Dh, Usep, per = invariants(data)
assert D == Dh * Usep
assert Dh <= max(x[2] for x in per.values())
assert Usep <= len(per)
print('exact factorization:', 'W=',W,'omega=',omega,'D_eff=',D,'D_d_harm=',Dh,'U_sep=',Usep)

# Many orbital labels but perfectly aligned discriminant images: no orbital gain.
aligned = {}
for u in range(7):
    aligned[u] = [(d, d, Fraction(1)) for d in range(5)]
Wa, oa, Da, Dha, Ua, _ = invariants(aligned)
assert Da == 5 and Dha == 5 and Ua == 1
print('aligned orbital images:', 'D_eff=',Da,'D_d_harm=',Dha,'U_sep=',Ua)

# Same d geometry with disjoint discriminant images: ideal orbital multiplication.
disjoint = {}
for u in range(7):
    disjoint[u] = [(d, 100*u+d, Fraction(1)) for d in range(5)]
Wd, od, Dd, Dhd, Ud, _ = invariants(disjoint)
assert Dd == 35 and Dhd == 5 and Ud == 7
print('disjoint orbital images:', 'D_eff=',Dd,'D_d_harm=',Dhd,'U_sep=',Ud)

# Extreme concentration is compatible with nonnegative weights and arbitrary state count.
concentrated = {u: [(d, 0, Fraction(1)) for d in range(5)] for u in range(7)}
Wc, oc, Dc, Dhc, Uc, _ = invariants(concentrated)
assert Dc == 1 and Dhc == 1 and Uc == 1
print('fully concentrated:', 'D_eff=',Dc,'D_d_harm=',Dhc,'U_sep=',Uc)

print('G1075 CHECK PASS')
