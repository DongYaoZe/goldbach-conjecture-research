from cmath import exp, pi
from math import gcd


def e_q(x, q):
    return exp(2j * pi * (x % q) / q)


def inv_mod(a, q):
    return pow(a % q, -1, q)


def kernel_direct(q, H, z0, z, nu):
    # G727/G781 normalization: (1/q) sum_{b mod q}^* e_q(-b z^2)
    # times sum_r e_q(b(z0+Hr)^2 + nu r).
    total = 0j
    for b in range(1, q):
        if gcd(b, q) != 1:
            continue
        inner = 0j
        for r in range(q):
            inner += e_q(b * ((z0 + H*r)**2 - z*z) + nu*r, q)
        total += inner
    return total / q


def close(a, b, tol=1e-9):
    return abs(a-b) < tol


def check_prime(q):
    count = 0
    for H in range(1, q):
        if gcd(H, q) != 1:
            continue
        Hinv = inv_mod(H, q)
        for z0 in range(q):
            for t in range(q):
                z = (z0 + H*t) % q
                if z == 0:
                    continue
                tminus = ((-z-z0) * Hinv) % q
                for nu in range(q):
                    K = kernel_direct(q, H, z0, z, nu)
                    formula = e_q(nu*t, q) + e_q(nu*tminus, q) - (1 if nu == 0 else 0)
                    assert close(K, formula), (q,H,z0,t,nu,K,formula)
                    centered = K - e_q(nu*t, q)
                    target = 0 if nu == 0 else e_q(nu*tminus, q)
                    assert close(centered, target), (q,H,z0,t,nu,centered,target)
                    count += 1
    return count


def check_fourier_inversion(q):
    # For arbitrary complex B on Z/qZ, the coherent physical branch
    # reconstructs B(t) exactly, while the centered remainder is
    # B(tminus) - mean(B).  This is the finite Fourier form of the
    # branch-centering tautology.
    H = 3 % q
    if gcd(H, q) != 1:
        H = 2
    z0 = 1
    t = 2
    z = (z0 + H*t) % q
    if z == 0:
        t = 3
        z = (z0 + H*t) % q
    Hinv = inv_mod(H, q)
    tminus = ((-z-z0) * Hinv) % q

    B = [complex((7*r*r + 3*r + 5) % 11, (5*r + 2) % 7) for r in range(q)]
    # Fourier convention: Bhat(nu)=(1/q) sum_r B(r)e_q(-nu r).
    Bhat = []
    for nu in range(q):
        Bhat.append(sum(B[r] * e_q(-nu*r, q) for r in range(q)) / q)

    branch = sum(Bhat[nu] * e_q(nu*t, q) for nu in range(q))
    assert close(branch, B[t])

    centered = sum(
        Bhat[nu] * (0 if nu == 0 else e_q(nu*tminus, q))
        for nu in range(q)
    )
    meanB = Bhat[0]
    assert close(centered, B[tminus] - meanB)
    return t, tminus, B[t], B[tminus], meanB


if __name__ == '__main__':
    primes = [3,5,7,11,13]
    total = 0
    for q in primes:
        total += check_prime(q)
    inv_checks = []
    for q in [5,7,11,13,17]:
        inv_checks.append((q, check_fourier_inversion(q)))
    print(f'prime_kernel_and_centered_branch_checks={total}')
    print('fourier_inversion_branch_centering=PASS')
    for q, data in inv_checks:
        print('q=', q, 't,tminus=', data[0], data[1], 'mean=', data[4])
    print('checks=PASS (diagnostic only)')
