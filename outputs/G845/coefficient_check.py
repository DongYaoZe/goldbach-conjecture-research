import math

def K_BV(a):
    return 8.0*(2.0-a-math.log(a-1.0))

for a in (1.768,1.77,1.9):
    beta=(a-1.0)/a
    k=K_BV(a)
    print(f"a={a:.15f} beta={beta:.15f} K_BV={k:.15f} margin={1.9728-k:.15f}")

lo,hi=1.8,1.95
for _ in range(100):
    m=(lo+hi)/2.0
    if K_BV(m)>1.9728:
        lo=m
    else:
        hi=m
root=(lo+hi)/2.0
print(f"root={root:.15f}")
print(f"K_BV(root)={K_BV(root):.15f}")
