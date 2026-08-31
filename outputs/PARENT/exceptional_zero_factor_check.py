# Reproducer for PARENT_ROUTE_002 exceptional-zero beta-factor sanity check.
# Standard library only. No claim depends on this finite check.
import math
for N in [16,10**3,10**6,10**12]:
    for delta in [1e-1,1e-2,1e-4,1e-8]:
        beta=1-delta
        logB=2*math.lgamma(beta)-math.lgamma(2*beta)
        B=math.exp(logB)
        prod=math.exp(logB-2*delta*math.log(N))
        bound=math.exp(-2*delta*(math.log(N)-4/3))
        print(N, delta, B, prod, bound, prod < 1, prod <= bound*(1+1e-12))
