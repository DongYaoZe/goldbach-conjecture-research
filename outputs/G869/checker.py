from fractions import Fraction
import math

# M2 strip in G825 notation: 4/7 < beta < 7/12,
# P=Q^beta, H=Q^(2 beta-1), P^2=QH.
lo = Fraction(4,7)
hi = Fraction(7,12)

# Sparse-frequency density relevant to rank-one centering:
# HP/d on the top collar d=Q^(1-o(1)) has Q-exponent 3 beta - 2.
elo = 3*lo - 2
ehi = 3*hi - 2
assert elo == Fraction(-2,7)
assert ehi == Fraction(-1,4)
assert ehi < 0

# Prime-density ledger. log P=(beta/2) log N when Q=N^(1/2),
# so a single factor 1/log P is exactly cancelled, up to constants,
# by one physical factor ~log N.
for beta in [float(lo), 0.575, float(hi)]:
    ratio = 2.0/beta
    assert 3.0 < ratio < 4.0

# Refined G825 shell coefficient in v=r/d is proportional to
# 1/(phi(v)*sqrt(v)); for squarefree v this is v^(-3/2+o(1)).
# Diagnostic tail on integers using an exact phi sieve.
M = 400000
phi = list(range(M+1))
for p in range(2, M+1):
    if phi[p] == p:
        for k in range(p, M+1, p):
            phi[k] -= phi[k]//p
terms = [0.0]*(M+1)
for v in range(1, M+1):
    terms[v] = 1.0/(phi[v]*math.sqrt(v))
# Compare dyadic tails: sum_{V<=v<2V} should decay roughly V^-1/2 times sublogs.
for V in [100,1000,10000,100000]:
    s = sum(terms[V:min(2*V,M+1)])
    scaled = s*math.sqrt(V)
    assert scaled < 20.0

print('G869_DIAGNOSTICS_PASS')
print(f'centering_exponent_range=[{elo},{ehi}] (power-small fraction)')
print('prime_density_times_physical_log_lift=constant_scale')
for V in [100,1000,10000,100000]:
    s = sum(terms[V:min(2*V,M+1)])
    print(f'dyadic_v_tail V={V}: sum={s:.6g}, sqrt(V)*sum={s*math.sqrt(V):.6g}')
