# G852 TRACE — uniform two-log removal lemma

Date: 2026-09-01
Durable session: `s_abaaed2bca6d7da7f6ba4dc6`

## Assignment and hard constraints

Read `tasks/G852.md` and `00_RESEARCH_PROTOCOL.md` first. The task is to prove a standalone module that removes/normalizes the two logarithmic weights produced by applying Heath–Brown separately to the two Bado prime variables, uniformly over all dyadic/subinterval boxes, while preserving the source Siegel–Walfisz and 1-bounded coefficient classes with only fixed logarithmic cost.

Hard constraints retained throughout:

- fixed adversarial even target `N`; no average-target substitution;
- preserve Möbius/sieve/sign chronology and one-count;
- no Lean/lake;
- no push;
- write only under `outputs/G852`;
- external theorem interfaces used positively must be checked from primary sources and current status;
- Goldbach remains OPEN absent a complete independently audited proof.

## Dependency gate chronology

The packet explicitly warned that G824 and G830 were unfinished at dispatch. At the G852 gate:

- G824 had become frozen: `RESULT.md` read-only, `RESULT.sha256` present and matching. SHA-256 `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
- G830 had a `RESULT.md`, but it was not read-only and had no `RESULT.sha256`. Its separate `BLIND_FREEZE` was hash-valid, but the final result was not frozen, so G830 was not admitted as positive evidence.
- G850 and G851 had no `RESULT.md` at the gate.
- G800 was frozen/hash-valid and was used to identify the exact two-log defect. SHA-256 `3b6bccab19a9b760ac8be755f33f4c6b63b65a90f7cbef859dd0751da2d81ac5`.
- G799 was used as navigation/checking aid only; every positive source claim used by G852 was independently re-opened in the primary source.

G824 was eligible but not needed mathematically. G830/G850/G851 were not used positively.

## Primary source audit

### Lichtman

Primary source read directly from `literature/lichtman_2309.08522_source.tar`, SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Checked the exact TeX for:

- Definition of the Siegel–Walfisz condition;
- Heath–Brown identity, one `log n_1` per application;
- divisor-function-in-progressions Proposition 3.2 and its explicit one-log extension;
- separation lemma for coupled inequalities into short intervals;
- preservation of SW under divisor cutoff;
- lower 1-bounded convolution proposition;
- proof of the well-factorable Type-II theorem, especially the reduction to arbitrary intervals `I_N subset [N,2N]`, `I_M subset [M,2M]`.

Current arXiv status checked on 2026-09-01: arXiv `2309.08522` still has only v1, submitted 2023-08-30; no later arXiv revision is displayed. Targeted current searches surfaced no correction/withdrawal.

### Maynard JM2 — source correction during audit

An initial local navigation search opened `literature/maynard_2006.08250_source.tar`. It contains analogous divisor and arbitrary-interval machinery, but this is Maynard's distinct *Uniform residue classes* paper, not the JM2 paper Lichtman cites for Proposition 5.2. This source was immediately quarantined and is not used positively in G852.

The exact primary source was then opened directly as:

James Maynard, *Primes in arithmetic progressions to large moduli II: Well-factorable estimates*, arXiv `2006.07088`.

Directly checked Proposition 5.2 and its proof. The exact positive facts used are:

1. Proposition 5.2 is the divisor-function-in-progressions endpoint with two large rough variables and a divisor-bounded `alpha_m`.
2. The proof first discards the large `alpha_m` tail at arbitrary logarithmic accuracy.
3. It invokes the separation lemma and explicitly reduces to estimates for arbitrary intervals
   `I_M subset [M,2M]`, `I_1 subset [N_1,2N_1]`, `I_2 subset [N_2,2N_2]`.
4. It then smooths the two large variables.
5. The proof explicitly says an identical argument handles multiplication by one `log n_1`, because that only slightly adjusts the smooth functions.

Current arXiv status checked on 2026-09-01: only v1, 2020-06-12. AMS currently lists the published memoir as *Memoirs of the American Mathematical Society* volume 306 (2025), product `MEMO/306/1543`. No correction/withdrawal surfaced in the targeted status check.

Maynard is used only for proof-level interval robustness of the endpoint. Growing fixed-residue uniformity for Bado is taken from Lichtman's source-facing version, not from Maynard's fixed-residue convention.

## Mathematical derivation

### 1. Exact source of the two logs

Applying the `k=3` Heath–Brown identity separately to the two prime variables produces one distinguished logarithm in each expansion. A generic fixed double-HB tuple therefore carries `(log u)(log v)` together with the original product of Möbius factors and binomial signs.

### 2. Exact layer-cake identity

For `1 <= n <= 2x`, with `L=log(2x)`, proved exactly

`log n = L integral_0^1 1_{n>(2x)^t} dt`.

Taking the product gives

`log u log v = L^2 integral_[0,1]^2 1_{u>(2x)^s}1_{v>(2x)^t} ds dt`.

This is pointwise, exact, and introduces no smoothing/discretization error.

### 3. Box closure

On any existing dyadic/subinterval box, intersecting a coordinate interval with `(2x)^s < u` is again an interval or empty. Hence each layer-cake fiber is another source-legal subinterval box with all arithmetic conditions unchanged.

For the relevant homogeneous subadditive discrepancy seminorm, Fubini plus Minkowski yields an upper bound by `L^2` times the supremum of the log-free fiber estimates.

### 4. Source class preservation

Key design decision: strip the logs before grouping.

- If the Type-II short/medium source variable carries a log, the underlying arithmetic coefficient is not changed; the log is represented by an external interval tail. Since Lichtman's proof is uniform over arbitrary `I_N`, the same SW sequence is used unchanged.
- Logs lying in coordinates later grouped into the long coefficient are converted to constituent tail restrictions before grouping. This only removes representations; it does not increase the divisor envelope or create modulus dependence. The separate divisor-tail/normalization module therefore sees the same coefficient class.
- In the complementary two-large-factor branch, Maynard's proof-level arbitrary `I_M,I_1,I_2` endpoint permits tails on either large variable; a tail on a constituent of the small grouped product simply changes the arbitrary divisor-bounded `alpha_m` within the same class.

Thus G852 never needs to assert that multiplying an SW sequence by `log n` preserves SW.

### 5. One-count/sign chronology

The layer-cake identity acts pointwise on every original HB tuple. It changes no representation multiplicity and leaves the exact Möbius/binomial coefficient untouched. Triangle/Minkowski occurs only at the same positive discrepancy-norm stage where source estimates are applied. No erased sign is reused.

### 6. Restoration ledger

The two-log module adds exactly the factor `L^2`, i.e. two powers of `log x` at the fixed-log level. If pre-existing subdivision/separation/restoration costs `(log x)^kappa`, ask the source theorem for exponent `A+kappa+2`. The source estimates permit arbitrary `A`, so the full restoration remains `x/(log x)^A`.

No material power of `x` is restored.

## Diagnostic checker

Created `outputs/G852/CHECKER.py`, using only the Python standard library. It tests:

- exact two-log layer-cake reconstruction by integrating the breakpoint step function;
- Minkowski for a toy `sum_q |F_q|` source seminorm;
- normalized log in `[0,1]`;
- closure of interval intersection with a layer-cake tail.

Run output:

```
G852 CHECKER PASS
two-log exact layer-cake random cases=100
source-seminorm Minkowski random cases=80
max reconstruction error= 6.382240250356295e-13
normalized-log 1-bounded check through 20000
tail-subinterval closure cases=1000
```

Finite checks are diagnostic only; the proof is the exact identity plus source interval interfaces.

## Scope of closure

Closed by G852:

- the specific double-Heath–Brown two-log interface defect from G800/Route396;
- uniformity over the required dyadic/subinterval boxes;
- preservation of the log-free SW/1-bounded classes;
- fixed-log restoration cost `+2`.

Not closed by G852:

- G800 small-`nu` Type-II endpoint;
- the separate Shiu/divisor-tail repair in full;
- full Bado Proposition 4.5;
- Bado `(1+1.768)` theorem;
- Goldbach.

## Final verification

Pre-freeze verification completed:

- `CHECKER.py`: PASS;
- scoped `git status --short -- outputs/G852`: only the child-owned output directory is untracked/changed;
- scoped `git diff --check -- outputs/G852`: PASS;
- marker audit: no TODO/TBD/PLACEHOLDER; the Maynard `2006.08250` quarantine and exact `2006.07088` positive source are explicitly recorded;
- secret scan: zero findings.

`RESULT.md` was then frozen read-only. Final SHA-256:

`49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`.

`RESULT.sha256` records this digest for independent verification.

## Final intended verdict

`PASS: THE DOUBLE-HEATH--BROWN TWO-LOG INTERFACE IS CLOSED AS A STANDALONE MODULE.`

Goldbach remains OPEN.
