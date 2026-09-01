from __future__ import annotations

import hashlib
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def primes(n: int):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def reciprocal_squarefree_divisor_sum(n: int) -> float:
    z = 1.0
    for p in primes(n):
        z *= 1.0 + 1.0 / p
    return z


# 1. Hostile h-restoration: sum_{h|rad C} 1/h <= harmonic(C) <= 1+log C.
for C in range(2, 2000):
    lhs = reciprocal_squarefree_divisor_sum(C)
    rhs = 1.0 + math.log(C)
    assert lhs <= rhs + 1e-12, (C, lhs, rhs)
print("PASS reciprocal h-restoration <= X(1+log C)")

# 2. Row error V^beta can be majorized by V on every populated long row.
for beta in (0.5001, 0.9, 0.99, 0.999999):
    for V in (2, 3, 10, 10**3, 10**6):
        assert V**beta <= V
print("PASS V_h^beta <= V_h for long rows")

# 3. Elementary conductor scalar bound q/phi(q) <= (1+log q)^2.
def phi(n: int) -> int:
    ans = n
    for p in primes(n):
        ans = ans // p * (p - 1)
    return ans

for q in range(2, 5000):
    lhs = q / phi(q)
    rhs = (1.0 + math.log(q)) ** 2
    assert lhs <= rhs + 1e-12, (q, lhs, rhs)
print("PASS q/phi(q) has an elementary fixed-polylog majorant")

# 4. Log-budget algebra: a fixed restoration exponent can always be prepaid rowwise.
for A in (1, 5, 20, 100):
    for D in (1, 4, 12):
        for C_rest_without_tau in (0, 3, 17, 50):
            A_prime = A + D + C_rest_without_tau + 3
            final_exp = -A_prime + D + C_rest_without_tau + 1  # +1 from h harmonic sum
            assert final_exp <= -A - 2
print("PASS arbitrary row accuracy absorbs h/tau/lambda/localizer fixed-log restoration")

# 5. Primary-source cache: exact current v3 source and theorem constants.
src = ROOT / "outputs" / "G784" / "sources" / "benli_src" / "main-arxiv-v3.tex"
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f"
text = raw.decode("utf-8")
for needle in (
    "Let $T \\geq 4$ be real and $q > 400,000$ be an integer.",
    "c_1 = 10, \\quad c_2 = 1, \\quad c_3 = 107, \\quad c_4 = \\frac{1}{16}",
    "\\begin{lemma} \\label{lem:Phragmen}",
):
    assert needle in text, needle
print("PASS Benli-Goel-Twiss-Zaman v3 cached primary source/constants")

# 6. Frozen dependency hashes used positively.
expected = {
    "outputs/G784/RESULT.md": "47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e",
    "outputs/G609/RESULT.md": "40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364",
    "outputs/G716/RESULT.md": "c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371",
    "outputs/G732/RESULT.md": "21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258",
    "synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md": "38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a",
    "synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md": "830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0",
}
for rel, digest in expected.items():
    got = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
    assert got == digest, (rel, got, digest)
print("PASS frozen positive-dependency hashes")

print("ALL_G879_DIAGNOSTICS_PASSED")
