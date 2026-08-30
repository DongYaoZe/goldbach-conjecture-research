# G284 TRACE

Date: 2026-08-30
Role: research
Durable child: `goldbach-g284-260830`
Logical session: `s_246709bd5bdb1a96896e0526`
Goal run: `r_38517bd38dd5d89e67dcb984`

## Constraints adopted

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G284.md` first.
- Only write under `outputs/G284`.
- No Lean/lake. No push.
- Do not inspect sibling RESULT/TRACE files.
- Preserve fixed even target `N`; every claimed average must name its actual family.
- Goldbach remains OPEN.

## Parent material read independently

Read these parent routes from `synthesis/`:

- Route111: exact affine two-Mobius residual after the square-root maximal Mobius-BV collar.
- Route116: all centered nonboundary classes reduce to the reflected prime-selector face `P_R(N)=(Lambda \oplus nu_R)(N)`.
- Route117: transformed Type-I deletion is one-sided; highly unbalanced two-sign sectors survive.
- Route118: `nu_R=c_R*mu`, support is `q=1` plus `R<q<=Q_A=N^{o(1)}`, and actual-modulus Type-I deletion leaves a two-Mobius target.
- Route120: selector reciprocal cancellation has only a simple Mellin zero and does not give generic smooth `q` cancellation.
- Route121: on selector-retained shares, all nonzero `q>R` corrections vanish termwise; ordinary `q` localization isolates `q=1`.
- Route122: current polynomial-Mobius uniformity has a common-shift architecture and does not supply the fixed-target bivariate core.

No sibling child RESULT/TRACE was read.

## Prime-block calculation

For a block length `H`, partition the global prime variable into disjoint intervals `I_j` and define the `q`-piece

`S_{q,j}(N)= sum_{p in I_j, p == N (mod q)} (log p) mu((N-p)/q)`.

The global congruence residue is exactly `N mod q` in every block. Re-centering `p=P_j+u` produces an apparent local residue `u == N-P_j (mod q)`, but simultaneously changes the sequence to `u -> Lambda(P_j+u) mu((N-P_j-u)/q)`. Thus the apparent varying residues do not form a BDH residue family for one fixed coefficient sequence. In the original coordinate the residue-family cardinality is exactly 1 for each `q`.

For fixed `q`, the exact block second moment is

`M_{q,H}=sum_j |S_{q,j}|^2`

with diagonal

`D_{q,H}=sum_{p<N, p == N (mod q)} (log p)^2 mu((N-p)/q)^2`

and off-diagonal indexed by shifts `h=q r`, `0<|r|<H/q`:

`sum_r sum_{p,p+qr in same block, both prime} log p log(p+qr) mu((N-p)/q) mu((N-p)/q-r)`.

Hence block dispersion creates at most about `H/q` quotient shifts in the off-diagonal, not new moduli or new global residues.

For the isolated `q=1` hard slice, let

`T_j(N)=sum_{p in I_j} (log p) mu(N-p)`, `T=sum_j T_j`, and `J~N/H`.

Cauchy across blocks gives

`|T|^2 <= J M_{1,H}`.

Therefore the target `T=o(N/log N)` requires

`M_{1,H}=o(N H/(log N)^2)`.

The diagonal alone is `D_{1,H} << N log N` by the elementary Chebyshev bound for the prime theta function, so the diagonal is compatible once `H/(log N)^3 -> infinity`. The missing issue is the signed off-diagonal. It is the autocorrelation of the fixed-target sequence `f_N(n)=mu(n) Lambda(N-n)` (up to prime powers / block edge weights), not a BDH family.

If the Mobius sign is discarded by termwise absolute values/Cauchy, the block gain disappears. Using only `|mu|<=1`, one gets `M_{1,H} << H N log N` and hence `|T| << N sqrt(log N)`, far above `o(N/log N)`. Even an idealized prime-density improvement of that absolute-value step only reaches order `N`, still a factor `log N` too large. Thus any useful block theorem must retain signed off-diagonal cancellation.

## Primary-source check in progress

Checked Fouvry--Radziwill, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672. Corollary 1.1 (PDF p.3) averages a multiplicative-convolution discrepancy over moduli `q~Q` for a fixed residue parameter `a`, with fixed coefficient sequences `alpha,beta` and a Siegel--Walfisz hypothesis on `beta`. This is a genuine modulus average, but prime blocking does not create such a family for the `q=1` atom and the additive equality `p+qm=N` does not match their multiplicative congruence architecture. More detailed source ledger will be placed in RESULT.

## Additional spectral near-miss

Checked Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915, against the project primary-source TeX `literature/assing_blomer_li_2005.13915.tex` (SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`) and the arXiv PDF.

- Theorem 1.1, PDF p.2, handles the dual fixed-shift sum `sum Lambda(n) tau(f-n)` with arbitrary-log error, uniformly for long shifts satisfying its stated `X+f asymp X`, `f>X` conditions.
- Theorem 1.3, PDF p.3, gives a power saving for `sum Lambda(n) lambda(f-n)` when `lambda` is the Hecke sequence of a fixed cusp form, again uniformly in the long fixed shift.

This is important for the fixed-N audit: fixed reflection is not by itself fatal to spectral/Kuznetsov technology. What is missing here is an admissible structured coefficient in place of `mu(f-n)` / the two-Mobius core. These theorems do not cover Mobius coefficients and do not manufacture such a theorem by prime blocking.

## Finite algebra sanity check

A direct Python check for `N=200`, `H=20`, `q=1,2,3,5` matched `sum_j |S_{q,j}|^2` against the derived diagonal plus `qr`-shift off-diagonal to floating-point roundoff. This is only a consistency check; the identity itself is proved by expanding the square.

## Current direction

Verdict: negative certificate with a positive theorem interface. Strong reusable statement: an exact prime-block second-moment identity plus a recentering no-go. The block index is only an interval-location average; it does not manufacture a BDH residue average. A future spectral/delta method could introduce new moduli, but that would be additional machinery rather than an average supplied by the block partition itself. Assing--Blomer--Li confirms that fixed target is not intrinsically fatal for special divisor/automorphic weights; the actual obstruction is the Mobius/two-sign coefficient architecture.

## Finalization ledger

- `RESULT.md` content frozen after final reread.
- Frozen byte-level SHA-256: `5cada1f393deecf0e6d3ff141abed5157d1a9f3a1e8c2a45ce8930f20b5ad1d2`.
- Child-owned project file set at freeze: exactly `outputs/G284/RESULT.md` and `outputs/G284/TRACE.md`.
- `git status --porcelain --untracked-files=all -- outputs/G284` reports exactly those two untracked files.
- No sibling child `RESULT.md`/`TRACE.md` was inspected during G284.
- No Lean/lake and no push were used.
- Durable completion is performed only after the final integrity and secret-scan checks, with the frozen RESULT path plus SHA-256 as completion reference.
