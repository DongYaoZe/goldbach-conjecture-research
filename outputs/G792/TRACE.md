# G792 TRACE

Date: 2026-09-01  
Logical session: `s_4d8b8dbdc47efbc4a176f32f`

## Task

Execute `tasks/G792.md`: construct the I30 skew-diagonal pair trace / relative trace with unequal repaired widths `w_+,w_-`, preserve the common base `k` with one count, keep the DFI common residue coherent, derive spectral/geometric sides, and identify an endpoint capable of the missing `P^(1/2+2delta)` saving.

Hard fences honored:

- fixed adversarial even target;
- no target averaging;
- no reuse of physical signs after inherited positivity;
- G743 normalization closure treated only as candidate unless independently reconstructed;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G792`.

Because the task packet forbids writes outside `outputs/G792`, no shared `audit/ACTIVITY.jsonl` mutation was made; this file is the child-local activity trace.

## 1. Environment / durable execution

- Local Shell MCP version observed: 4.2.1.
- Workspace root observed: `D:\Documents`.
- Goldbach workspace used: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`.
- Durable Goal-mode session started before substantive work.

## 2. Task/protocol reads

Read directly:

```text
5fefda4c6f15df4d1cf6eec528be5562c7bc061a89222aa6e02ad7aa0b8c4222  tasks/G792.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

Task required `RESULT.md`, `TRACE.md`, read-only freeze, `RESULT.sha256`, scope validation, secret scan, and durable completion.

## 3. Frozen ancestry validation

Before using parent/sibling results as frozen evidence, recorded hashes were compared against fresh SHA-256 values.

Validated:

```text
outputs/G743/RESULT.md  95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  MATCH
outputs/G744/RESULT.md  10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640  MATCH
outputs/G649/RESULT.md  01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  MATCH
outputs/G665/RESULT.md  59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  MATCH
```

Use discipline:

- G744 supplied the candidate skew-period direction and low-`r` channel framing.
- G649 supplied the pre-G743 physical `P^6` raw ledger and `P^(11/2-2delta)` target.
- G743 was read only as candidate background for its new compensation lemma; that compensation was **not** promoted to proved input in G792.

## 4. Primary sources read directly

### Drappeau local TeX

Directly inspected:

```text
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
```

Identified title/author in the TeX:

- Sary Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*.

Inspected lines 479--501, which print the Kuznetsov formula for Dirichlet multiplier systems and general singular cusps, with holomorphic, Eisenstein and Maaß spectral terms and same/opposite-sign geometric Kloosterman sums.

### Hu--Petrow--Young published primary source

Fresh web search located and directly opened the accepted/published PDF:

- Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`.

Inspected:

- introduction explaining PBK from a pre-trace formula followed by left/right unipotent integration;
- Theorem 2.3 pointwise adelic pre-trace decomposition;
- Section 2.2 formula integrating the kernel over `[N]^2`.

PDF pages containing those statements were also visually inspected through the PDF screenshot interface.

No withdrawn/corrected theorem was used positively.

## 5. Main mathematical derivation

### 5.1 Exact skew transfer

For `g=(w_+,w_-)`, write `w_+=ga`, `w_-=gb`, choose Bezout integers `u,v` with `au+bv=1`, and define

```text
U(y) = integral_0^1 F_+(w_- x + u y) conjugate(F_-(w_+ x - v y)) dx.
```

Fourier expansion gives the exact identity

```text
U(y) = sum_t A_{a t} conjugate(B_{b t}) e(t y).
```

This independently sharpens G744's statement: the skew period does not merely say the indices are proportional; the transverse Bezout coordinate records the proportionality parameter as a Fourier mode.

### 5.2 Coherent gcd projector

Defined

```text
Pi_g H(y) = (1/g) sum_{h mod g} H(y+h/g).
```

This is the orthogonal Fourier projector to frequencies divisible by `g`; therefore

```text
Pi_g U(y) = sum_k A_{w_+ k} conjugate(B_{w_- k}) e(g k y).
```

So the exact physical common base `k` is selected once.

Prime-power factorization was derived:

```text
Pi_g = product_{p^nu || g} Pi_{p^nu}.
```

Each factor is norm one. Hence the correction is coherent/local and does not cost `g` by positive splitting.

A one-frequency example shows sharpness: the projector itself gives no cancellation or fixed `P`-power saving.

### 5.3 Varying repaired widths

Because `w_chi` varies by repaired character/cusp pair, defined the direct-sum operator

```text
boldPi = direct_sum_alpha Pi_{g_alpha}.
```

Its norm is one. This keeps character/cusp coefficients as one vector packet rather than Cauchy-separating them.

No claim was made that the one-PGL2 HPY theorem already implements this full two-moving-group block operator.

### 5.4 Nonseparable DFI pair test

At fixed `(q,d,xi)` defined

```text
F_{q,d,xi} = (1/q) sum_r^* e_q(-rd) f^+_r box-times f^-_r.
```

Then used the positive convolution square

```text
H = F^* * F.
```

Exact expansion:

```text
H = (1/q^2) sum_{r,r'}^* e_q((r-r')d)
    ((f^+_r)^* * f^+_{r'}) box-times ((f^-_r)^* * f^-_{r'}).
```

This retains common DFI covariance and positivity simultaneously.

### 5.5 Pair trace sides

Tensoring the source-backed one-group pre-trace kernels and applying the skew transfer/projector to the material-frequency Whittaker coordinate yields:

- spectral side: exact products `rho_+(w_+ k) conjugate(rho_-(w_- k))` with coherent source packet;
- geometric side: `r,r'`-correlated products of the two one-side diagonal/Kloosterman orbital kernels, with four orbit types `D x D`, `D x O`, `O x D`, `O x O`.

The `O x O` term is the hard pair geometry.

### 5.6 Parseval / endpoint

The transverse variable gives

```text
||Pi_g U_d||_2^2 = sum_k |B_d(k)|^2.
```

Therefore the I30 target becomes a projected skew-transfer `L^2` estimate.

Using the frozen G649 physical ledger, the needed relative gain remains

```text
P^(-1/2-2delta).
```

On `q ~ Q`, if one optimistically gets full DFI-channel gain `Q^-1`, the additional required pair-trace/common-`k` factor is

```text
Q / P^(1/2+2delta).
```

At top scale `Q=P^(1/2+o(1))`, this leaves `P^(-2delta+o(1))` beyond the square-root DFI channel.

No current audited theorem proves this endpoint.

## 6. Diagnostic history

Created `outputs/G792/CHECKER.py` using only the Python standard library.

First run used an unnecessarily dense numerical quadrature and timed out at 60 seconds. No mathematical failure occurred. The checker was reduced to an alias-free 512-point discrete Fourier grid on a smaller but still representative width box.

Final run:

```text
G792 CHECKER PASS
skew/projector random cases= 128
max numerical error= 6.076240065327036e-14
CRT projector factorizations checked= 40
single-common-k sharpness checked
nonseparable r-channel F*F phase bookkeeping checked
```

The checker is diagnostic only.

## 7. Result classification

New proved content:

- exact skew-transfer generating function;
- Bezout-choice independence after skew selection;
- exact common-base `k` projector;
- orthogonal/norm-one property;
- CRT prime-power factorization;
- no-free-saving sharpness;
- nonseparable DFI pair-test and positive-square phase algebra.

Source-facing construction:

- pair pre-trace / relative-trace spectral and geometric sides at fixed admissible one-side source data.

Still open:

- a uniform moving repaired pair-Hecke implementation across all character/cusp labels;
- an analytic estimate of the correlated pair trace producing `P^(-1/2-2delta)`;
- G743's full p-adic normalization compensation within this task;
- I30;
- Goldbach.

## 8. Files written

Only under `outputs/G792`:

```text
CHECKER.py
RESULT.md
TRACE.md
```

`RESULT.sha256` is added during final freeze/verification.

## 9. Final hostile verification

Final checker rerun passed with the same diagnostic output and maximum numerical error `6.076240065327036e-14`.

Scoped Git validation before freeze:

```text
?? outputs/G792/
SCOPE_VALIDATE PASS: intended child-owned paths are only outputs/G792/*
```

`git diff --check -- outputs/G792` returned success.

Secret scan restricted to `outputs/G792/*` returned zero findings.

No RESULT claim was upgraded during verification: G743 compensation remains candidate-only here; I30 and Goldbach remain OPEN.

Freeze verification:

```text
RESULT_SHA256=de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1
RESULT_READONLY=True
RESULT.sha256 matches RESULT.md=True
```

Final inventory is exactly `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md` under `outputs/G792`.
