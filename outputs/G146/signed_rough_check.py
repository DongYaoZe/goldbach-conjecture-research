from __future__ import annotations

import math


def dickman_grid(u_max: float = 8.0, h: float = 1e-5):
    """Return grid values for Dickman's rho, rho=1 on [0,1], u rho'(u)=-rho(u-1)."""
    delay = round(1.0 / h)
    nmax = round(u_max / h)
    rho = [1.0] * (delay + 1)
    for i in range(delay, nmax):
        u0 = i * h
        u1 = (i + 1) * h
        f0 = -rho[i - delay] / u0
        f1 = -rho[i + 1 - delay] / u1
        rho.append(rho[i] + 0.5 * h * (f0 + f1))
    return rho, h


def rho_at(rho, h, u: float) -> float:
    j = int(round(u / h))
    return rho[j]


def mobius_spf(nmax: int):
    mu = [0] * (nmax + 1)
    spf = [0] * (nmax + 1)
    primes = []
    mu[1] = 1
    spf[1] = nmax + 1
    for n in range(2, nmax + 1):
        if spf[n] == 0:
            spf[n] = n
            primes.append(n)
            mu[n] = -1
        for p in primes:
            m = p * n
            if m > nmax:
                break
            spf[m] = p
            if n % p == 0:
                mu[m] = 0
                break
            mu[m] = -mu[n]
    return mu, spf


def finite_rough_harmonic(p: int, exponents: list[float]):
    xmax = int(p ** max(exponents))
    mu, spf = mobius_spf(xmax)
    out = []
    running = 1.0  # c=1
    targets = [(int(p ** u), u) for u in exponents]
    targets.sort()
    ti = 0
    for c in range(2, xmax + 1):
        if mu[c] and spf[c] > p:
            running += mu[c] / c
        while ti < len(targets) and c >= targets[ti][0]:
            out.append((targets[ti][1], running))
            ti += 1
    while ti < len(targets):
        out.append((targets[ti][1], running))
        ti += 1
    return out


def main():
    rho, h = dickman_grid(8.0, 1e-5)
    print('Dickman rho values (pure numerical DDE check):')
    for u in [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 7.0, 8.0]:
        r = rho_at(rho, h, u)
        shell_density = -rho_at(rho, h, u - 1.0) / u if u > 1 else 0.0
        print(f'u={u:>3.1f}  rho(u)={r:.12g}  rho(u)-1={r-1:.12g}  rho_prime(u)={shell_density:.12g}')

    print('\nFinite rough harmonic checks: H_p(u)=sum_{c<=p^u, P^-(c)>p} mu(c)/c')
    for p, exps in [(31, [1.5, 2.0, 2.5, 3.0, 3.5, 4.0]), (101, [1.5, 2.0, 2.5, 3.0])]:
        print(f'p={p}')
        for u, val in finite_rough_harmonic(p, exps):
            target = rho_at(rho, h, u)
            print(f'  u={u:>3.1f}  finite={val:.12g}  rho={target:.12g}  diff={val-target:+.3e}')

    # Geometry for rho_p=1/10: p c d <= N and d>p imply c < N/p^2 = p^8.
    r8 = rho_at(rho, h, 8.0)
    print('\nFixed-power G132/G146 geometry:')
    print('rho_p=1/10 => maximal exponent ratio u_max=(1-2*rho_p)/rho_p=8')
    print(f'rho_Dickman(8)={r8:.12g}')
    print(f'c>1 harmonic residual rho(8)-1={r8-1:.12g}')
    print('This is a fixed constant, not an h(N)->infinity asymptotic saving.')


if __name__ == '__main__':
    main()
