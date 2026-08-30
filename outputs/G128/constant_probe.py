import math

k1 = 1/11.49
k2 = 1/6.18
g = 1/2 - 3*k1
eta = 1/3
s = (1/2)/eta
runbo_theta_max = 19101/32000
runbo_s = runbo_theta_max/eta
F = 2*math.e**0.5772156649015329/s
V_factor = math.e**(-0.5772156649015329)/eta
ordinary_upper = F*V_factor

def I(a,b):
    # integral du/[u(1-u)]
    return math.log(b/(1-b)) - math.log(a/(1-a))

wu_nonrough = 2*(I(k1,k2) + 2*I(k2,g) + 3*I(g,1/3))
wu_rough = 8*I(1/3,1/2)
wu_total = wu_nonrough + wu_rough
route_semiprime_negative_leading = 2*math.log(3/2)
rough_count_kernel = 2*I(1/3,1/2)
blind_small_factor_leading = 2*math.log(1/(1-k1))

print(f"kappa1={k1:.12f}")
print(f"kappa2={k2:.12f}")
print(f"g={g:.12f}")
print(f"eta={eta:.12f}, BV linear-sieve s={s:.12f}")
print(f"Runbo maximum stated Goldbach distribution theta={runbo_theta_max:.12f}, hence s={runbo_s:.12f}")
print("f(s)=0 exactly for s<=2; therefore both s-values have zero lower-sieve main term")
print(f"F(s)={F:.12f}")
print(f"V endpoint multiplier={V_factor:.12f} * S(N)/log N")
print(f"ordinary upper product={ordinary_upper:.12f} * S(N) N/log N")
print(f"Runbo lower certificate constant 4*1.9728={4*1.9728:.6f}")
print(f"heuristic Wu nonrough-semiprime certificate constant={wu_nonrough:.12f}")
print(f"heuristic Wu rough large-large certificate constant={wu_rough:.12f}")
print(f"heuristic Wu total semiprime certificate constant={wu_total:.12f}")
print(f"heuristic leading negative Route006 crossing-semiprime constant=2 log(3/2)={route_semiprime_negative_leading:.12f} times C(N)N")
print(f"heuristic rough-P2 count kernel=2 log 2={rough_count_kernel:.12f}; its Route006 positive coefficient is only S(N), hence subleading by S(N)/log N")
print(f"heuristic leading negative mass from Wu-blind u<kappa1 band={blind_small_factor_leading:.12f} times C(N)N")
