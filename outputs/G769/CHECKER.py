from math import gcd
from cmath import exp, pi

# Diagnostic checks only.  They verify the finite congruence algebra used after
# two-dimensional Poisson; they do not verify any asymptotic estimate.

def units(q):
    return [c for c in range(q) if gcd(c, q) == 1]

def inv(a, q):
    return pow(a, -1, q)

def e_q(x, q):
    return exp(2j*pi*(x % q)/q)

primitive_cases = 0
converse_cases = 0
zero_cases = 0
diagonal_cases = 0

for q in range(2, 24):
    for d in range(1, 25):
        for e in range(1, 25):
            # Global zero-mode condition from m=n=0 and c a unit.
            lhs = any((c*d) % q == 0 and (c*e) % q == 0 for c in units(q))
            rhs = (d % q == 0 and e % q == 0)
            assert lhs == rhs
            zero_cases += 1

            if gcd(d*e, q) != 1:
                continue
            for c in units(q):
                m0 = (-c*d) % q
                n0 = (-c*e) % q
                assert gcd(m0, q) == gcd(n0, q) == 1
                assert (m0*e - n0*d) % q == 0
                c1 = (-m0 * inv(d, q)) % q
                c2 = (-n0 * inv(e, q)) % q
                assert c1 == c % q == c2
                # Phase e_q(-c N) = e_q(N m \bar d) = e_q(N n \bar e)
                for N in (2, 10, 18, 31):
                    z0 = e_q(-c*N, q)
                    z1 = e_q(N*m0*inv(d, q), q)
                    z2 = e_q(N*n0*inv(e, q), q)
                    assert abs(z0-z1) < 1e-10 and abs(z0-z2) < 1e-10
                primitive_cases += 1

            # Converse: a unit m residue plus compatibility uniquely recovers c,n.
            for m0 in units(q):
                c = (-m0 * inv(d, q)) % q
                n0 = (m0 * e * inv(d, q)) % q
                assert c in units(q)
                assert (m0 + c*d) % q == 0
                assert (n0 + c*e) % q == 0
                converse_cases += 1

# Exact parametrization of the dual diagonal me = nd.
for d in range(1, 40):
    for e in range(1, 40):
        g = gcd(d, e)
        a, b = d//g, e//g
        for m in range(-50, 51):
            for n in range(-50, 51):
                if m*e != n*d:
                    continue
                # me=nd and (a,b)=1 imply m=a k, n=b k.
                assert m % a == 0 and n % b == 0
                assert m//a == n//b
                diagonal_cases += 1

print('G769_CONGRUENCE_CHECK=PASS')
print('primitive_forward_cases=', primitive_cases)
print('primitive_converse_cases=', converse_cases)
print('zero_mode_cases=', zero_cases)
print('diagonal_cases=', diagonal_cases)
