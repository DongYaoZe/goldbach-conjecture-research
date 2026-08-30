import math

# Numerical stress test for Route008 JMG.
# We only use divisor sets consisting of odd primes <= z, optionally with one omitted prime q.
# Products are evaluated against all odd primes <= P; omitted tail beyond P is tiny for the chosen ranges.

P = 2_000_000
sieve = bytearray(b'\x01') * (P + 1)
sieve[0:2] = b'\x00\x00'
for i in range(2, int(P**0.5) + 1):
    if sieve[i]:
        sieve[i*i:P+1:i] = b'\x00' * (((P - i*i)//i) + 1)
primes = [p for p in range(3, P+1, 2) if sieve[p]]

# Approximate full C2 over odd primes <= P.
logC2 = 0.0
logAodd = 0.0
for p in primes:
    logC2 += math.log1p(-1.0/((p-1)*(p-1)))
    x = 1.0/(p*(p-1))
    logAodd += math.log1p(-x)
C2 = math.exp(logC2)
Aodd = math.exp(logAodd)


def family(z, hole=None):
    included = []
    logN = math.log(2.0)
    logSboost = 0.0
    log_removed_A = 0.0
    for p in primes:
        if p > z:
            break
        if hole is not None and p == hole:
            continue
        included.append(p)
        logN += math.log(p)
        logSboost += math.log((p-1)/(p-2))
        x = 1.0/(p*(p-1))
        log_removed_A += math.log1p(-x)
    S = 2.0*C2*math.exp(logSboost)
    A = Aodd / math.exp(log_removed_A)
    gap = 1.0 - A
    return logN, S, gap, S*gap*logN, len(included)

print(f"P={P}, #odd primes={len(primes)}, C2~{C2:.12f}, Aodd~{Aodd:.12f}")
print("primorial-like divisor sets")
for z in [43, 97, 211, 499, 997, 1999, 4999, 9999]:
    logN,S,gap,scaled,k = family(z)
    print(f"z={z:5d} logN={logN:10.4f} k={k:4d} S={S:10.6f} gap={gap:.8e} scaled=F*logN={scaled:.8f}")

print("\none-hole sets: all odd primes <= z except q near z^a")
for z in [499, 997, 1999, 4999, 9999]:
    pz = [p for p in primes if p <= z]
    for a in [0.55, 0.65, 0.75, 0.85, 0.95]:
        target = z**a
        q = min(pz, key=lambda p: abs(p-target))
        logN,S,gap,scaled,k = family(z, q)
        print(f"z={z:5d} a={a:.2f} q={q:5d} logN={logN:10.4f} scaled={scaled:.8f} S={S:.6f} gap={gap:.3e}")

# Search all single holes for each z and report smallest normalized product.
print("\nexhaustive single-hole search")
for z in [211, 499, 997, 1999, 4999]:
    pz = [p for p in primes if p <= z]
    best = None
    for q in pz:
        vals = family(z, q)
        scaled = vals[3]
        if best is None or scaled < best[0]:
            best = (scaled, q, vals)
    print(f"z={z:5d} best_scaled={best[0]:.8f} hole_q={best[1]} logN={best[2][0]:.4f} S={best[2][1]:.6f} gap={best[2][2]:.3e}")
