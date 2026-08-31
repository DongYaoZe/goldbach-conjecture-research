# G556 TRACE — blind replay of prescribed-macroscopic-J transition component

Date: 2026-08-31
Durable child: `goldbach-g556-260831`
Logical session: `s_23488cd0d8e554a02855474f`

## Blind fence

Before freezing `PROVISIONAL.md`, I did **not** read any G550 file and did **not** read Route239/240. The allowed starting packet was:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G556.md` and Wave22 manifest/prompt only for assignment/registration;
- hostile-certified `PARENT_ROUTE_228_hostile_certified_post916_U1_sparse_and_transition.md`;
- frozen `outputs/G527/RESULT.md` and `outputs/G528/RESULT.md`;
- sources cited by those allowed inputs: hostile-certified Route205/216, Route125 normalization, primary Irving 2013 Lemma 2.1/Lemma 3.2 proof, and the exact Fouvry–Shparlinski short Kloosterman lemma.

The forbidden comparison material will be opened only after the provisional file is made read-only and hashed.

## Starting geometry

Fix a compact strict beta-cell
\[
K_\beta\Subset(9/16,7/12),\qquad L=\log N,
\]
with fixed adversarial even `N`. Put
\[
\lambda=2\beta-1,\qquad \nu=\frac32-2\beta=\frac12-\lambda.
\]
Route228/G527/G528 give the transition anatomy
\[
q=pr,\qquad p\asymp G=N^\nu Z^{-1}\text{ prime},\qquad
r\asymp R=N^\lambda Z,
\]
with `1 <= Z <= L^B` on a bounded-polylog nucleus. Irving is oriented with
\[
Q_{Irving}=P=N^\beta,\quad L_{Irving}=R,\quad M_{Irving}=G.
\]
The two raw power branches are
\[
PRG^{1/2}=N^{2\beta-1/4}Z^{1/2},
\]
\[
P^{1/2}R^{5/4}G^{3/2}=NZ^{-1/4}.
\]
The first remains fixed-power small; the second is the transition-critical branch.

Exact rational audit at beta=9/16,23/40,7/12 gave critical N-exponent 1 identically and first-branch exponents 7/8,9/10,11/12 respectively; critical Z exponent is -1/4.

## Prescribed J-prime cofactor component

Fix an integer `J>=1`. On one prescribed dyadic/macroscopic cell choose prime scales
\[
X_i=N^{\sigma_i}z_i,\qquad \sigma_i\ge\sigma_*>0,
\qquad \prod_{i=1}^J X_i\asymp R,
\]
where the `z_i` are at most fixed powers of `L` and their product accounts for the prescribed `Z` shell. Define the physical component by
\[
r=t_1\cdots t_J,
\qquad t_i\text{ prime},\quad t_i\asymp X_i,
\]
with squarefreeness/distinctness and a deterministic one-count rule. The analytic sum is still indexed by the physical integer `r`, not by all prime tuples.

For every slot,
\[
\#\{t_i\asymp X_i:t_i\text{ prime}\}\ll X_i/\log X_i\ll_{K_\beta,J}X_i/L,
\]
because every `sigma_i` is a fixed positive power. Hence the actual one-count support satisfies
\[
\boxed{\#\mathcal R_J\ll_{J,\boldsymbol\sigma}R L^{-J}.}
\]
Tuple overcounting only proves this upper bound; it is not inserted into the physical sum. If windows overlap, canonical ordering/tie-breaking keeps each physical `r` once. Any permutation factor is at most `J!`, a fixed constant. There is therefore no factor-count logarithm to restore.

## Why the opening triangle keeps the full L^{-J}

In Irving Lemma 3.2 the proof begins, after fixing the first reciprocal variable `l`, with the triangle inequality
\[
\sum_{n\sim P}|W_{A,n}|\le \sum_l W_1(l).
\]
For Route205 the first reciprocal variable is exactly `l=r`. The later Cauchy step is inside `W_1(r)`; there is no preliminary Cauchy over the `r` family. Therefore replacing the full interval `r~R` by `\mathcal R_J` changes the opening sum linearly by the support-density ratio
\[
\frac{\#\mathcal R_J}{R}\ll L^{-J}.
\]
This is a full `L^{-J}`, not `L^{-J/2}`.

The unique giant prime `p~G` is the second reciprocal variable. Reopening the square-root branch and counting prime pairs gives the already-certified baseline factor `1/log G ~ L^{-1}`. On the J-prime component the critical pre-restoration skeleton is therefore
\[
\ll L^{C_*}
P^{1/2}R^{1/4}G^{1/2}
\#\mathcal R_J\#\mathcal P_G
\ll
L^{C_*-J-1}P^{1/2}R^{5/4}G^{3/2}.
\]
The first branch analogously gains `L^{-J}` but already has fixed power slack.

G528 defines one fixed final logarithmic exponent `C_0` after the giant-prime `L^{-1}` is spent against the Route125 `+L` lift and all fixed source/divisor/smooth costs are restored. Since the J-prime restriction alters only the opening `r` support and does not add a new family expansion, the same proof gives the relative factor `L^{-J}`:
\[
\boxed{
\mathcal T_J(Z)
\ll
N Z^{-1/4}L^{C_0-J}+N^{1-c_\beta}.
}
\]
Here constants may depend on the fixed beta compactum, J, and prescribed window exponents, but not on N or the bounded-polylog Z shell.

## Numerator-gcd audit

Let the nonzero material numerator be `A=Nh`, with `|A|=N^{O(1)}`. There are two possible nonprimitive sources.

1. **Giant prime p divides A.** As in G528, there are only `O(1)` such p because `G=N^{c+o(1)}` with fixed c>0. This sector is fixed-power smaller.

2. **A selected cofactor prime t_i divides A.** Each `t_i>=N^{sigma_*/2}` eventually (after the bounded polylog perturbation). Thus the number of eligible primes from the prescribed i-th window dividing A is `O_{J,K_beta}(1)`, while an unrestricted slot had scale `X_i/L`. Pinning even one slot therefore loses a fixed positive power of N relative to the main component. Equivalently, in Irving's exact support-removal, a nontrivial `u=(r,A)` contains at least one macroscopic selected prime and the critical `u^{-5/4}` factor is itself fixed-power saving.

Hence all numerator-gcd states that remove any of the J prime-density slots are absorbed into `N^{1-c_beta}`. The logarithmically critical branch may be treated with `(rp,A)=1`, and it keeps all J factors of `L^{-1}`. No adversarial-target averaging is used.

## Divisor, smooth, and family restorations

- On this component, `r` is squarefree with exactly J prime factors, so `tau(r)=2^J` is a fixed constant; divisor moments cannot consume an L-power.
- The arbitrary bounded Route205 pair mask already accepts the one-count J-prime restriction without separabilizing the prime slots.
- The grouped Vaughan coefficient remains on the averaged modulus n and uses the same fixed L2 moment as G528.
- The Archimedean reciprocity factor depends on the product r, not on a chosen prime representation, and has the same bounded normalized variation on the material range.
- Material frequencies restore against the same Poisson normalization; no new frequency family is created by the J-prime support.
- Zero frequency stays globally under Route135; no sectorwise zero claim is made.
- Prime powers/nonunits and exceptional numerator-prime states are fixed-power smaller exactly as in the inherited Route205/228 setting.
- All inherited physical mu/kappa signs are retained in the bounded one-count mask; the proof claims no cancellation from them.

Therefore the `L^{-J}` is not re-spent anywhere in the restored critical branch.

## Formal consequence and its limitation

Relative to the target `N/L`,
\[
\frac{N Z^{-1/4}L^{C_0-J}}{N/L}
=Z^{-1/4}L^{C_0-J+1}.
\]
Thus the exact condition supplied by this component bound is
\[
\boxed{Z^{1/4}L^{J-C_0-1}\to\infty.}
\]
In particular, at equality `Z=1`, any fixed
\[
\boxed{J>C_0+1}
\]
would delete this prescribed J-prime component. Because G528 does not certify a numerical minimal `C_0`, G556 cannot certify any numerical small J. This is exactly the Wave22 manifest guardrail.

The result is strictly component-level. It does not show that every transition cofactor r has exactly J prime factors, that its factors land in the prescribed macroscopic windows, or that summing over all possible J/window patterns is free. Generic r, small-prime-rich r, prime r, and other factor-count anatomies remain outside this component statement.

## Provisional verdict before unblinding

**PASS / proved component lemma relative to hostile-certified Route228+G527/G528.** The opening-triangle architecture gains one full logarithm for each prescribed macroscopic prime factor of the physical cofactor r. On the one-count J-prime component this gives precisely a proof-ledger improvement `L^{-J}` relative to the same G528 exponent `C_0`, uniformly through numerator-gcd and smooth/material restoration. No numeric J is certified because C0 remains existential. No whole-U1/H5 or Goldbach claim follows.

Goldbach remains **OPEN**.

## Blind provisional freeze

PROVISIONAL.md frozen read-only before any G550/Route239/240 access.
SHA-256: `f3e2288afb812843fdd2069110534ab61faa1583f0f86c16abfeb538185587ab`.



## Post-freeze unblind comparison

After `PROVISIONAL.md` was frozen read-only at SHA-256 `f3e2288afb812843fdd2069110534ab61faa1583f0f86c16abfeb538185587ab`, I opened `outputs/G550/{RESULT,TRACE}.md` and Routes239/240.

The comparison is a substantive PASS:

- G550 independently states the same opening-triangle localization of the residual sign loss.
- G550 Proposition G550.A gives exactly `#R_J << R/L^J` and `T_J(Z) << N Z^-1/4 L^(C0-J)+N^(1-c_beta)`.
- Both derivations keep the statement component-level and forbid a numeric minimal J while C0 remains symbolic.
- G556's independent numerator-gcd analysis is compatible with G550/G528 and makes explicit why any selected macroscopic cofactor prime dividing the material numerator moves to a fixed-power-small branch.
- G556's `J>C0+1` condition addresses little-oh relative to `N/L`; G550's `J>C0+1+eta` addresses the stronger named `L^(-1-eta)` successor target. No mismatch.

Source hashes after unblinding:

- G550 RESULT `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- Route239 `5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3`;
- Route240 `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.

Final classification before RESULT freeze: **PASS / independent blind duplicate discharges G550.A's prescribed-macroscopic-J component gate; no numeric J; no whole-U1/H5/Goldbach closure.**

## Final RESULT freeze

RESULT.md frozen read-only before digest.
SHA-256: `3008dfe8f92f6ad34f18a5be633257da4bf4ce7100e206f1dcc7b51a618ddca2`.
RESULT.sha256 written from the frozen digest. No subsequent RESULT.md edits permitted.

## Terminal validation record

- Frozen PROVISIONAL SHA-256: `f3e2288afb812843fdd2069110534ab61faa1583f0f86c16abfeb538185587ab`.
- Frozen RESULT SHA-256: `3008dfe8f92f6ad34f18a5be633257da4bf4ce7100e206f1dcc7b51a618ddca2`; `RESULT.sha256` matches.
- Final file set is exactly `PROVISIONAL.md`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- RESULT and PROVISIONAL are read-only; UTF-8/hash/content checks passed.
- Equivalent repository secret scan found no credential/key patterns.
- No Lean/lake command and no push were run.
- `git diff --check` is rerun after this record; only editable files are touched.
