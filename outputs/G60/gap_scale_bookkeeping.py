from fractions import Fraction

# Log-power bookkeeping for r residual prime factors.
# A fixed prime-scale cell pays L^{-r}.  If only B independent product blocks
# are localized, summing internal prime scales has r-B logarithmic dimensions,
# so the global residual density retains only L^{-B}.

def residual_net_log_power(r, blocks):
    fixed_prime_logs = r
    scale_volume_logs = r - blocks
    return fixed_prime_logs - scale_volume_logs

r = 4
print("Omega=4 scale-volume bookkeeping")
print(f"fixed four-prime cell: retained denominator log power = {r}")
print(f"only total R localized (B=1): retained denominator log power = {residual_net_log_power(r, 1)}")
print(f"G58-like two product blocks localized (B=2): retained denominator log power = {residual_net_log_power(r, 2)}")
assert residual_net_log_power(4, 1) == 1
assert residual_net_log_power(4, 2) == 2

# Let L=log x.  For a generic gap sieve [y,z] with z=x^zeta,
# one unconstrained original variable costs approximately (log y)/L.
# For an Omega=r residual split into B fixed product blocks, summing allowed
# small-prime (<y) scales leaves at most (1+log log y)^(r-B) on top of L^{-B}.
# With two positive m blocks, B=2 residual blocks, r=4 and two explicit log weights:
# weighted <= x * (log y)^2 * (1+log log y)^2 / L^2.
print("\nGeneric (no extra roughness), two residual product blocks:")
print("weighted bound: x * (log y)^2 * (1+log log y)^2 / (log x)^2")
print("for y=exp((log x)^(1/10)): x*(loglog x)^2/(log x)^(9/5), up to constants")
print("for y=(log x)^C: x*(loglog x)^2*(logloglog x)^2/(log x)^2, up to C-dependent constants")

# If the residual prime factors are all > z, the small-prime harmonic-volume
# factor disappears.  If m1,m2 remain generic gap-sifted, only (log y)^2 remains.
print("\nIf all four residual prime factors are > z:")
print("weighted bound with generic gap-sifted m1,m2: x*(log y)^2/(log x)^2")
print("for y=(log x)^C: x*(loglog x)^2/(log x)^2")

# If all four original G58 objects m1,m2,n1,n2 are z-rough, each localized
# object contributes one global prime/roughness log.  Four denominator logs
# minus the HB and Route006 explicit logs leaves the endpoint L^{-2}.
print("\nIf m1,m2 and the two residual product blocks are all z-rough:")
print("weighted bound: O(x/(log x)^2) -- endpoint only, no little-o from density bookkeeping")

print("\nAll bookkeeping assertions passed.")
