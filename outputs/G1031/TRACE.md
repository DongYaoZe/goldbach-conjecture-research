# G1031 TRACE — branch-labelled reverse-sequence double sieve below Route426

Date: 2026-09-02
Durable child: `goldbach-g1031-260901`
Logical session: `s_d9ef1a9aa6a773a90b34c3e3`
Target convention: one fixed adversarial sufficiently large even integer `N`; no target averaging.

## 1. Task/protocol gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1031.md` directly before substantive work. The current on-disk task packet hash is recorded in `SOURCE_MANIFEST.txt`; Batch 29 also records the dispatch-time prompt hash separately. No STRICT BLIND fence applies to G1031.

Bound the durable child to a new Goal-mode logical session and kept all writes under `outputs/G1031`.

## 2. Dependency chronology

Directly inspected and status-checked the maintained restricted-Goldbach chain.

Positive frozen/hash-valid inputs used:

- G802: exact once-counted bad-semiprime geometry and local `4/L` normalization;
- G851: repaired fixed-target Bado/Lichtman distribution-transfer module;
- G856: repaired one-Buchstab bad coefficient and interval implementation;
- G900: prior reverse-sequence obstruction and successor functional;
- G959: independent scalar audit/corroboration;
- G960: promotion-grade source-shrunk Route426 two-Buchstab core and end-to-end theorem;
- G965: older coefficient-target comparison, used diagnostically/contextually only;
- G970: non-nested-row/thin-shell comparison, used diagnostically/contextually only;
- Route426 synthesis: maintained promotion of Proposition `(1+1.7510548)`.

At the first G1031 gate:

- `outputs/G966` had no usable result artifact, so the requested reverse-sequence theorem had to be rebuilt independently;
- G1029/G1030 had no result artifact and were not used;
- later-wave candidate material was not silently promoted.

G899/G969 were read as useful structural context when available but were not load-bearing positive premises in the final quantified theorem because their final administrative/freeze state was not needed.

## 3. Primary-source re-read

Re-read the cached primary text/PDF copies used by G900:

1. Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.
2. Kaisa Matomäki and Sebastian Zuniga-Alterman, *Weighted sieves with switching*, Math. Proc. Cambridge Philos. Soc. 179 (2025), arXiv:2405.19063.

Wu source check:

- identified the special Chen sequence `A={N-p}`;
- re-read the definition of `U_k(N)`, `Phi(N,sigma,s)`, `Theta(N,sigma)`, and the sequence-specific corrections `H(s),h(s)`;
- confirmed that the published correction functions are not stated as a black-box theorem for an unrelated reverse prime-product sequence.

MZA source check:

- re-read the switching setup and Assumption 3.1;
- isolated `(A4)`, the level of distribution of the switched sequence, and `(A5)`, the switched/original main-term comparison;
- confirmed that these are additional hypotheses rather than consequences of `(A1)` for the original sequence.

A current-source/status search was also performed during the task. No correction/withdrawal affecting the cited interfaces and no new theorem directly supplying the G1031 reverse-family `(A4),(A5)` interface was found. This negative search is provenance/status evidence only, not a universal literature no-go theorem.

## 4. Exact physical reverse row

Started from the once-counted bad-semiprime packet

`N = p + r q`, with `r <= q` and `r,q,p` prime.

For a short `rho` box, defined the reverse initial sequence

`R_rho = {N-rq}`,

with `r ~ N^rho`, `q ~ N^(1-rho)`, `L=1-rho`.

Frozen G802 gives the ordinary initial upper-sieve local coefficient `4/L` in the same `C(N)N/log^2 N` normalization used by Runbo Li's `1.9728` theorem.

## 5. Sign chronology / no-overlap check

Reconstructed the Route426 sign placement rather than treating its scalar saving as an anonymous subtraction.

- The reverse theorem would improve the **initial upper-sieved row**.
- Route426 improves the lower bound for a positive first Buchstab layer which is then globally subtracted.
- Hence a standalone theorem that lowers only the initial row can be combined with the already-certified Route426 descendant correction without using one physical descendant twice.

This is an inequality-row statement, not a claim that two arbitrary scalar savings may always be added. The successor theorem in RESULT explicitly requires the Route426 Buchstab corrections to be left intact and not re-used inside `H_B`.

## 6. Route426 scalar replay at lower a

Reused the frozen G856 interval implementation for the repaired baseline coefficient and independently reran G960's source-shrunk `10 x 10` retained core.

The G960 checker gives the exact retained area

`90601 / 16220160000`

and a directed interval for the source-shrunk core saving near `1.02474e-5`.

Checked exact support monotonicity:

`2/a - 1 - 147/1280 > 0`

at `a=1.751` and `a=1.7509`, so lowering `a` only enlarges the outer `L` interval and does not shrink the retained Route426 core.

Computed the residual Route426 coefficient deficit at the two requested sub-frontier points. These values are reproduced by `checker.py` and persisted in `checker_output.txt`.

## 7. Reverse functional and thresholds

Defined a new sequence-specific reverse correction `H_B(s)>=0` by a standalone upper theorem on the physical initial reverse row, replacing

`4/L` by `4(1-H_B(2L))/L`.

The exact global extra saving is

`E_H(a) = 4 int_{1/2}^{1/a} H_B(2L)/((1-L)L^2) dL`.

For a uniform lower bound `H_B(2L)>=h`, this becomes

`E_H(a) >= h J(a)`,

with exact

`J(a)=4(2-a-log(a-1))`.

Directed arithmetic then gives the critical uniform `h` intervals and the clean sufficient constants:

- at `a=1.751`, `H_B >= 0.000234` suffices;
- at `a=1.7509`, `H_B >= 0.000660` suffices.

Both leave a fixed positive coefficient margin after taking the upper endpoint of the Route426 residual interval.

## 8. Exact MZA switched-family derivation

To test whether general weighted switching can supply the missing reverse theorem, factor a surviving reverse value as

`N-r q = p_1 m`,

where `p_1` is the smallest prime factor exposed in the MZA switch. Then the exact switched Diophantine family is

`r q + p_1 m = N`.

After localizing one prime/product variable as in the branch-labelled Bado setup, the natural switched object has the schematic product-plus-product form recorded in RESULT (using `ell` for the locally exposed prime/source factor where appropriate):

`r ell + p_1 m = N`.

The exact naming of the localized prime block does not remove the analytic obligation: one must prove the MZA `(A4)` distribution theorem for the switched first-coordinate sequence and `(A5)` comparison of its main term with the original reverse row.

G851 proves a strong fixed-target distribution theorem for the existing Bado progression/Buchstab source family but does not state these switched `(A4),(A5)` estimates. Therefore G1031 does not manufacture `H_B>0` from G851.

## 9. Collar diagnostic

Compared the full broad reverse target with a correction supported only on the newly exposed ratio collar between Route426 and the lower requested exponent.

The checker evaluates the corresponding classical reverse-saving mass exactly as a difference of `J` values. Dividing the total residual deficit by this collar mass shows that a collar-only normalized `H_B` would need to exceed roughly 97.6% at `a=1.751` and 97.8% at `a=1.7509`.

This is a scale obstruction, not an impossibility theorem. It motivates a weak broad reverse correction over the already-visible bad band rather than nearly annihilating the tiny new collar.

## 10. Diagnostics

Created `outputs/G1031/checker.py`.

It reruns:

- G960 source-shrunk retained core;
- exact retained rectangle area;
- G856 coefficient intervals at `a=1.751`, `1.7509`, and Route426 point;
- exact support inequalities;
- exact `J(a)` intervals;
- uniform critical reverse `H_B` intervals;
- clean sufficient constants `0.000234`, `0.000660` and their strict positive margins;
- collar-only critical ratios;
- negative residual at the already-promoted Route426 point.

Recorded output ends with:

`ALL_G1031_DIAGNOSTICS_PASSED`

`checks 17`

Finite computation here certifies explicit real inequalities only. It does not prove the missing reverse distribution theorem or Goldbach.

## 11. Final mathematical disposition

No currently audited source supplies a legal positive reverse correction `H_B` for the actual branch-labelled reverse initial sequence.

G1031 therefore returns a sharp successor theorem rather than a fake new exponent:

- broad uniform `H_B>=0.000234` would imply Proposition `(1+1.751)`;
- broad uniform `H_B>=0.000660` would imply Proposition `(1+1.7509)`;
- a legal MZA implementation must prove the new switched-family `(A4),(A5)` interfaces;
- Wu's published sequence-specific `H(s)` may not be transplanted.

No target averaging. No post-norm sign reuse. No Lean/lake. No push.

Binary Goldbach remains OPEN.
