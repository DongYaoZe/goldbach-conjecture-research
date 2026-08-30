from fractions import Fraction
from itertools import combinations_with_replacement

# G134 reproducibility probe.  This is finite combinatorial evidence only.
# Exponents are measured in units 1/12 and eta_max = 4/12 = 1/3.
M = 12
T = 4

# h(t) := (log N / S(N)) * t F(t), sampled at t=j/12.
# This hand-recorded candidate is checked exactly below; it is NOT claimed
# to solve the continuum problem.
h = {
    1: Fraction(-8, 1),
    2: Fraction(-2, 1),
    3: Fraction(-2, 1),
    4: Fraction(-1, 2),
}


def physical(exps):
    """Return W_F/S on the exponent grid for one squarefree cell."""
    k = len(exps)
    ans = Fraction(0, 1)
    for mask in range(1, 1 << k):
        s = 0
        r = 0
        for i, e in enumerate(exps):
            if (mask >> i) & 1:
                s += e
                r += 1
        if s <= T:
            ans += (-1 if r % 2 else 1) * h[s]
    return ans


def centered(exps):
    """Return the normalized bulk coefficient C_F/S = W_F/S + mu(m)."""
    return physical(exps) + (-1 if len(exps) % 2 else 1)


def all_cells(total_max=M):
    # Generate nondecreasing exponent multisets with total exponent <= 1.
    # Repetitions model distinct primes in the same multiplicative size box.
    for k in range(2, total_max + 1):
        for exps in combinations_with_replacement(range(1, total_max + 1), k):
            if sum(exps) <= total_max:
                yield exps


def plateau_omega3(c=Fraction(7, 5), x=1, y=1):
    # If F is constant c at x, y and x+y, then the physical Omega=3
    # core with one rough prime is exactly zero:
    # -x*c - y*c + (x+y)*c = 0.
    return -Fraction(x) * c - Fraction(y) * c + Fraction(x + y) * c


if __name__ == "__main__":
    assert plateau_omega3() == 0

    worst = None
    count = 0
    bad = []
    for exps in all_cells():
        count += 1
        c = centered(exps)
        if worst is None or c < worst[0]:
            worst = (c, exps, physical(exps))
        if c < 0:
            bad.append((exps, c, physical(exps)))

    print(f"grid=1/{M}, eta_max={T}/{M}, cells={count}")
    print("h samples:", {f"{j}/{M}": str(v) for j, v in h.items()})
    print("plateau Omega3 identity: PASS")
    print("negative centered grid cells:", len(bad))
    print("worst centered cell:", worst)
    if bad:
        print("first bad cells:")
        for item in bad[:20]:
            print(item)
        raise SystemExit(1)
    print("finite-grid signed feasibility check: PASS")
