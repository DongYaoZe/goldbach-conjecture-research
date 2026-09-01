import cmath
import math
import random


def e_mod(x, m):
    return cmath.exp(2j * math.pi * x / m)


def check_parseval(rng, trials=250):
    worst = 0.0
    for _ in range(trials):
        s = rng.randint(1, 17)
        K = rng.randint(1, 35)
        q0 = rng.randint(1, 40)
        a = rng.randint(1, 20)
        coeff = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(K)]

        def mask(j):
            return math.gcd(s, q0 + a * j) == 1

        F = []
        for h in range(s):
            z = sum(coeff[j] * e_mod(-h * j, s) for j in range(K) if mask(j))
            F.append(z)

        T = []
        for v in range(s):
            z = sum(coeff[j] for j in range(K) if j % s == v and mask(j))
            T.append(z)

        lhs = sum(abs(z) ** 2 for z in F)
        rhs = s * sum(abs(z) ** 2 for z in T)
        worst = max(worst, abs(lhs - rhs))
        if abs(lhs - rhs) > 1e-8 * max(1.0, abs(lhs), abs(rhs)):
            raise AssertionError(("Parseval", s, K, q0, a, lhs, rhs))
    return worst


def primes_upto(n):
    out = []
    for x in range(2, n + 1):
        if all(x % p for p in range(2, int(x ** 0.5) + 1)):
            out.append(x)
    return out


def check_prime_variance(rng, trials=250):
    worst = 0.0
    ps = primes_upto(19)
    for _ in range(trials):
        ell = rng.choice(ps)
        K = rng.randint(1, 40)
        q0 = rng.randint(1, 40)
        a = rng.randint(1, 20)
        coeff = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(K)]

        def mask(j):
            return math.gcd(ell, q0 + a * j) == 1

        F = []
        for h in range(1, ell):
            z = sum(coeff[j] * e_mod(-h * j, ell) for j in range(K) if mask(j))
            F.append(z)

        T = []
        for v in range(ell):
            z = sum(coeff[j] for j in range(K) if j % ell == v and mask(j))
            T.append(z)

        lhs = sum(abs(z) ** 2 for z in F)
        rhs = ell * sum(abs(z) ** 2 for z in T) - abs(sum(T)) ** 2
        worst = max(worst, abs(lhs - rhs))
        if abs(lhs - rhs) > 1e-8 * max(1.0, abs(lhs), abs(rhs)):
            raise AssertionError(("prime variance", ell, K, q0, a, lhs, rhs))
    return worst


def check_affine_refinement(rng, trials=1000):
    for _ in range(trials):
        q0 = rng.randint(-100, 100)
        a = rng.randint(1, 50)
        s = rng.randint(1, 30)
        v = rng.randrange(s)
        t = rng.randint(-50, 50)
        j = v + s * t
        qj = q0 + a * j
        refined = q0 + a * v + a * s * t
        if qj != refined:
            raise AssertionError(("affine equality", q0, a, s, v, t))
        if (qj - (q0 + a * v)) % (a * s) != 0:
            raise AssertionError(("affine congruence", q0, a, s, v, t))


def check_energy_bound(rng, trials=250):
    worst_ratio = 0.0
    for _ in range(trials):
        s = rng.randint(1, 30)
        K = rng.randint(1, 60)
        q0 = rng.randint(1, 50)
        a = rng.randint(1, 30)
        coeff = [complex(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(K)]
        sq = sum(abs(z) ** 2 for z in coeff)

        def mask(j):
            return math.gcd(s, q0 + a * j) == 1

        lhs = 0.0
        for h in range(s):
            z = sum(coeff[j] * e_mod(-h * j, s) for j in range(K) if mask(j))
            lhs += abs(z) ** 2
        rhs = (K + s) * sq
        if lhs > rhs + 1e-8 * max(1.0, rhs):
            raise AssertionError(("energy bound", s, K, lhs, rhs))
        if rhs:
            worst_ratio = max(worst_ratio, lhs / rhs)
    return worst_ratio


def main():
    rng = random.Random(78620260901)
    p_err = check_parseval(rng)
    v_err = check_prime_variance(rng)
    check_affine_refinement(rng)
    ratio = check_energy_bound(rng)
    print("G786 finite diagnostics: PASS")
    print(f"Parseval randomized cases: 250; max abs discrepancy={p_err:.3e}")
    print(f"Prime-variance randomized cases: 250; max abs discrepancy={v_err:.3e}")
    print("Affine-refinement integer cases: 1000; PASS")
    print(f"Energy-bound randomized cases: 250; max lhs/rhs={ratio:.6f}")
    print("Finite checks are diagnostic only; they do not prove the infinite asymptotic estimates.")


if __name__ == "__main__":
    main()
