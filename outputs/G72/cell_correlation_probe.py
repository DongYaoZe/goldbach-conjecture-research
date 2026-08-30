from collections import defaultdict
from math import gcd, log

P = 800
K = 7
cuts = [P + (P*i)//K for i in range(K+1)]
cells = [range(cuts[i], cuts[i+1]) for i in range(K)]
coarse = defaultdict(int)
coarse_log = defaultdict(float)
cellseq = {}
for i, A in enumerate(cells):
    for j, B in enumerate(cells):
        d, dl = defaultdict(int), defaultdict(float)
        for a in A:
            la = log(a)
            for b in B:
                u = a*b
                d[u] += 1
                dl[u] += la
                coarse[u] += 1
                coarse_log[u] += la
        cellseq[(i,j)] = (d,dl)

E = sum(v*v for v in coarse.values())
Elog = sum(v*v for v in coarse_log.values())
diag = sum(sum(v*v for v in d.values()) for d,_ in cellseq.values())
diaglog = sum(sum(v*v for v in dl.values()) for _,dl in cellseq.values())

bands = {}
for s in range(2*K-1):
    d, dl = defaultdict(int), defaultdict(float)
    for (i,j),(x,xl) in cellseq.items():
        if i+j == s:
            for u,v in x.items(): d[u] += v
            for u,v in xl.items(): dl[u] += v
    bands[s] = (d,dl)
bandE = sum(sum(v*v for v in d.values()) for d,_ in bands.values())

p,r = 809,811
q,phi = p*r,(p-1)*(r-1)
res = defaultdict(int)
mass = Ec = 0
for u,v in coarse.items():
    if gcd(u,q) == 1:
        res[u % q] += v
        mass += v
        Ec += v*v
allavg = sum(v*v for v in res.values())
nonpr = allavg - mass*mass/phi

print(f"P={P} K={K} delta~{1/K:.6f} logP={log(P):.6f}")
print(f"coarse_E={E}")
print(f"diagonal_cell_square_sum={diag}")
print(f"cross_cell_fraction={(E-diag)/E:.6f}")
print(f"coarse_over_diag={E/diag:.6f}")
print(f"anti_diagonal_band_square_sum={bandE}")
print(f"band_over_coarse={bandE/E:.6f}")
print(f"weighted_coarse_Elog={Elog:.6f}")
print(f"weighted_diag_cell_sum={diaglog:.6f}")
print(f"weighted_coarse_over_diag={Elog/diaglog:.6f}")
print(f"q={q} phi={phi}")
print(f"coprime_equality_energy={Ec}")
print(f"all_character_average={allavg:.6f}")
print(f"nonprincipal_character_average={nonpr:.6f}")
print(f"principal_subtraction={mass*mass/phi:.6f}")
print(f"nonprincipal_over_coprime_equality={nonpr/Ec:.6f}")
