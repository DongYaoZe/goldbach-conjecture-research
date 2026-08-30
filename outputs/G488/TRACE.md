# G488 TRACE — Route205 transition-collar and equality-line audit

Date: 2026-08-30  
Durable child: `goldbach-g488-260830`  
Logical session: `s_493d0accf8af569ce3ea071b`

## 0. Protocol / ownership

- Task packet: `tasks/G488.md` (UTF-16/BOM encoded; decoded without rewriting it).
- Protocol: `00_RESEARCH_PROTOCOL.md`.
- Writes restricted to `outputs/G488`.
- No Lean/lake.
- No push.
- Fixed adversarial target `N` throughout.
- G488 contains no independent-duplicate sibling embargo.
- Goldbach remains OPEN.

## 1. Sources read

Shared/current project sources:

1. `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`
   - SHA-256 `633d37c5a1716cc27c5160a4d0b4678296c8f6795d3860d4444871e74c8207fd`.
2. `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`.
3. `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
   - SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
4. `outputs/G471/RESULT.md`
   - SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`.
5. `synthesis/PARENT_ROUTE_198_signed_qh_U1_target.md` for the already-isolated signed reciprocal obstruction.
6. Certified Irving context Route185/196 only as theorem-interface cross-checks.

Primary source independently reopened:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.
- Cached primary text: `outputs/G483/sources/irving1301.6372.txt`.
- SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
- Cached PDF SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
- Read Lemma 2.1 and Lemma 3.2 plus pp.5--9 proof, including the removal of numerator-coprimality by factorization `a=uvc`.

## 2. Exact exponent reconstruction

Route205 variables:

\[
Q=N^{1/2},\quad P=N^\beta,\quad q=ab,
\quad A=N^\theta,\quad B=N^{1/2-\theta}.
\]

Irving Lemma 3.2 in the Route205 reciprocity orientation yields

\[
E_1=\beta+1/4+\theta/2,
\qquad
E_2=\beta/2+3/4-\theta/4.
\]

Define

\[
\lambda=2\beta-1,
\qquad
\nu=3/2-2\beta.
\]

Direct algebra:

\[
E_2(\lambda)=1,
\qquad
E_1(\nu)=1.
\]

The opposite terms are strictly smaller:

\[
E_1(\lambda)=2\beta-1/4<1,
\]
\[
E_2(\nu)=\beta+3/8<1.
\]

For collar distances

\[
\theta=\lambda+\delta_-:
\quad 1-E_2=\delta_-/4,
\]

\[
\theta=\nu-\delta_+:
\quad 1-E_1=\delta_+/2.
\]

These exact identities were finite/rational checked in `collar_budget_check.py` at representative beta values `9/16`, `23/40`, `7/12` and rational collar distances.

## 3. Route125 log budget

Route125 lift coefficient:

\[
\frac{\log b\log f}{\log(mf)}.
\]

On a fixed macroscopic Type-III cell all variables are positive powers of `N`, so this is `asymp log N`. This is a genuine +1 logarithmic factor at equality resolution.

Let `L=log N`. Closure target is `o(N/L)`.

Therefore if an unlifted reciprocal estimate is `N L^{-sigma}`, the lifted scale is `N L^{1-sigma}` and one needs `sigma>2` before auxiliary logs. This was the decisive log ledger.

## 4. Printed Irving source audit

Irving Lemma 3.2 states

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
(1+a/(LMQ))^{1/2}
(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2})(aQ)^\epsilon.
\]

There is no negative logarithmic factor.

Source proof locations producing epsilon-loss:

1. Lemma 2.1 inserts standard `phi` and divisor estimates.
2. Lemma 3.2 uses `sum_{h<=H}(h,n) << H tau(n)` and then a divisor bound.
3. Removing `(l,a)=(m,a)=1` writes `a=uvc`; number of factorizations is divisor-bounded.

Important quantifier point: cannot choose `epsilon=epsilon(N)` to follow a collar `delta(N)->0`; implied constants are not uniform in that operation. Hence printed Lemma 3.2 proves fixed positive margin only.

## 5. Intrinsic collar thresholds if losses were log-sharp

Set

\[
Z_-=N^{\delta_-},
\qquad
Z_+=N^{\delta_+}.
\]

Power savings are

\[
Z_-^{-1/4},
\qquad
Z_+^{-1/2}.
\]

With only the Route125 +1 log and the closure target -1 log, generic requirements are

\[
Z_-^{1/4}\gg L^2,
\qquad
Z_+^{1/2}\gg L^2,
\]
so

\[
Z_-\gg L^8,
\qquad
Z_+\gg L^4.
\]

These are *counterfactual intrinsic* thresholds: current Irving has larger subpower losses.

If one grants one full giant-prime density factor `L^{-1}`, thresholds become

\[
Z_-\gg L^4,
\qquad
Z_+\gg L^2.
\]

At equality `Z=1`, still impossible.

## 6. Prime density audit

Route205 complement anatomy has unique giant prime

\[
q=pr,
\qquad p\asymp N^\nu,
\qquad r\lesssim N^\lambda.
\]

Only one prime is universally forced. Even granting a prime-sensitive proof the full cardinality gain `1/log N`, the Route125 lift consumes it, leaving an `N`-scale estimate versus target `N/log N`.

No second universal prime exists: residual `r` is arbitrary squarefree/tiny. Thus density alone cannot close equality.

No claim was made that printed Lemma 3.2 itself automatically preserves the full sparse prime density; the argument is deliberately stronger for the negative conclusion: **even if** it did, one log is insufficient.

## 7. Smooth dyadic averaging audit

A lower collar decomposed by `Z_-=2^j` has theorem gains `2^{-j/4}`. Summing over `j>=j0` is comparable to the first cell `2^{-j0/4}`.

Upper collar similarly gives `2^{-j/2}`.

Hence boundary cell dominates. A smooth bounded-overlap partition does not produce a measure/density factor. Physical integers in an equality cell have full arithmetic mass.

Material-frequency restoration is also neutral: Route125 `H^{-1}` cancels the number/total L1 mass of material frequencies. No negative log arises.

## 8. Shallow Möbius audit

On giant-prime/tiny-residual anatomy, after reciprocity the residual sign is schematically

\[
\sum_r \mu(r)F(r)e_n(-K\overline{rp}).
\]

Ordinary Mertens plus Abel applies to smooth/real-variable weights, not to the discontinuous modular-inverse map `r -> inverse(r) mod n` with varying composite `n~P`.

Applying Cauchy before Irving squares away `mu(r)`. Keeping the sign is the signed reciprocal theorem isolated as open in Route198. Therefore no shallow ordinary Möbius estimate is source-compatible here.

## 9. Proof-level epsilon explicitization

To decide whether *any* `N^{o(1)}` shoulder is reachable, reopened the proof rather than the theorem statement.

For fixed `k`, standard explicit divisor bounds give

\[
\tau_k(n)
\le
\exp(O_k(\log(3n)/\log\log(3n))).
\]

Also `n/phi(n) << loglog(3n)`.

All variables/numerators in Route205 are polynomially bounded in `N`; the proof has finitely many fixed-order divisor losses. The grouped Type-III coefficient is itself fixed-order divisor/log bounded. Hence the entire hidden non-power factor may be recorded as

\[
D(N)=\exp(C_*\log N/\log\log N+O(\log\log N))
\]

for a finite route constant `C_*>0`.

This gives lifted collar scales

\[
N L D(N)e^{-\delta_-\log N/4}
\]

and

\[
N L D(N)e^{-\delta_+\log N/2}.
\]

Comparing to `N/L` yields exact symbolic conditions

\[
\delta_-\log N/4
-C_*\log N/\log\log N
-2\log\log N\to+\infty,
\]

\[
\delta_+\log N/2
-C_*\log N/\log\log N
-2\log\log N\to+\infty.
\]

Thus, conditional on Route205's pair-mask/application architecture, any

\[
\delta_-\log\log N\to\infty
\]

or

\[
\delta_+\log\log N\to\infty
\]

is safely deletable. For fixed explicit `C_*`, sufficient distances are

\[
\delta_->(4C_*+eta)/\log\log N,
\]

\[
\delta_+>(2C_*+eta)/\log\log N.
\]

This is a coarse subpower shoulder. It does not reach polylog gaps, where

\[
\delta\asymp\log\log N/\log N.
\]

## 10. Checker

Created `outputs/G488/collar_budget_check.py`.

Initial run failed only because `sympy` is not installed. The checker was immediately rewritten to use exact `fractions.Fraction` arithmetic only. Final run passed:

- boundary identities at representative exact beta values;
- collar slopes `delta_-/4`, `delta_+/2`;
- printed log-threshold summaries.

No mathematical conclusion depended on the failed optional dependency.

## 11. Classification

- Exact equality algebra: proved.
- Route125 +log tax on macroscopic cells: proved.
- Printed Irving has no equality/log collar: primary-source interface audit, proved.
- Prime density insufficient at equality: proved under an optimistic full-density credit.
- Smooth averaging insufficient: proved.
- Ordinary shallow Möbius estimate incompatible with reciprocal phase: interface mismatch proved; a new theorem is required.
- Coarse `delta >> 1/loglog N` shoulder: conditional on Route205 pair-mask/application candidate, proof-level explicitization of Irving epsilon losses.
- Equality, polylog collar, full Route205 complement: open.
- Goldbach: OPEN.

## 12. Pre-freeze artifact state

Owned artifacts:

- `outputs/G488/RESULT.md`
- `outputs/G488/TRACE.md`
- `outputs/G488/collar_budget_check.py`

Final pre-completion freeze check:

- `RESULT.md` read-only: `True`.
- frozen `RESULT.md` SHA-256: `9d4d220e0c1877a12840b129b269dc278ba1c79f5e973190d8cdba7af221479c`.
- `TRACE.md` pre-terminal SHA-256: `d8e314d3f54bf0dd692688a27fca4d8ab00ba230a4d8924964b3704aaa7bd56e`.
- checker SHA-256: `c22d35986f743a341f3c8cc354fe4f2ff9026d65dedd428104078541eed8ed08`.

The frozen RESULT hash above is the durable completion reference.

Durable completion terminal evidence:

- `child-spawn-status goldbach-g488-260830 --json` returned `[]`.
- `child-complete` returned durable status `completed` with completion ref `sha256:9d4d220e0c1877a12840b129b269dc278ba1c79f5e973190d8cdba7af221479c`.
