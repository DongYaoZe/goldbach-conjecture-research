from fractions import Fraction as F

SIG = F(11, 48)
BETA_LO = F(7, 13)
BETA_HI = F(13, 24)


def lin(beta, tau, theta):
    rho = beta - tau
    # HB smaller factor M=P^theta, larger factor L=P^(1-theta)
    u = rho + theta * tau          # residual absorbed into smaller factor
    v = (1 - theta) * tau
    x = beta
    s = min(u, v)
    # reverse absorption: residual goes into larger factor, smaller remains M
    u_rev = rho + (1 - theta) * tau
    v_rev = theta * tau
    s_rev = min(u_rev, v_rev)

    # exponents of the exact four-term q-average
    t1 = F(9,16) + F(3,4) * x
    t2 = F(1,2) + x - u / 4
    t3 = F(1,2) + x - v / 4
    t4 = F(7,16) + x
    cross = max(t2, t3)

    b2 = F(1,2) + beta - tau / 12  # Q P^(11/12) R
    b1 = F(11,20) + beta - tau / 5 # R Q^(11/10) P^(4/5)
    i2 = F(9,16) + beta - tau / 4  # R Q^(9/8) P^(3/4)
    pp = F(1,2) + beta - tau / 2   # q-family x residual x prime-powers

    return {
        "rho": rho, "u": u, "v": v, "s": s,
        "u_rev": u_rev, "v_rev": v_rev, "s_rev": s_rev,
        "t1": t1, "t2": t2, "t3": t3, "t4": t4, "cross": cross,
        "b2": b2, "b1": b1, "i2": i2, "pp": pp,
    }


def check_grid():
    checked = 0
    worst_gain = None
    worst_point = None
    # exact rational grid in the open beta strip; include tau endpoints for the inherited collar.
    for den in (2400, 4800):
        blo = int(BETA_LO * den) + 1
        bhi = int(BETA_HI * den)
        for bi in range(blo, bhi):
            beta = F(bi, den)
            if not (BETA_LO < beta < BETA_HI):
                continue
            tlo = 1 - beta
            thi = 12 * beta - 6
            if tlo > thi:
                continue
            # 41 exact tau samples including both collar edges.
            for j in range(41):
                tau = tlo + (thi - tlo) * F(j, 40)
                rho = beta - tau
                assert rho > 0
                # 41 exact HB samples theta in [1/3,1/2].
                for k in range(41):
                    theta = F(1,3) + (F(1,2) - F(1,3)) * F(k, 40)
                    z = lin(beta, tau, theta)
                    # Literal source lengths U,V<Q=N^(1/2)
                    assert z["u"] < F(1,2)
                    assert z["v"] < F(1,2)
                    # Four absorbed Type-II terms are power-saving.
                    assert max(z["t1"], z["t2"], z["t3"], z["t4"]) < 1
                    # Exact claimed uniform gain relative to Baker's critical second term.
                    rhs = z["b2"] - SIG * rho
                    assert z["t1"] <= rhs
                    assert z["t2"] <= rhs
                    assert z["t3"] <= rhs
                    assert z["t4"] <= rhs
                    # Type-I pre-envelope terms and prime powers are power-saving.
                    assert z["b1"] < 1
                    assert z["i2"] < 1
                    assert z["pp"] < 1
                    # Deep-descent trigger is safely beyond the trivial-saving threshold.
                    assert z["s"] > 2 * beta - 1
                    gain = (z["b2"] - max(z["t1"], z["t2"], z["t3"], z["t4"])) / rho
                    if worst_gain is None or gain < worst_gain:
                        worst_gain = gain
                        worst_point = (beta, tau, theta, z)
                    checked += 1
    return checked, worst_gain, worst_point


def exact_boundary_checks():
    beta = BETA_HI
    tau = 1 - beta
    rho = beta - tau
    # Limiting point where the uniform residual exponent is sharp.
    assert tau == F(11,24)
    assert rho == F(1,12)
    assert tau / (24 * rho) == SIG

    # At theta=1/2, small-factor absorption has cross term B2 * P^(-1/24),
    # which is exactly B2 * R^(-11/48) at this limiting point.
    z = lin(beta, tau, F(1,2))
    assert z["cross"] == z["b2"] - SIG * rho

    # The first Type-I term becomes critical at the inherited upper beta/lower tau corner.
    assert z["b1"] == 1
    # Other easy terms retain margin there.
    assert z["i2"] == F(95,96)
    assert z["pp"] == F(13,16)

    # Reverse absorption has no uniform residual gain at the HB endpoint theta=1/3:
    # its smaller variable remains P^(1/3), and the cross term equals Baker B2.
    theta = F(1,3)
    z2 = lin(F(13,24), F(1,2), theta)
    # This point is the limiting upper collar edge; rho=1/24.
    rev_cross = F(1,2) + z2["rho"] + F(11,12) * F(1,2)  # B2 directly
    # Exact reverse four-term cross exponent using s_rev=tau/3.
    reverse_cross = F(1,2) + F(13,24) - z2["s_rev"] / 4
    assert z2["s_rev"] == F(1,6)
    assert reverse_cross == z2["b2"]

    # Closed-form margins for T1/T4 after extracting R^(-11/48) from B2.
    # At any collar point these reduce to the following linear forms.
    # Test the potentially smallest inherited corner beta=13/24, tau=11/24.
    m1 = (beta + 7 * tau - 3) / 48
    m4 = (-11 * beta + 7 * tau + 3) / 48
    mcross = (-11 * beta + 13 * tau) / 48
    assert m1 > 0
    assert m4 > 0
    assert mcross == 0


def coefficient_collision_check(limit=20000):
    # Finite sanity check of the representation-count phenomenon only.
    # For squarefree r, |kappa(r)|=2^omega(r). We verify the crude bound
    # sum_{r|u, r squarefree} 2^omega(r) <= tau(u)^3 on a finite range.
    import math
    def factor(n):
        out=[]
        p=2
        while p*p<=n:
            if n%p==0:
                e=0
                while n%p==0:
                    n//=p; e+=1
                out.append((p,e))
            p += 1 if p==2 else 2
        if n>1: out.append((n,1))
        return out
    def divisors_from_fac(fac):
        ds=[1]
        for p,e in fac:
            ds=[d*(p**j) for d in ds for j in range(e+1)]
        return ds
    checked=0
    for u in range(1, limit+1):
        fac=factor(u)
        tau=1
        for _,e in fac: tau*=e+1
        s=0
        for r in divisors_from_fac(fac):
            fr=factor(r)
            if all(e==1 for _,e in fr):
                s += 2**len(fr)
        assert s <= tau**3
        checked += 1
    return checked


if __name__ == "__main__":
    checked, worst_gain, worst_point = check_grid()
    exact_boundary_checks()
    cchecked = coefficient_collision_check()
    beta, tau, theta, z = worst_point
    print(f"rational exponent cells checked: {checked}")
    print(f"finite coefficient-collision values checked: {cchecked}")
    print(f"worst sampled residual-gain exponent: {worst_gain} = {float(worst_gain):.9f}")
    print(f"target uniform exponent: {SIG} = {float(SIG):.9f}")
    print(f"worst sampled point beta={beta}, tau={tau}, theta={theta}")
    print("exact limiting sharpness: beta=13/24, tau=11/24, theta=1/2 gives 11/48")
    print("reverse absorption no-gain check: PASS")
    print("G415 finite exact checks: PASS")
