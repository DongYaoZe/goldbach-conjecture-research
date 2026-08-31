from math import gcd


def prime_factors(n):
    n = abs(n)
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def squarefree(n):
    for p in prime_factors(n):
        if n % (p * p) == 0:
            return False
    return True


def squarefree_semiprime(n):
    return squarefree(n) and len(prime_factors(n)) == 2


def primes_upto(n):
    return [m for m in range(2, n + 1) if all(m % d for d in range(2, int(m ** 0.5) + 1))]


def verify_example(q1, q2, B1, B2, k):
    assert squarefree(q1) and squarefree(q2)
    assert gcd(B1, q1) == gcd(B2, q2) == 1
    b1 = B1 + q1 * k
    b2 = B2 + q2 * k
    assert squarefree_semiprime(b1) and squarefree_semiprime(b2)
    assert gcd(b1, b2) == 1
    assert gcd(b1 * b2, q1 * q2) == 1
    D = q2 * b1 - q1 * b2
    g = gcd(q1, q2)
    assert gcd(D, q1) == g
    assert gcd(D, q2) == g
    assert gcd(D, q1 * q2 // g) == g
    assert gcd(D, b1 * b2) == 1
    assert gcd(D // g, (q1 // g) * (q2 // g)) == 1

    for p in primes_upto(53):
        roots = [x for x in range(p) if (B1 + q1 * x) % p == 0 or (B2 + q2 * x) % p == 0]
        nu = len(roots)
        if q1 % p == 0 and q2 % p == 0:
            assert nu == 0
        elif q1 % p == 0 or q2 % p == 0:
            assert nu == 1
            assert D % p != 0
        else:
            assert nu == (1 if D % p == 0 else 2)


count = 0
examples = []
for q1 in range(2, 50):
    if not squarefree(q1):
        continue
    for q2 in range(2, 50):
        if not squarefree(q2):
            continue
        for B1 in range(1, q1 + 1):
            if gcd(B1, q1) != 1:
                continue
            for B2 in range(1, q2 + 1):
                if gcd(B2, q2) != 1:
                    continue
                for k in range(1, 180):
                    b1 = B1 + q1 * k
                    b2 = B2 + q2 * k
                    if not (squarefree_semiprime(b1) and squarefree_semiprime(b2)):
                        continue
                    if gcd(b1, b2) != 1 or gcd(b1 * b2, q1 * q2) != 1:
                        continue
                    verify_example(q1, q2, B1, B2, k)
                    D = q2 * b1 - q1 * b2
                    examples.append((q1, q2, gcd(q1, q2), B1, B2, k, b1, b2, D))
                    count += 1
                    break
                if count >= 250:
                    break
            if count >= 250:
                break
        if count >= 250:
            break
    if count >= 250:
        break

assert count >= 100

# Explicit counterexample to the unsafe post-comparison wording
# "every prime of D/g is off-modulus".  This example is compatible with
# q_j=q0+a0*j, B_j=B0+c0*j, a0*B0-q0*c0=N0:
# q0=a0=B0=1, c0=0, j1=5, j2=9, k=22.
q1, q2, B1, B2, k = 6, 10, 1, 1, 22
b1, b2 = B1 + q1 * k, B2 + q2 * k
D = q2 * b1 - q1 * b2
g = gcd(q1, q2)
assert (b1, b2, D, g) == (133, 221, 4, 2)
assert squarefree_semiprime(b1) and squarefree_semiprime(b2)
assert gcd(b1, b2) == 1 and gcd(b1 * b2, q1 * q2) == 1
assert gcd(D, q1 * q2 // g) == g
assert gcd(D // g, q1 * q2) == 2  # common prime survives division by g

print(f"G670 independent determinant/local-factor finite diagnostic: PASS ({count} live examples)")
print("D/g wording counterexample: q1=6 q2=10 b1=133 b2=221 D=4 g=2, so D/g=2 still shares modulus prime 2")
for row in examples[:10]:
    print(row)
