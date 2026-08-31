from math import isclose, log

checks = 0
for g in range(1, 16):
    for M in range(1, 80):
        m_phys = g * M
        for r in range(1, M + 1):
            if M % r:
                continue
            k = M // r
            E_phys = g * r
            assert k * E_phys == m_phys
            z = log(M / (g * r * r))
            assert isclose(log(k / E_phys), z, rel_tol=0.0, abs_tol=1e-14)
            checks += 1

        # h_tau(1) face: r=1 -> primitive divisor E'=1, original physical divisor E=g.
        k = M
        E_phys = g
        assert k * E_phys == m_phys
        assert isclose(log(k / E_phys), log(M / g), rel_tol=0.0, abs_tol=1e-14)
        checks += 1

# Target-gcd descent cannot resurrect the h_tau(1) state: primitive E'=1 forces d=(E',c)=1.
for c in range(1, 200):
    E_prime = 1
    from math import gcd
    assert gcd(E_prime, c) == 1
    checks += 1

print(f"PASS physical projection / gcd checks={checks}")
print("h_tau(1): primitive E'=1, original physical E=g")
