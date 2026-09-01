# G873 TRACE — hostile duplicate and optimization of G823 divisor component deletion

Date: 2026-09-01  
Durable logical session: `s_62496c28e984dda3e91f68c8`  
Current takeover run: `r_84bbf7451c204fc98656fc91`

## 0. Assignment / protocol

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G873.md`, SHA-256 `6ddbe066082fe6755d78581d0f21b09fda4a17ed1ac9534c41fcdd361fd7e75c`.

Hard constraints observed: one fixed adversarial even target `N`; no target averaging promoted positively; no Lean/lake; no push; writes confined to `outputs/G873`; physical signs are not reused after absolute estimates; finite computation is diagnostic only.

Goal mode was started with four steps: dependency gate, source audit, theorem/parameter optimization, and closeout.

## 1. Dependency chronology

At the initial G873 dependency gate:

- `outputs/G823/RESULT.md` was frozen/read-only and matched its stored result hash `54d0ae18ebc6740cec9f39793f431555cf5fca57695097827516cd1c4612b9c5`;
- G824 had become frozen/hash-valid by then, but its mathematical content was deliberately not read before G873's own RESULT freeze, preserving an independent hostile duplicate/optimization;
- G830 had a `RESULT.md` but no frozen/hash-valid completion at the gate; it was not read or used positively.

Controlling frozen project evidence read independently:

- G794, SHA-256 `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`, for the exact coherent divisor contraction and restoration warning;
- G418, SHA-256 `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`, for the exact pre-Poisson packet and tensor separation;
- G491, SHA-256 `9cbec6c9b849400b344666cbee62516d2bc7d70f36d5f816c28bc869e61a8a8e`, for the legal normalized localizer class and `H^{-1}` normalization.

## 2. Reconstructed M2 theorem-facing shell

Independently reconstructed the legal separated shell

\[
H^{-1}\sum_{r\asymp Q}^{sf}\mu(r)
\sum_{d\mid r,\ d\asymp D}\frac1{\phi(e)}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W\,e_d(Ah\overline{p_1p_2}),\qquad e=r/d,
\]

at

\[
H=Q^\eta,\qquad P=Q^\beta,\qquad \beta=(1+\eta)/2,\qquad 1/7<\eta<1/6,
\]

so `P^2=QH`.

For a shell `D=Q^delta`, `E=Q^(1-delta)`, the `(d,e)` count together with `1/phi(e)` has absolute power mass `D Q^{o(1)}`. The `h` cardinality cancels only the physical `H^{-1}` prefactor. The critical restored scale is `Q^2`.

## 3. Primary Bourgain--Garaev source audit

Directly read

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`

SHA-256 `f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

The source is J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arithmetica 164 (2014), 43--64, DOI `10.4064/aa164-1-4`.

The two exact source interfaces used/considered are:

1. `cor:doubleKloostWithPrimes`, arbitrary general modulus and bounded arbitrary prime coefficients;
2. `cor:doubleKloostWithAlmostPrimes`, phase `e_m(a p^{-1}q^{-1}r^{-1})`, with the coefficient `beta(q;r)` allowed arbitrary joint dependence.

A fresh external status check on 2026-09-01 confirmed the publisher record for the 2014 paper and found no correction/withdrawal affecting these corollaries.

## 4. Hostile optimization of the prime--prime source parameters

For one equal prime length `P=Q^beta`, modulus `D=Q^delta`, the bracket exponent for source parameter `k` is

\[
b_k(\delta)=\max((k-1)\beta-\delta/2,\ \delta/2-k\beta).
\]

Proved algebraically:

- for every `k>=2`, `b_k>0` on the M2 strip;
- for `k=1`, `b_1<0`;
- if exactly one of `(k1,k2)` equals 1 and the other is at least 2, `b_1+b_k>=0`;
- if both are at least 2, the theorem factor is power-worsening.

Therefore `(k1,k2)=(1,1)` is the unique strictly power-saving source choice.

This turns G823's choice into a source-optimal theorem statement, not merely a convenient specialization.

## 5. Hostile re-derivation of G823 frontier

With `(1,1)`, Bourgain--Garaev gives

\[
|S_d(h)|\ll P^2(D^{-1/2}+D^{1/2}/P)Q^{o(1)}.
\]

Restoration gives

\[
|B_D|\ll (D^{1/2}P^2+D^{3/2}P)Q^{o(1)}.
\]

The binding exponent is `3 delta/2 + beta`, so the fixed-power range is exactly

\[
\delta<1-\eta/3.
\]

Writing `E=Q^xi`, the excess over critical is `(eta-3xi)/2`, hence the survivor is `E<=H^(1/3)`.

At the top `D~Q`, the restored bound is `Q^2 H^(1/2+o(1))`, so the exact unresolved power deficit is `H^(1/2)`.

G823 hostile verdict: PASS.

## 6. New marked complementary-prime optimization

Observed that the coherent phase still contains the reciprocal of the complementary conductor factor `e=r/d`.

On a component with

\[
e=t\ell,\qquad \ell\asymp R=Q^\rho,\qquad t\asymp E/R,
\]

fix `d,t,h`. The exact phase becomes

\[
e_d(A_t h\overline{p_1p_2\ell}).
\]

This is a literal match to Bourgain--Garaev `cor:doubleKloostWithAlmostPrimes` with effective lengths `P` and `PR`.

Coefficient legality was checked carefully:

- Route125 tensor separation supplies separated physical prime weights;
- after fixing `d,t`, all allowed `ell` dependence may be absorbed in the source's arbitrary joint coefficient `beta(p_2;ell)`;
- `1/phi(e)=1/(phi(t)(ell-1))`; on `ell~R`, normalize `R/(ell-1)` into a bounded theorem coefficient and restore `1/(R phi(t))`;
- summing `t~E/R` with `1/phi(t)` costs only `Q^{o(1)}`;
- the source condition `2L<K` is safe because `R<=E<=H^(1/3)<<P`.

For `E=Q^xi`, `R=Q^rho`, `(1,1)` gives restored exponent

\[
2+(\eta-3\xi-\rho)/2.
\]

Therefore every compact component with

\[
\rho>\eta-3\xi
\]

is fixed-power deleted, equivalently

\[
R>H/E^3.
\]

Choosing `R=P^+(e)` yields the component theorem

\[
P^+(e)>H/E^3\Longrightarrow\text{fixed-power deletion}.
\]

For prime complement `e`, `R=E`, so the frontier improves to `E>H^(1/4)`, i.e.

- `delta<27/28` at `eta=1/7`;
- `delta<23/24` at `eta=1/6`.

This is a component deletion only. The top `E=1` shell remains unchanged.

## 7. Other source permutations / no-go checks

Checked source-legal alternatives:

- complement `e` paired with one prime: too short to dominate the prime--prime placement after restoration;
- material `h` cannot simply be treated as a reciprocal interval variable;
- after applying an absolute Bourgain--Garaev theorem once, one may not multiply savings from several marked prime factors; the largest marked prime is the correct one-step statistic.

## 8. Current-literature freshness check

Before freezing G873, refreshed the current literature state externally.

Confirmed:

- Blomer--Pascadi arXiv:2607.24311 is a complete-Kloosterman bilinear theorem, not a literal raw fixed-`d` reciprocal prime packet;
- Milićević--Qin--Wu arXiv:2511.07550 is likewise a bilinear complete-Kloosterman result;
- Pascadi's non-abelian amplification line is also complete-Kloosterman technology;
- Wright arXiv:2604.25177 is a partially fixed-modulus Bettin--Chandee improvement;
- Wright arXiv:2608.27732, posted 2026-08-27, sharpens trilinear Kloosterman fractions on subdyadic intervals, but remains a Bettin--Chandee-type trilinear fraction theorem and its main distribution theorem averages an external modulus family; it is not a literal fixed-`d` replacement for the G873 prime--prime / prime--almost-prime source;
- Dong--Robles--Zeindler arXiv:2601.00292 metadata records a missed `L^2` factor which removes the originally claimed improved bound, so it is not used positively.

No current theorem found in this refresh supplants the literal Bourgain--Garaev attachment used positively in G873.

## 9. Diagnostics

Created `outputs/G873/check_g873.py` and preserved output in `check_g873.txt`.

Exact Fraction diagnostics verify:

- G823 endpoint frontiers `20/21`, `17/18`;
- top deficits `1/14`, `1/12` in Q-exponent = `H^(1/2)`;
- source-parameter optimization on a rational mesh;
- marked-prime exponent `2+(eta-3xi-rho)/2`;
- criterion `rho>eta-3xi`;
- prime-complement frontiers `27/28`, `23/24`.

Preserved final line:

`G873 EXACT EXPONENT / PARAMETER OPTIMIZATION PASS`.

Finite checks are diagnostic only; the proofs are algebraic/source substitutions in RESULT.md.

## 10. Pre-freeze classification

G873 classification before any G824 content was read:

- G823 whole-shell Bourgain--Garaev frontier: hostile PASS;
- `(k1,k2)=(1,1)` is source-parameter optimal for the equal prime--prime placement;
- exact top deficit remains `H^(1/2)`;
- new source-legal marked complementary-prime component deletion `P^+(e)>H/E^3`;
- prime complements deleted for `E>H^(1/4)`;
- remaining upper collar is forced into the smooth-complement sector `P^+(e)<=H/E^3`;
- whole M2 OPEN;
- binary Goldbach OPEN.

## 11. Closeout chronology

Pre-freeze validation:

- `python outputs/G873/check_g873.py`: PASS;
- `git diff --check -- outputs/G873`: PASS;
- `secret_scan(outputs/G873/**)`: PASS, no findings.

`RESULT.md` was then frozen read-only **before G824 mathematical content was opened**.

Frozen SHA-256:

`43d63c38c30594a7c8bb9bf8df0e6742d8e74c2f3ead1946cfeb7a3dc35a0b46`.

This was persisted in `outputs/G873/RESULT.sha256`.

Only after that freeze, G824 was opened and independently hash-validated:

`728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.

Post-freeze comparison is preserved in `outputs/G873/POSTFREEZE_COMPARE.md`.

Main comparison:

- no G873 theorem was refuted;
- G824's proof-level Bettin--Chandee insertion improves the **generic innermost/top deficit** below the Bourgain--Garaev-only `eta/2` for strict `eta<1/6`;
- G873's new marked complementary-prime deletion `P^+(e)>H/E^3` is not contained in G824 and survives intact;
- parent integration should use the minimum of the generic Bourgain--Garaev exponent, G824 proof-level BC exponent, and the legally available G873 marked-prime exponent.

The frozen G873 RESULT is not modified after unblinding.

Final post-comparison hash/diff/scope/secret validation is executed after this TRACE update. M2 and Goldbach remain OPEN.
