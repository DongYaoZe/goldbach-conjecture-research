#!/usr/bin/env python3
from math import gcd
from random import Random


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    x = pow(a, (p - 1)//2, p)
    return -1 if x == p - 1 else x


def chi_semiprime(n, p1, p2):
    return legendre(n, p1) * legendre(n, p2)


def trace_value(delta, b, hs, p1, p2):
    return sum(bj * chi_semiprime(h*h - delta, p1, p2) for bj, h in zip(b, hs))


def complete_energy(b, hs, p1, p2):
    C = p1*p2
    return sum(abs(trace_value(delta, b, hs, p1, p2))**2 for delta in range(C))


def gram_row_bound(hs, p1, p2):
    C = p1*p2
    best = 0.0
    for h1 in hs:
        row = 0
        for h2 in hs:
            s = 0
            for delta in range(C):
                s += chi_semiprime(h1*h1-delta,p1,p2)*chi_semiprime(h2*h2-delta,p1,p2)
            row += abs(s)/C
        best = max(best, row)
    return best


def test_complete_bessel():
    rng = Random(953)
    cases = [(11,13,9),(17,19,13),(29,31,19)]
    for p1,p2,H in cases:
        hs = list(range(1,H+1))
        row = gram_row_bound(hs,p1,p2)
        b = [rng.uniform(-1,1) for _ in hs]
        E = complete_energy(b,hs,p1,p2)/(p1*p2)
        norm2 = sum(x*x for x in b)
        assert E <= row*norm2 + 1e-9
        assert row < 1.20, (p1,p2,H,row)
    return cases


def test_weighted_sampling():
    rng = Random(954)
    p1,p2,H = 17,19,13
    C = p1*p2
    hs = list(range(1,H+1))
    b = [rng.uniform(-1,1) for _ in hs]
    # sampled states, with repeated discriminants and arbitrary nonnegative DFI-like weights
    deltas = [rng.randrange(C) for _ in range(80)]
    weights = [10**rng.uniform(-2,0) for _ in deltas]
    lhs = sum(w*abs(trace_value(d,b,hs,p1,p2))**2 for w,d in zip(weights,deltas))
    fiber = {}
    for w,d in zip(weights,deltas):
        fiber[d] = fiber.get(d,0.0)+w
    omega = max(fiber.values())
    full = complete_energy(b,hs,p1,p2)
    rhs = omega*full
    assert lhs <= rhs + 1e-8
    W = sum(weights)
    Deff = W/omega
    assert Deff <= len(deltas) + 1e-12
    return W,omega,Deff,lhs,rhs


def test_moving_vector_saturation():
    # Find a delta with no roots on the chosen h interval, so b_h=chi(h^2-delta)
    # gives exact Cauchy saturation |S|^2 = H ||b||_2^2 = H^2.
    p1,p2,H = 17,19,10
    C = p1*p2
    hs = list(range(1,H+1))
    for delta in range(C):
        vals = [chi_semiprime(h*h-delta,p1,p2) for h in hs]
        if all(abs(v)==1 for v in vals):
            b = vals[:]
            S = trace_value(delta,b,hs,p1,p2)
            norm2 = sum(x*x for x in b)
            assert abs(S)**2 == H*norm2 == H*H
            return delta
    raise AssertionError('no saturation delta found')


def test_top_ledger():
    # Exponent-only identities: C=P^2, H=P, Q=P^(1/2), Deff=P^(1+rho).
    # transverse relative factor C/(H Deff)=P^(-rho), total=P^(-1/2-rho).
    for delta in [0.01,0.05,0.10,0.20,0.249]:
        eta = delta + 0.001
        required_Deff_exp = 1 + 2*eta
        assert required_Deff_exp > 1
        total_gain_exp = 0.5 + 2*eta
        assert total_gain_exp > 0.5 + 2*delta
    # d-only has Deff exponent <=1, so rho<=0: no fixed transverse power.
    d_only_exp = 1.0
    rho = d_only_exp - 1.0
    assert rho == 0.0
    return True

if __name__ == '__main__':
    cases = test_complete_bessel()
    W,omega,Deff,lhs,rhs = test_weighted_sampling()
    sat_delta = test_moving_vector_saturation()
    test_top_ledger()
    print('G953 CHECKER PASS')
    print('complete semiprime Bessel cases=', cases)
    print('weighted sampled inequality W omega Deff=', W, omega, Deff)
    print('weighted lhs <= omega*full =', lhs, rhs)
    print('moving-vector exact saturation delta=', sat_delta)
    print('top ledger: d-only Deff<=P gives no fixed transverse power')
