import math
import random


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def rad(n):
    r = 1
    for p in factor(n):
        r *= p
    return r


def sf(n):
    return all(e == 1 for e in factor(n).values())


def vp(n, p):
    k = 0
    while n and n % p == 0:
        n //= p
        k += 1
    return k


def sf_divisors(q):
    out = [1]
    for p in factor(q):
        out += [p * x for x in out]
    return out


def direct_and_predicted(B, C, q0, z):
    d = math.gcd(B, C)
    if not sf(d):
        return [], []
    fc = factor(C)
    R = C - B * z
    if R <= 0:
        return [], []

    Pperp = 1
    S = 1
    Pfree = 1
    for p, c in fc.items():
        if B % p:
            Pperp *= p
            if q0 % p:
                Pfree *= p
        elif c == 1:
            S *= p

    # Direct G755 arithmetic support, then impose the exact physical condition
    # v_p(z/h)=v_p(n)<=1 for every target prime p|C (because v is C-coprime).
    direct = []
    for e in sf_divisors(math.gcd(z, Pperp)):
        g = d * e
        if (B * z) % g or R % g:
            continue
        r = q0 // math.gcd(q0, C // g)
        if r not in (1, 2):
            continue
        if math.gcd(R // g, g) != 1:
            continue
        if math.gcd((B * z) // g, q0) != 1:
            continue
        for a in sf_divisors(S):
            h = e * a
            if z % h:
                continue
            if any(vp(z // h, p) > 1 for p in fc):
                continue
            direct.append((e, a))
    direct.sort()

    # Predicted strict physical factorization.
    if any(vp(z, p) > 2 for p in fc):
        return direct, []

    D = 1
    for p, c in fc.items():
        if B % p and vp(z, p) == 2:
            # A doubled C-only target prime is forced into e. It survives only
            # when p is outside q0 and C has exact p-valuation one.
            if q0 % p == 0 or c != 1:
                return direct, []
            D *= p

    eq = math.gcd(math.gcd(z, Pperp), rad(q0))
    e0 = eq * D
    g0 = d * e0
    if (B * z) % g0 or R % g0:
        return direct, []
    r0 = q0 // math.gcd(q0, C // g0)
    if r0 not in (1, 2):
        return direct, []
    if math.gcd((B * z) // g0, q0) != 1:
        return direct, []
    if math.gcd(R // g0, g0) != 1:
        return direct, []

    T = 1
    A1 = 1
    A2 = 1
    for p, c in fc.items():
        k = vp(z, p)
        if B % p and q0 % p and k == 1 and vp(R, p) == 1:
            T *= p
        if B % p == 0 and c == 1:
            if k == 1:
                A1 *= p
            elif k == 2:
                A2 *= p

    predicted = []
    for f in sf_divisors(T):
        for b in sf_divisors(A1):
            predicted.append((e0 * f, A2 * b))
    predicted.sort()
    return direct, predicted


def support_check():
    cases = 0
    nonempty = 0
    for B in range(1, 25):
        for C in range(B + 1, 90):
            for q0 in range(1, 25):
                if not sf(math.gcd(B, C)):
                    continue
                zmax = min(30, (C - 1) // B + 1)
                for z in range(1, zmax):
                    direct, predicted = direct_and_predicted(B, C, q0, z)
                    cases += 1
                    nonempty += bool(direct)
                    if direct != predicted:
                        raise AssertionError(
                            f"support mismatch B={B} C={C} q0={q0} z={z}: "
                            f"direct={direct}, predicted={predicted}"
                        )
    print(f"support factorization PASS {cases} cases {nonempty} nonempty")


def walsh_check():
    random.seed(832)
    for trial in range(300):
        nt = random.randrange(0, 5)
        na = random.randrange(0, 5)
        alpha = [random.choice([-1, 1]) * (random.randint(2, 11) ** 0.07)
                 for _ in range(nt)]
        amp = {}
        for x in range(1 << nt):
            for y in range(1 << na):
                amp[x, y] = complex(random.uniform(-2, 2), random.uniform(-2, 2))

        lhs = 0j
        for x in range(1 << nt):
            q = 1.0
            for i in range(nt):
                if (x >> i) & 1:
                    q *= alpha[i]
            for y in range(1 << na):
                lhs += q * amp[x, y]

        rhs = 0j
        norm = 2 ** (nt + na)
        for U in range(1 << nt):
            for V in range(1 << na):
                ahat = 0j
                for x in range(1 << nt):
                    for y in range(1 << na):
                        parity = ((U & x).bit_count() + (V & y).bit_count()) & 1
                        ahat += (-1 if parity else 1) * amp[x, y]
                ahat /= norm
                fac = 1.0
                for i in range(nt):
                    fac *= 1 + (-1 if ((U >> i) & 1) else 1) * alpha[i]
                for j in range(na):
                    fac *= 1 + (-1 if ((V >> j) & 1) else 1)
                rhs += ahat * fac

        if abs(lhs - rhs) > 1e-8:
            raise AssertionError(f"Walsh mismatch trial={trial}: {lhs} != {rhs}")
    print("Walsh normal form PASS 300 trials")


if __name__ == "__main__":
    support_check()
    walsh_check()
    print("G832 STRICT-BLIND DIAGNOSTIC PASS")
