# G713 TRACE

Date: 2026-08-31
Durable child: `goldbach-g713-260831`
Logical session: `s_bcf1cc34d6c1c25d270b896b`

## Protocol and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G713.md` first. Objective: hostile direct attack on the post-Route319/repaired-Route344 product-of-two moving Rankin–Selberg Gram covariance for I30. No strict-blind fence. Only writes under `outputs/G713`; no Lean/lake; no push.

## Ancestry reconstructed

Read Route319, repaired Route344, G649/G665/G680/G684, then direct predecessor G697 and hostile audit G702. Reconstructed two independent balanced sides sharing `q,r,d,k`, inherited raw/target coordinates `P^6 -> P^(11/2-2delta)`, and same-`b` diagonal `P^5`.

Retained Route344 repairs: coherent Gauss character packet `A_v(chi;alpha)`, primitive conductor `d_chi`, level `S d_chi`, cusp packet, `w_chi=d_chi/(S,d_chi)`, index dilation `k -> w_chi k`, exact source-normalized `sqrt(w_chi)`, and all Maass/holomorphic/Eisenstein spectra. G684/G702 explicitly leave the all-overlap global exponent ledger to be re-audited after this normalization.

## Primary-source audit

### Pascadi–Thorner

Directly read `outputs/G697/sources/V4_PascadiThorner_LargeSieve.tex`.

- `prop:inequality-RS-covers(ii)`: genuinely two finite moving families; square of weighted pair RS sum is bounded by product of two positive self-Gram kernels.
- `thm:large-sieve-general`: actual power-saving large sieve is a quadratic norm over one moving family with optional fixed partner `pi0`.

Conclusion: the two-moving PSD algebra is real, but current PT large sieve is not `sum_k G_+(k)G_-(k)`.

### Drappeau

Directly used `outputs/G56/drappeau_src/divtm-siegel.tex`. General-cusp Kuznetsov has geometric `1/c` and spectral `sqrt(mn)rho(m)rho(n)` normalization, supporting Route344's exact `sqrt(w_chi)` plus `k -> w_chi k` bookkeeping.

### Humphries–Yang 2026

Downloaded arXiv source `2606.11451`; directly read `outputs/G713/sources/hy2606/GL_2x_GL_2.tex`.

- Theorem `thmA`: regularized GL2 x GL2 spectral reciprocity for fixed automorphic input data.
- Corollary `cor4.2` / Theorem `thm4.4`: amplified version with auxiliary Hecke amplifier and detailed conductor/test-vector control.

Conclusion: genuine modern product-GL2 reciprocity, but not a moving-pair I30 quadratic operator norm carrying common `q,r,d,k`, moving cusps/characters/levels and unequal Fourier dilations.

Gun–Murty was downloaded only for contextual probing; no theorem from it is used positively in RESULT.

## Exact product-Gram reformulation

For PSD kernels `G_+=F_+F_+*` and `G_-=F_-F_-*`, derived exactly

`G_+ o G_- = (F_+ odot F_-)(F_+ odot F_-)^*`,

with `o` the Schur product and `odot` the row-wise tensor/Khatri–Rao feature map. Therefore positivity can be retained on the pair index without Cauchy/Hölder separation and without losing common physical `k`. This yields no saving by itself because feature dimension multiplies.

## `p^2` rank obstruction

At an unramified prime, standard RS degree-2 coefficient has only the Schur features indexed by partitions `(2)` and `(1,1)`, so every single standard RS `p^2` family Gram has rank at most 2, regardless of automorphic degree.

Used two legitimate tempered GL2 Satake sets:

- `(i,-i)` -> feature vector `(-1,1)`;
- `(exp(i*pi/6),exp(-i*pi/6))` -> feature vector `(2,1)`.

The one-side two-point Gram is `K=[[2,-1],[-1,5]]`, determinant `9`, rank `2`. Two independent sides give `K tensor K`, rank `4`.

PSD domination lemma: `0<=A<=B` implies `ker(B) subset ker(A)` and hence `rank(A)<=rank(B)`. Therefore no rank-2 single standard RS Gram can universally PSD-dominate the rank-4 product Gram. This is a proved local no-go for a universal single-RS cover, not a no-go for vector-valued or genuinely pair-family theorems.

## Natural tensor-lift counterexample

For the same local data, the product of the two self-RS `p^2` coefficients is `2*5=10`. The natural GL4 tensor Satake set has degree-2 Schur features `(-1,1)`, giving tensor-lift self-RS `p^2` coefficient `2`. Thus `10>2`: the natural tensor lift is not a universal coefficientwise positive cover.

## Route344 width-weighted Gauss check

On `v=p,(S,p)=1`:

- principal: `w=1`, `|tau|^2=1`;
- `p-2` nonprincipal primitive chars: `w=p`, `|tau|^2=p`.

Ordinary Parseval is exactly 1, but with the squared source normalization the packet mass is

`[1+p^2(p-2)]/(p-1)^2 ~ p`.

So character Parseval alone cannot neutralize `sqrt(w_chi)`. A compensating physical/Bessel normalization may still exist, but must be exhibited explicitly.

## Diagnostic checker

Created `checker.py`, recorded `checker.txt`. Exact output verifies:

- one-side Gram rank 2, determinant 9;
- product Gram rank 4;
- natural tensor comparison `10` vs `2`;
- prime Gauss Parseval exactly 1;
- width-weighted masses `5/2,19/4,41/6,109/10,10099/100` for `p=3,5,7,11,101`;
- final `PASS`.

## Final classification

Positive structural advance: exact nonseparated Schur-product Gram formulation.

Proved no-go: universal single-standard-RS PSD cover fails already at `p^2`; natural GL4 tensor cover also fails on explicit tempered local data.

Normalization guardrail: Route344 `sqrt(w_chi)` is not removed by Gauss Parseval; full repaired-overlap global exponent ledger is not yet re-certified.

Surviving theorem target: direct moving Schur-product RS Gram large sieve / relative trace / vector-valued spectral reciprocity retaining common `q,r,d,k`, moving character-wise levels/cusps and unequal dilations.

No audited theorem closes it. I30 OPEN. Goldbach OPEN.

## Source hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
12d7b9e353be223317dfc5ca880d7d576bb0a7ea421ae8a50eb055db84641346  tasks/G713.md
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
bc970df2f38144a7632f39a87acdca837dcfc96c39d0e6a447759ff8fc276166  outputs/G697/RESULT.md
98a4649086e2b9c0e39d7d5fd6066ab798738d0a9af753445308a73108c4424f  outputs/G702/RESULT.md
4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb  outputs/G697/sources/V4_PascadiThorner_LargeSieve.tex
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca  outputs/G713/sources/hy2606/GL_2x_GL_2.tex
```
