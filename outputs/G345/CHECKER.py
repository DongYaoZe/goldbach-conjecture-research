from math import sqrt, gcd


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mu(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**j for d in ds for j in range(e + 1)]
    return sorted(ds)


def smooth(n, R):
    return all(p <= R for p in factor(n))


def rough(n, R):
    return all(p > R for p in factor(n))


def cR(q, R):
    if not smooth(q, R):
        return 0
    return sum(mu(s) for s in divisors(q) if s <= R)


def raw_reps(q, R):
    """Raw (p,e,v,h,mu(v)) representations of c_R(q) log q."""
    fq = factor(q)
    out = []
    for p, vp in fq.items():
        if p > R:
            continue
        for e in range(1, vp + 1):
            rem = q // p**e
            for v in divisors(rem):
                if not (R / p < v <= R):
                    continue
                if v % p == 0 or mu(v) == 0:
                    continue
                h = rem // v
                if smooth(h, R):
                    out.append((p, e, v, h, mu(v)))
    return out


def raw_vec(q, R):
    vec = {}
    for p, e, v, h, s in raw_reps(q, R):
        vec[p] = vec.get(p, 0) + s
    return {p: c for p, c in vec.items() if c}


def direct_vec(q, R):
    c = cR(q, R)
    if c == 0:
        return {}
    return {p: c * e for p, e in factor(q).items()}


def beta_vec(a, R):
    """Formal log-prime coefficient vector for beta_R(a) from the pivotal formula."""
    fa = factor(a)
    vec = {}
    for p, vp in fa.items():
        if p > R:
            continue
        for e in range(1, vp + 1):
            v = a // p**e
            if R / p < v <= R and v % p != 0 and mu(v) != 0:
                vec[p] = vec.get(p, 0) + mu(v)
    return {p: c for p, c in vec.items() if c}


def DQ_direct(y, R, Q):
    vec = {}
    for q in divisors(y):
        if q > Q:
            continue
        c = cR(q, R)
        s = mu(y // q)
        if c == 0 or s == 0:
            continue
        for p, e in factor(q).items():
            vec[p] = vec.get(p, 0) + c * s * e
    return {p: c for p, c in vec.items() if c}


def DQ_pivotal(y, R, Q):
    """Exact low-q reassembly: q=ah, z=hm, with ah<=Q."""
    vec = {}
    for a in divisors(y):
        bv = beta_vec(a, R)
        if not bv:
            continue
        z = y // a
        for h in divisors(z):
            if a * h > Q or not smooth(h, R):
                continue
            s = mu(z // h)
            if s == 0:
                continue
            for p, c in bv.items():
                vec[p] = vec.get(p, 0) + c * s
    return {p: c for p, c in vec.items() if c}


def naive_lowq_rough(y, R, Q):
    """Invalid shortcut: replace the truncated h-sum by the full rough selector."""
    vec = {}
    for a in divisors(y):
        if a > Q:
            continue
        bv = beta_vec(a, R)
        if not bv:
            continue
        z = y // a
        rr = mu(z) if rough(z, R) else 0
        if rr:
            for p, c in bv.items():
                vec[p] = vec.get(p, 0) + c * rr
    return {p: c for p, c in vec.items() if c}


def typeII_kernel(a, z, R, Q, N, d):
    """B=0 diagnostic version of the post-BV h-filtered cofactor kernel."""
    total = 0
    used = []
    for h in divisors(z):
        q = a * h
        if q > Q or not smooth(h, R):
            continue
        if d > sqrt(N / q):
            val = mu(z // h)
            total += val
            used.append((h, q, val))
    return total, used


# 1. Formal coefficient identity c_R(q) log q = sum pivotal raw representations.
for R in (3, 5, 7, 10):
    for q in range(1, 501):
        assert direct_vec(q, R) == raw_vec(q, R), (R, q)
print("formal c_R(q)log q identity: PASS")

# 2. Exact low-q reassembly with the ah<=Q cutoff.
for R in (3, 5, 7):
    for Q in (5, 8, 12, 20, 50):
        for y in range(1, 301):
            assert DQ_direct(y, R, Q) == DQ_pivotal(y, R, Q), (R, Q, y)
print("truncated low-q reassembly identity: PASS")

# 3. Nonuniqueness at one physical slope.
R, q = 5, 12
print("R=5,q=12,c_R=", cR(q, R))
print("raw representations=", raw_reps(q, R))
print("formal log-prime vector=", raw_vec(q, R))
assert len(raw_reps(q, R)) == 3
assert raw_vec(q, R) == {2: -2, 3: -1}

# A second example has genuine sign cancellation between raw representations.
R, q = 7, 3750
raw_abs = sum(abs(s) * __import__("math").log(p) for p, e, v, h, s in raw_reps(q, R))
physical_abs = abs(cR(q, R) * __import__("math").log(q))
print("signed-overlap example R=7,q=3750: reps=", len(raw_reps(q, R)),
      "raw_abs/physical_abs=", raw_abs / physical_abs)
assert cR(q, R) == -1 and len(raw_reps(q, R)) == 14 and raw_abs > 2.5 * physical_abs

# 4. Finite q cutoff prevents replacing the h-sum by r_R.
first = None
for y in range(1, 500):
    x = DQ_direct(y, 5, 12)
    y0 = naive_lowq_rough(y, 5, 12)
    if x != y0:
        first = (y, x, y0)
        break
print("first low-q / naive-rough mismatch=", first)
assert first == (18, {2: 1, 3: 1}, {})

# 5. The Type-II gate itself can break the smooth-divisor cancellation giving r_R.
# For a=6,z=2,R=5,Q=12,N=1200,d=11, q=6 is below the B=0
# square-root threshold while q=12 is above it.  The full rough coefficient r_R(2)=0,
# but the survivor retains only h=2 and hence coefficient +1.
ker, used = typeII_kernel(6, 2, 5, 12, 1200, 11)
print("Type-II filtered kernel=", ker, "used=", used, "full r_R(2)=", 0)
assert ker == 1 and used == [(2, 12, 1)]

# 6. A fixed-k, coprime Type-II atom is algebraically possible.
R, q, N, d, k, m = 5, 6, 28, 11, 2, 1
atom = {
    "c_R": cR(q, R),
    "gcd(d,q)": gcd(d, q),
    "equation": d * k + q * m,
    "threshold_B0": sqrt(N / q),
    "survives_B0": d > sqrt(N / q),
    "mu(d)": mu(d),
    "mu(m)": mu(m),
}
print("fixed-k coprime atom=", atom)
assert atom["c_R"] != 0 and atom["gcd(d,q)"] == 1 and atom["equation"] == N and atom["survives_B0"]

print("ALL CHECKS PASSED")
