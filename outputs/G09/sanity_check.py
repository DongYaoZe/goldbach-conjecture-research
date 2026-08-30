import cmath, math

# Tiny finite-group normalization check for the sparse-model L^r obstruction.
N = 101
A = {0, 7, 19, 31, 43, 55, 67, 79, 91, 100}
rho = len(A) / N
f = [1.0 / rho if x in A else 0.0 for x in range(N)]
g = [1.0] * N
h = [f[x] - g[x] for x in range(N)]

def ft(v):
    return [sum(v[x] * cmath.exp(-2j * math.pi * r * x / N) for x in range(N)) / N for r in range(N)]

def lp(v, p):
    return sum(abs(z) ** p for z in v) ** (1.0 / p)

def conv(u, v, n):
    return sum(u[x] * v[(n-x) % N] for x in range(N)) / N

hf = ft(h)
ff = ft(f)
for p in (1.2, 1.5, 1.9, 2.0, 2.5, 3.0):
    print(f"Fourier l^{p}: {lp(hf,p):.12f}")
print(f"physical L2(h): {math.sqrt(sum(abs(z)**2 for z in h)/N):.12f}")
print(f"lower bound rho^(-1/2)-1: {rho**-0.5 - 1:.12f}")

# Check Fourier inversion for a two-fold convolution coefficient.
n = 37
lhs = conv(f, f, n)
rhs = sum(ff[r] * ff[r] * cmath.exp(2j * math.pi * r * n / N) for r in range(N))
print(f"convolution physical n={n}: {lhs:.12f}")
print(f"convolution Fourier  n={n}: {rhs.real:.12f} + {rhs.imag:.3e}i")
print(f"identity absolute error: {abs(lhs-rhs):.3e}")
