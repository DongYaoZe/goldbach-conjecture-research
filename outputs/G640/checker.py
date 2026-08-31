from fractions import Fraction
from math import gcd


def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


affine_checks = 0
param_checks = 0
selector_checks = 0
gcd_graph_checks = 0
denominator_checks = 0
projector_checks = 0

# Construct exact primitive affine grids by choosing a0,q0,c0,B0 and N0=a0*B0-q0*c0.
for a0 in range(2, 11):
    for q0 in range(11, 37):
        if gcd(a0, q0) != 1:
            continue
        for c0 in range(-5, 6):
            for B0 in range(20, 45):
                N0 = a0 * B0 - q0 * c0
                if N0 <= 0:
                    continue
                for j1 in range(-4, 5):
                    q1 = q0 + a0 * j1
                    B1 = B0 + c0 * j1
                    if q1 <= 1 or gcd(a0, q1) != 1:
                        continue
                    for j2 in range(-4, 5):
                        if j2 == j1:
                            continue
                        q2 = q0 + a0 * j2
                        B2 = B0 + c0 * j2
                        if q2 <= 1 or gcd(a0, q2) != 1:
                            continue
                        Delta = j2 - j1
                        g = gcd(q1, q2)
                        # exact affine gcd graph
                        assert g == gcd(q1, abs(Delta)) == gcd(q2, abs(Delta))
                        gcd_graph_checks += 1
                        # determinant base identity; sign convention q2*B1-q1*B2=N0*Delta
                        assert q2 * B1 - q1 * B2 == N0 * Delta
                        affine_checks += 1
                        u1, u2 = q1 // g, q2 // g
                        assert gcd(u1, u2) == 1
                        # all t give determinant solutions, and physical common-k iff g|t
                        for t in range(-3 * g - 2, 3 * g + 3):
                            b1 = B1 + u1 * t
                            b2 = B2 + u2 * t
                            assert q2 * b1 - q1 * b2 == N0 * Delta
                            param_checks += 1
                            phys = (b1 - B1) % q1 == 0 and (b2 - B2) % q2 == 0
                            assert phys == (t % g == 0)
                            if phys:
                                k1 = (b1 - B1) // q1
                                k2 = (b2 - B2) // q2
                                assert k1 == k2 == t // g
                            selector_checks += 1
                        # arbitrary particular solution shifts selector to one residue t_*
                        tstar = 1 - 2 * g
                        b10 = B1 - u1 * tstar
                        b20 = B2 - u2 * tstar
                        assert q2 * b10 - q1 * b20 == N0 * Delta
                        for t in range(-2 * g, 2 * g + 1):
                            b1 = b10 + u1 * t
                            b2 = b20 + u2 * t
                            physical = ((t - tstar) % g == 0)
                            if physical:
                                k = (t - tstar) // g
                                assert b1 == B1 + q1 * k
                                assert b2 == B2 + q2 * k
                            projector_checks += 1
                        # exact reduced denominator on maintained unit root
                        if gcd(N0, q1 * q2) == 1:
                            delta = Delta // g
                            assert gcd(delta, u1) == 1 and gcd(delta, u2) == 1
                            frac = Fraction(N0 * Delta, q1 * q2)
                            D = frac.denominator
                            D_formula = (q1 * q2) // (g * gcd(abs(delta), g))
                            assert D == D_formula
                            assert (q1 * q2) // (g * g) <= D <= (q1 * q2) // g
                            denominator_checks += 1

print(f"affine_checks={affine_checks}")
print(f"gcd_graph_checks={gcd_graph_checks}")
print(f"parameterization_checks={param_checks}")
print(f"selector_checks={selector_checks}")
print(f"shifted_selector_checks={projector_checks}")
print(f"reduced_denominator_checks={denominator_checks}")
print("common_k_selector=PASS")
print("determinant_frequency_denominator=PASS")
print("all checks: OK")
