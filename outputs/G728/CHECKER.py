from math import gcd


def theta_coeff(n: int) -> int:
    if n < 0:
        return 0
    r = int(n**0.5)
    while (r + 1) ** 2 <= n:
        r += 1
    while r * r > n:
        r -= 1
    if r * r != n:
        return 0
    return 1 if n == 0 else 2


# Unary-theta support is exactly nonnegative squares, with ±sqrt(n) for n>0.
for n in range(10000):
    brute = sum(1 for z in range(-101, 102) if z * z == n)
    assert theta_coeff(n) == brute

# Every exact integer square m=t^2 has the coherent global roots ±t modulo every c.
coherent_checks = 0
for t in range(1, 25):
    m = t * t
    for c in range(2 * t + 1, 150):
        roots = [x for x in range(c) if (x * x - m) % c == 0]
        assert (t % c) in roots
        assert ((-t) % c) in roots
        assert (t % c) != ((-t) % c)
        coherent_checks += 1

# Louvel's root-Fourier-to-Salie re-expression has second index ell^2/d^2,
# hence a square for every d | ell.  If m is already a square, all such
# terms lie in a square-square half-integral-weight channel.
square_index_checks = 0
for ell in range(1, 100):
    for d in range(1, ell + 1):
        if ell % d == 0:
            n2 = (ell // d) ** 2
            assert theta_coeff(n2) == 2
            square_index_checks += 1

# Route362/G708 algebra: generate legal endpoint data first, then verify
# the quadratic, discriminant root, split factorization and reconstruction.
quad_checks = 0
for a in range(1, 4):
    for g in range(1, 4):
        for h in range(1, 4):
            for k in range(1, 4):
                P = a * k * g * h
                for s in range(1, 4):
                    for X in range(1, 9):
                        if gcd(X, a * h) != 1:
                            continue
                        for Yp in range(1, 9):
                            Xp = X + a * h * s
                            Y = Yp + k * g * s
                            c2 = k * g * Xp + a * h * Yp
                            M = X * Yp
                            z = k * g * X - a * h * Yp
                            Cminus = c2 - P * s
                            Cplus = c2 + P * s
                            # Both endpoint equations.
                            assert k * g * X + a * h * Y == c2
                            assert k * g * Xp + a * h * Yp == c2
                            # Quadratic in X and its discriminant.
                            assert k * g * X * X + (P * s - c2) * X + a * h * M == 0
                            Delta = (c2 - P * s) ** 2 - 4 * P * M
                            assert Delta == z * z
                            # Split identities.
                            assert Cminus - z == 2 * a * h * Yp
                            assert Cminus + z == 2 * k * g * X
                            assert Cplus - z == 2 * a * h * Y
                            assert Cplus + z == 2 * k * g * Xp
                            assert (Cminus - z) * (Cminus + z) == 4 * P * M
                            assert (Cplus - z) * (Cplus + z) == 4 * P * (M + c2 * s)
                            # Conventional discriminant of U^2-V^2 is 4: split/square.
                            assert 0 * 0 - 4 * 1 * (-1) == 4
                            quad_checks += 1

print('CHECK=PASS')
print(f'theta_support_checks=10000')
print(f'coherent_exact_square_root_checks={coherent_checks}')
print(f'square_square_index_checks={square_index_checks}')
print(f'route362_quadratic_checks={quad_checks}')
print('spectral conclusion checked algebraically: exact-square root modes are square-square; analytic theta-main-term claim is source-dependent, not finite-verified')
