from math import gcd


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


def is_sf(n):
    return all(a == 1 for a in factor(n).values())


def vp(n, p):
    a = 0
    while n and n % p == 0:
        a += 1
        n //= p
    return a


def sf_divisors(r):
    ps = list(factor(r))
    out = [1]
    for p in ps:
        out += [d * p for d in out]
    return out


def mu_sf(n):
    if not is_sf(n):
        return 0
    return -1 if len(factor(n)) % 2 else 1


def pperp(B, C):
    r = 1
    for p in factor(C):
        if B % p:
            r *= p
    return r


def shared_S(B, C):
    d = gcd(B, C)
    r = 1
    for p in factor(d):
        if vp(C, p) == 1:
            r *= p
    return r


def e_of_h(B, C, h):
    r = 1
    for p in factor(h):
        if B % p:
            r *= p
    return r


def a_of_h(B, C, h):
    e = e_of_h(B, C, h)
    return h // e


def arithmetic_E(B, C, q0, z):
    d = gcd(B, C)
    if not is_sf(d):
        return set()
    R = C - B * z
    if R <= 0:
        return set()
    P = pperp(B, C)
    ans = set()
    for e in sf_divisors(P):
        if z % e:
            continue
        g = d * e
        if R % g:
            continue
        r = q0 // gcd(q0, C // g)
        if r not in (1, 2):
            continue
        if gcd(R // g, g) != 1:
            continue
        if gcd(B * z // g, q0) != 1:
            continue
        ans.add(e)
    return ans


def physical_skeleton_e(B, C, q0, z):
    """Existence of a squarefree h,v,n row, ignoring analytic windows/localizers."""
    d = gcd(B, C)
    if not is_sf(d):
        return set(), []
    R = C - B * z
    if R <= 0:
        return set(), []
    rows = []
    es = set()
    for h in sf_divisors(rad(C)):
        if z % h:
            continue
        g = gcd(B * h, C)
        if not is_sf(g):
            continue
        e = e_of_h(B, C, h)
        a = a_of_h(B, C, h)
        if g != d * e:
            raise AssertionError(("g=de", B, C, h, g, d, e))
        w = z // h
        for v in range(1, w + 1):
            if w % v:
                continue
            n = w // v
            if not is_sf(v) or not is_sf(n):
                continue
            if gcd(v, C) != 1:
                continue
            if not is_sf(h * v):
                continue
            # h=(u,rad C) follows because h|rad C and (v,C)=1.
            rr = q0 // gcd(q0, C // g)
            if rr not in (1, 2):
                continue
            if R % g or gcd(R // g, g) != 1:
                continue
            if gcd(B * z // g, q0) != 1:
                continue
            es.add(e)
            rows.append((h, v, n, e, a, g))
    return es, rows


def products(ps):
    r = 1
    for p in ps:
        r *= p
    return r


def K_parts(B, C, q0, z):
    R = C - B * z
    Pfree = [p for p in factor(C) if B % p and q0 % p]
    K = [p for p in Pfree if z % p == 0 and vp(R, p) == 1]
    K1 = [p for p in K if vp(z, p) == 1]
    K2 = [p for p in K if vp(z, p) == 2]
    return products(K), products(K1), products(K2)


def eq_part(B, C, q0, z):
    return products([p for p in factor(C) if B % p and q0 % p == 0 and z % p == 0])


row_checks = 0
q_lock_checks = 0
forced_double_checks = 0
a_lock_checks = 0
transfer_checks = 0
fixed_z_cases = 0
new_exact_deletions = 0
noncubefree_zero_cases = 0

for B in range(1, 13):
    for C in range(2, 90):
        d = gcd(B, C)
        if not is_sf(d):
            continue
        P = pperp(B, C)
        S = shared_S(B, C)
        for q0 in (3, 4, 5, 7, 8, 11):
            for z in range(1, max(1, C // B + 1)):
                if C - B * z <= 0:
                    continue
                E = arithmetic_E(B, C, q0, z)
                physE, rows = physical_skeleton_e(B, C, q0, z)
                if not physE.issubset(E):
                    raise AssertionError(("physical not subset E", B, C, q0, z, physE, E))
                fixed_z_cases += 1

                # Every actual z=hvn is cubefree. If z is not cubefree, no physical row can exist.
                if not is_sf(rad(z)):
                    pass
                if any(a >= 3 for a in factor(z).values()):
                    if physE:
                        raise AssertionError(("noncubefree z populated", B, C, q0, z, physE))
                    noncubefree_zero_cases += 1

                K, K1, K2 = K_parts(B, C, q0, z)
                eq = eq_part(B, C, q0, z)
                for e in physE:
                    if e % eq:
                        raise AssertionError(("missing eq", B, C, q0, z, e, eq))
                    f = e // eq
                    if f % K2:
                        raise AssertionError(("missing forced K2", B, C, q0, z, e, K2))
                    rem = f // K2
                    if K1 % rem:
                        raise AssertionError(("not in K1 cube", B, C, q0, z, e, K1, K2))
                    forced_double_checks += 1

                # Every G755 arithmetic state omitting a doubled K-prime is physically impossible.
                for e in E:
                    if e % eq:
                        continue
                    f = e // eq
                    if K2 > 1 and f % K2:
                        if e in physE:
                            raise AssertionError(("deleted state survived physically", B, C, q0, z, e, K2))
                        new_exact_deletions += 1

                for h, v, n, e, a, g in rows:
                    row_checks += 1
                    # z is cubefree on every physical row.
                    if any(t >= 3 for t in factor(z).values()):
                        raise AssertionError(("row z exponent >=3", B, C, q0, z, h, v, n))
                    # Character-unit condition forces v_p(z)=1_{p|e} for every conductor prime.
                    for p in factor(q0):
                        want = 1 if e % p == 0 else 0
                        if vp(z, p) != want:
                            raise AssertionError(("q-lock", B, C, q0, z, h, e, p, vp(z, p), want))
                        q_lock_checks += 1
                    # Target primes outside B occurring twice in z are forced into e.
                    for p in factor(P):
                        if vp(z, p) == 2:
                            if e % p:
                                raise AssertionError(("double P_perp not in e", B, C, q0, z, h, e, p))
                            if vp(C - B * z, p) != 1:
                                raise AssertionError(("double target primitive valuation", B, C, q0, z, p))
                            if q0 % p == 0:
                                raise AssertionError(("double conductor prime survived", B, C, q0, z, p))
                    # Shared-simple primes occurring twice are forced into a=h/e.
                    S2 = products([p for p in factor(S) if vp(z, p) == 2])
                    S1 = products([p for p in factor(S) if vp(z, p) == 1])
                    if a % S2:
                        raise AssertionError(("missing forced S2", B, C, q0, z, h, a, S2))
                    if S1 % (a // S2):
                        raise AssertionError(("a outside S1 cube", B, C, q0, z, h, a, S1, S2))
                    a_lock_checks += 1

                    # Optional nonconductor singleton prime transfer p:n -> h.
                    for p in factor(K1):
                        if e % p == 0:
                            continue
                        # On a physical row with e omitting singleton p, p must sit in n.
                        if n % p:
                            raise AssertionError(("singleton optional p not in n", B, C, q0, z, h, v, n, e, p))
                        hp = h * p
                        np = n // p
                        gp = gcd(B * hp, C)
                        if gp != g * p:
                            raise AssertionError(("g transfer", B, C, q0, z, p, g, gp))
                        if C // gp * p != C // g:
                            raise AssertionError(("c transfer", B, C, q0, z, p))
                        if (C - B * z) // gp * p != (C - B * z) // g:
                            raise AssertionError(("M transfer", B, C, q0, z, p))
                        if mu_sf(gp) != -mu_sf(g):
                            raise AssertionError(("mu transfer", B, C, q0, z, p))
                        arg0 = B * z // g
                        arg1 = B * z // gp
                        if arg0 != p * arg1:
                            raise AssertionError(("character argument transfer", B, C, q0, z, p, arg0, arg1))
                        transfer_checks += 1

print(f"physical skeleton rows checked: {row_checks}")
print(f"conductor lock prime checks: {q_lock_checks}")
print(f"forced doubled primitive-g checks: {forced_double_checks}")
print(f"forced shared-a checks: {a_lock_checks}")
print(f"optional p-transfer checks: {transfer_checks}")
print(f"fixed-z arithmetic/physical comparisons: {fixed_z_cases}")
print(f"new exact G755-E states deleted by doubled-prime forcing: {new_exact_deletions}")
print(f"noncubefree fixed-z zero cases seen: {noncubefree_zero_cases}")
print("G783 CHECK PASS")
