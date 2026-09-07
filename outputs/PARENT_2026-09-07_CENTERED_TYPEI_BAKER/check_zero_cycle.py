import cmath, math

def inv(a, m):
    return pow(a, -1, m)

def check(r, pi, A):
    q = r*pi
    vals = []
    for x in range(1, q+1):
        if math.gcd(x, q) != 1:
            continue
        vals.append(cmath.exp(2j*math.pi*A*inv(x,q)/q)
                    + cmath.exp(2j*math.pi*A*inv(pi,r)*inv(x,r)/r)/(pi-1))
    return sum(vals)

tests = [(4,7,5), (6,5,7), (9,5,11), (10,7,3), (15,7,11)]
for r, pi, A in tests:
    assert math.gcd(A, r*pi) == 1
    z = check(r, pi, A)
    assert abs(z) < 1e-10, (r, pi, A, z)
print("U23_ZERO_CYCLE_CHECK_PASS", len(tests))
