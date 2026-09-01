# G838 TRACE

Date: 2026-09-01  
Logical session: `s_d625a815f73843bebc778405`

## Task

Execute `tasks/G838.md`: start from the frozen G792 norm-one skew projector / nonseparable pair pre-trace and attempt a genuine power estimate for its geometric side while preserving the common physical `k` and DFI `r` phase, without factorizing into two positive one-side norms.

Hard fences maintained:

- one fixed adversarial even target `N` throughout;
- no target averaging;
- no reuse of physical Möbius/kappa/root-number signs after inherited positivity;
- unfinished siblings not used as proved evidence;
- every positive literature theorem checked directly in a primary source;
- no Lean/lake;
- no push;
- all writes restricted to `outputs/G838`.

The task write fence conflicts with the shared protocol request to append `audit/ACTIVITY.jsonl`; therefore no shared audit file was mutated. This child-local TRACE is the complete activity record.

## 1. Frozen inputs

Read and hash-validated through Local Shell:

```text
593a71c44605642fe31399899ba3e9630897ea6135984e2b29ed721e07adb0f0  tasks/G838.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
```

G792's recorded `RESULT.sha256` matched its fresh file hash. G793 was frozen and hash-valid. G837 had no output directory when checked and was not used.

## 2. Starting mathematical interface

From G792:

- exact skew transfer with transverse Bezout coordinate;
- exact norm-one common-base projector `Pi_g`;
- positive nonseparable DFI pair test
  `F=(1/q) sum_r^* e_q(-rd) f_r^+ box-times f_r^-`;
- positive square retains `q^-2 sum_{r,r'} e_q((r-r')d)`;
- geometric side decomposes into `D x D`, `D x O`, `O x D`, `O x O`;
- `O x O` is the hard pair geometry;
- transverse Parseval is exact:
  `||Pi_g U_d||_2^2 = sum_k |B_d(k)|^2`.

The Parseval identity was treated as crucial: the physical trace is diagonal in the common base `k`, rather than a generic dense matrix in two independent material frequencies.

From G649/G743/G749:

- hostile raw energy `P^(6+o(1))`;
- sufficient target `P^(11/2-2delta+o(1))`;
- missing gain `P^(1/2+2delta)`;
- repaired local character/cusp normalization can be compensated only while the common DFI packet stays coherent;
- globally the common `q` must remain in the same estimate;
- at top `Q=P^(1/2+o(1))`, an ideal full common-channel gain leaves `P^(2delta)` still required from pair/common-`k` geometry.

From G793:

- matrix amplification of the PSD Schur step supplies no hidden power;
- phase-blind PSD covering cannot erase `e_q(-rd)` and later reuse its orthogonality.

## 3. New exact common-k Fourier calculation

I isolated the classical coprime orbital model

```text
F_C(k) = 1_{(k,C)=1} S(A k, B k; C),   (AB,C)=1.
```

For an odd prime `p`, opened both the Kloosterman sum and complete Fourier transform in `k`:

```text
Fhat_p(h)
 = sum_{x mod p}^* sum_{k mod p, k != 0}
   e_p(k(Ax+B/x+h)).
```

For each fixed `x`, the nonzero-`k` sum is `p-1` when

```text
A x^2 + h x + B = 0 mod p
```

and `-1` otherwise. The root count is

```text
1 + Legendre(h^2 - 4AB, p).
```

Therefore the exact identity is

```text
Fhat_p(h) = 1 + p Legendre(h^2 - 4AB, p).
```

This corrected an initial mental route through the identity
`S(Ak,Bk;p)=S(1,AB k^2;p)` for nonzero `k`: that substitution by itself misses the exceptional `k=0` contribution. The direct root-count derivation automatically keeps the constant term and is cleaner.

For odd squarefree `C`, CRT scales `A,B,h` locally by the same unit. The discriminant is multiplied by a square, so the Legendre symbol is unchanged. Hence

```text
Fhat_C(h)
 = product_{p|C} (1 + p Legendre(h^2-4AB,p))
 = sum_{s|C} s chi_s(h^2-4AB).
```

I also derived the arbitrary-modulus unrestricted identity

```text
sum_{k mod C} S(Ak,Bk;C)e_C(hk)
 = C * #{x mod C unit : A x^2 + h x + B = 0 mod C}.
```

No external theorem is needed for these identities.

## 4. Diagnostic computation of the new identities

Before drafting the final checker, ran a Local Shell Python diagnostic over primes `5,7,11,13,17,19` and squarefree composites `15,35,55,77`.

Observed maximum floating discrepancy:

```text
6.160489585527102e-12
```

between the direct finite Fourier sums and the exact root-count/product formulas.

This was diagnostic only; the result is proved algebraically in `RESULT.md`.

## 5. Smooth Poisson and balanced semiprime power ledger

For smooth `W`, periodization plus Poisson gives

```text
T_C = (K/C) sum_{s|C} s sum_h W_hat(hK/C) chi_s(h^2-4AB).
```

On the clean balanced two-orbit sector

```text
C = p1 p2 ~ P^2,
p1,p2 ~ P,
K ~ P,
H=C/K ~ P,
```

trivial bounds alone give:

```text
s=1       : O(1)
s=p1 or p2: O(P)
s=C       : O(P^2) trivially
```

while direct Weil on the original `k`-trace is `O(P^2)`.

Thus the proper-conductor terms have an actual fixed factor `P^-1` or more of saving. The only critical term is

```text
K * sum_{h length ~ sqrt(C)} chi_C(h^2-Delta) W_hat(...).
```

A `C^-eta` saving in this full-conductor one-dimensional character trace would produce `P^-2eta`; after an ideal top DFI common-channel `P^-1/2`, `eta>delta` is exactly sufficient for the remaining I30 common-`k` power on this sector.

No such uniform theorem was promoted without a source.

## 6. Literature search and primary-source audit

A current web search found the July 2026 preprint:

- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

Directly opened the arXiv primary full-text HTML and read:

- Theorem 1.1, lines 32--38 in the retrieved primary source;
- the square-root-length discussion, lines 42--50;
- the prime-modulus proof sketch, lines 89--113.

The theorem states a general-modulus dense bilinear Kloosterman estimate. At `N=sqrt(C)`, it gives a `C^-1/32` saving over the critical operator scale.

Status check:

- arXiv submission history: only `v1`, 27 July 2026;
- Valentin Blomer's current publication page lists the paper among submitted preprints;
- Alexandru Pascadi's current research page lists it as a 2026 preprint;
- no correction/replacement/withdrawal was found as of 1 September 2026.

No theorem from a tertiary page was used positively.

## 7. Why the newest bilinear power does not attach

The physical common-`k` selector picks a partial permutation graph `n=lambda m` from the dense matrix

```text
K_C(m,n)=S(a m,n;C).
```

At `N=sqrt(C)`, Blomer--Pascadi gives

```text
||K_C|| <= C^(31/32+o(1)).
```

The selector matrix has rank `N` and nuclear norm `~N`. Thus operator duality gives only

```text
N*C^(31/32) = C^(47/32),
```

whereas direct Weil on the selected `N` entries gives `C`.

So the source theorem's genuine `C^-1/32` saving cannot be transferred to the common-`k` diagonal by a black-box matrix/operator step. This is an exact rank/nuclear-norm mismatch, not merely a heuristic failure.

The primary paper's proof sketch is consistent with this: its power comes after two Cauchy steps from a four-variable quadratic-character moment, while the G838 transform exposes a one-dimensional full-conductor character trace.

## 8. DFI phase chronology

G792's `r,r'` phase survives positively as

```text
q^-2 sum_{r,r'}^* e_q((r-r')d).
```

After the new `k` transform, a classical orbital cell would become a joint object of the shape

```text
q^-2 sum_{r,r'} e_q((r-r')d)
     sum_h W_{q,r,r',d}(h)
       chi_{C_{r,r',d}}(h^2 - Delta_{r,r',d}).
```

This is potentially the correct extra-dimensional object. However G792 intentionally leaves `f_r^+`, `f_r^-` abstract and does not supply the uniform source-level formulas mapping `r,r'` to the Kloosterman arguments/discriminant. Therefore no bare `r` orthogonality or stationary-phase saving was claimed.

The next source-facing derivation must expose that exact `r,r' -> Delta` map while retaining `q`.

## 9. Files written

Only under `outputs/G838`:

```text
RESULT.md
TRACE.md
CHECKER.py
```

`RESULT.sha256` is added only after final checking/freeze.

## 10. Final hostile verification

Final checker run passed:

```text
G838 CHECKER PASS
prime Fourier cases= 1152
squarefree composite Fourier cases= 776
arbitrary-modulus root-count cases= 324
max numerical error= 9.322637553402805e-12
proper-conductor exponents P^ [0, 1, 1] vs full P^ 2
BP black-box diagonal exponent C^ 1.46875 vs direct C^ 1
```

`git diff --check -- outputs/G838` returned success.

Scoped Git status before freeze was exactly:

```text
?? outputs/G838/
```

All child writes performed in this session were under `outputs/G838`; no shared synthesis/audit file was modified.

Secret scan restricted to `outputs/G838/*` returned zero findings.

Freeze/hash verification completed:

```text
RESULT_SHA256=8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1
RESULT.sha256 match=True
RESULT.md read-only=True
```

Final inventory is exactly `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md` under `outputs/G838`.

No mathematical claim was upgraded by mechanical verification. I30 and Goldbach remain OPEN.
