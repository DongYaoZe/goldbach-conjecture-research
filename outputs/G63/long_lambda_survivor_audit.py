#!/usr/bin/env python3
"""Exponent-level hostile audit for the G63 long-Lambda survivor.

The exact source hypotheses are discussed in TRACE/RESULT.  This script only
records the finite assignment/subproduct geometry used there.
"""
from itertools import product, combinations

CENTER = {
    "Lambda": 0.18,
    "H1": 0.18,
    "H2": 0.32,
    "H3": 0.32,
}


def oriented(v):
    return min(v, 1.0 - v)


def subset_geometry():
    labels = list(CENTER)
    vals = sorted(set())
    rows = []
    for r in range(1, len(labels)):
        for S in combinations(labels, r):
            s = sum(CENTER[x] for x in S)
            o = oriented(s)
            vals.append(round(o, 12))
            rows.append((S, s, o))
    windows = [(0.0, 1/32), (1/4, 9/32)]
    def hit(x):
        return any(a < x < b for a,b in windows)
    return rows, sorted(set(vals)), [(x, hit(x)) for x in sorted(set(vals))]


def extended_typeII_assignments():
    # Two indivisible balanced prime modulus factors, exponent 1/4 each,
    # assigned whole to Q1,Q2,Q3 (bundling allowed).
    good = []
    rows = []
    for slots in product(range(3), repeat=2):
        u = [0.0, 0.0, 0.0]
        for s in slots:
            u[s] += 0.25
        u1,u2,u3 = u
        # Maynard lmm:ExtendedTypeII, delta=epsilon=0 closure:
        c1 = u2 < 1/16
        lower = max(1/10-u2, u2)
        upper = 1/10 - 3*u2/5
        c2 = lower < u3 < upper
        ok = c1 and c2
        rows.append((slots, tuple(u), c1, lower, u3, upper, c2, ok))
        if ok:
            good.append((slots, tuple(u)))
    return rows, good


def triple_assignments():
    rows=[]
    best=(-1,None)
    # two balanced primes assigned whole to Q or R
    for slots in product(range(2), repeat=2):
        q=r=0.0
        for s in slots:
            if s==0: q+=0.25
            else: r+=0.25
        # delta=0 source power threshold, suppressing mandatory log^-C:
        mmax=min(r, q/2)
        rows.append((slots,q,r,mmax))
        if mmax>best[0]: best=(mmax,(slots,q,r))
    return rows,best


def double_divisor_overgenerous():
    labels=list(CENTER)
    rows=[]
    for pair in combinations(labels,2):
        displayed=sum(CENTER[x] for x in pair)
        residual=1-displayed
        ok=residual <= 0.25  # zero-epsilon closure at root q=x^1/2
        rows.append((pair,residual,ok))
    return rows


def main():
    print("CENTER", CENTER, "sum=", sum(CENTER.values()))
    rows, vals, hits = subset_geometry()
    print("\nOriented nontrivial subproduct exponents:", vals)
    print("Lichtman balanced MainProp zero-slack windows: (0,1/32) U (1/4,9/32)")
    print("window hits:", hits)
    assert not any(hit for _,hit in hits)

    print("\nMaynard ExtendedTypeII modulus assignments")
    rows2, good = extended_typeII_assignments()
    for x in rows2:
        print(x)
    print("good assignments:", good)
    assert not good

    print("\nMaynard Triple balanced-semiprime modulus assignments")
    rows3,best=triple_assignments()
    for x in rows3:
        print(x)
    print("best power threshold for arbitrary M before log^-C:", best)
    assert abs(best[0]-0.125)<1e-12
    assert CENTER["Lambda"] > best[0]

    print("\nOver-generous DoubleDivisor: allow ANY two factors as the two displayed unweighted slots")
    dd=double_divisor_overgenerous()
    for x in dd:
        print(x)
    assert not any(x[2] for x in dd)

    print("\nFundamental/Type-I single-factor max:", max(CENTER.values()))
    assert max(CENTER.values()) < 0.5

    print("\nConclusion at center: survives all finite geometry tests above.")
    print("The relative-open box used in RESULT is the simplex intersection")
    print("Lambda,H1 in (0.175,0.185), H2,H3 in (0.315,0.325), sum=1.")
    print("All displayed inequalities have fixed margins there.")


if __name__ == "__main__":
    main()
