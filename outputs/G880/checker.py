import cmath
import math


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def pv_bound(q):
    return 2.0 * math.sqrt(q) * (1.0 + math.log(q))


def max_interval_character_sum_prime(p):
    vals = [legendre(n, p) for n in range(p)]
    best = 0
    for start in range(p):
        s = 0
        for length in range(1, p + 1):
            s += vals[(start + length) % p]
            best = max(best, abs(s))
    return best


def gaussian_inverse(z, T=10.0, n=200000):
    # G880 normalization: W(tau)=sqrt(2*pi) exp(-tau^2/2),
    # F(z)= integral W(tau)e^{itau z} d tau/(2*pi)=exp(-z^2/2).
    h = 2 * T / n
    acc = 0j
    for j in range(n + 1):
        t = -T + j * h
        w = math.sqrt(2 * math.pi) * math.exp(-0.5 * t * t)
        coeff = 0.5 if j in (0, n) else 1.0
        acc += coeff * w * cmath.exp(1j * t * z)
    return (h / (2 * math.pi)) * acc


def main():
    # Exact phase identity behind the derivative-to-k reconstruction.
    phase_err = 0.0
    samples = [
        (2.0, 3.0, 5.0, 0.7),
        (7.0, 11.0, 13.0, -2.3),
        (19.0, 2.0, 17.0, 4.1),
    ]
    for k, g, M, tau in samples:
        lhs = cmath.exp(2j * tau * math.log(k)) * cmath.exp(-1j * tau * math.log(g * M))
        rhs = cmath.exp(1j * tau * math.log(k * k / (g * M)))
        phase_err = max(phase_err, abs(lhs - rhs))

    # Physical ratio identity when E_phys = g M / k.
    ratio_err = 0.0
    for k, g, M, _ in samples:
        E = g * M / k
        ratio_err = max(ratio_err, abs(math.log(k / E) - math.log(k * k / (g * M))))

    # Fourier inversion diagnostic for the exact d tau/(2*pi) convention.
    fourier_err = 0.0
    for z in (-2.0, -0.5, 0.0, 0.8, 2.2):
        approx = gaussian_inverse(z)
        target = math.exp(-0.5 * z * z)
        fourier_err = max(fourier_err, abs(approx - target))

    # Finite diagnostic for the elementary Pólya--Vinogradov envelope.
    pv_ratios = []
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        best = max_interval_character_sum_prime(p)
        bound = pv_bound(p)
        if best > bound + 1e-12:
            raise AssertionError((p, best, bound))
        pv_ratios.append(best / bound)

    assert phase_err < 1e-12, phase_err
    assert ratio_err < 1e-12, ratio_err
    assert fourier_err < 5e-7, fourier_err

    print("G880 checker PASS")
    print(f"max phase identity error: {phase_err:.3e}")
    print(f"max physical ratio identity error: {ratio_err:.3e}")
    print(f"max Gaussian inverse error: {fourier_err:.3e}")
    print(f"max finite PV/bound ratio: {max(pv_ratios):.6f}")
    print("Finite checks are diagnostic only; RESULT.md contains the exact proofs.")


if __name__ == "__main__":
    main()
