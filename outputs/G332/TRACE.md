# G332 TRACE — hostile hardness audit of Route131

## Durable session

- Durable child: `goldbach-g332-260830`
- Fresh logical Goal session: `s_b08cdeeb831ba19810f6b7c3`
- Active LSM run: `r_e45d8cabcfac9718067259e0`
- Bound with required command from `D:\Documents\tools\localshell-web-supervisor`:
  - `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g332-260830 --session-id s_b08cdeeb831ba19810f6b7c3`
- Constraints honored: no Lean/lake; no push; no destructive workspace operations; project writes restricted to `outputs/G332`.

The shared protocol requests `audit/ACTIVITY.jsonl`, but the child-specific hard scope says only `outputs/G332`; the narrower write-scope rule was followed, so this TRACE is the activity record and no shared audit file was modified.

## Source-read ledger

Read independently before conclusions:

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G332.md`.
3. `synthesis/PARENT_ROUTE_126_wave1_live_obstruction_map.md`.
4. `synthesis/PARENT_ROUTE_131_matched_moving_shift_H3_target.md`.
5. Supporting selector/core project sources:
   - `PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
   - `PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
   - `PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
6. Cited project source `outputs/G308/RESULT.md`; no G308 TRACE was read. G332 is a hostile audit rather than a task declared to be an independent duplicate, so the cited RESULT was permitted, but all main deductions below were independently rederived.
7. Primary sources independently acquired/read:
   - Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*, arXiv:2009.08969v2 / Q. J. Math. 73 (2022): Theorems 1.1 (PDF p.1), 1.3 (p.2), 6.2 (p.21).
   - K. Matomäki, M. Radziwiłł, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315: Theorem 1.3 (PDF p.8).
   - É. Fouvry, M. Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672: Corollary 1.1 (PDF p.3) and its Siegel--Walfisz/interface hypotheses in the primary TeX.

Primary PDFs and source copies used for the audit were cached under `outputs/G332/sources/`; hashes are recorded in `SOURCE_MANIFEST.txt`.

## Concurrent parent-source update

The first read of Route131 returned SHA-256
`cff7b8152931076f620b19454fcc31bffa45bcc9ab54352070ebfc8fb8c0fef4`
and contained the original G308 formulation.

During G332, the parent updated Route131. A later provenance hash check detected the change; the current Route131 was reread instead of silently using the stale snapshot. The current SHA-256 is
`7674fa5c816f684f1073cb49f8804236d576fcb183c936233426185beac893bb`.
It incorporates G329's diagonal sharpening and the short-interval-energy guardrail, and points to current Route134. G332 then independently read:

- `synthesis/PARENT_ROUTE_134_matched_shift_is_short_interval_energy_guardrail.md`, SHA-256 `096b00f95fdaee26328b818440b55afabd05c20c129c45b182cdf7d1cb9ea1c1`.

The final RESULT is aligned to the **current** Route131/134 interface.

## Mathematical audit chronology

### A. Exact selector support

Rewrote
`C_h(N)=sum_y nu_R(y)nu_R(y+h)Lambda(N-y)Lambda(N-y-h)`
as the selector-supported two-Möbius/prime-pair correlation. Combined with Route121's support-gap lemma: on every actually retained physical share, no nonzero q>1 selector correction divides the share. This certifies that q is not a hidden extra averaging variable on nonzero physical support, while also showing that an unrestricted pre-pushforward q=1 localization is illegal because it would reintroduce selector-excluded shares.

### B. h-localizer hardness

Let `B=NH/L^(2+2delta)`. Since the exact theorem only gives one global `l1_h` budget, a subset/localizer inherits `B`, not a cardinality-scaled budget. From the elementary pointwise bound `|C_h| << N L`, the theorem permits up to `H/L^(3+2delta)` near-trivial shifts; at the original minimal `K=4+2delta`, this is about `L` hard atoms.

A stronger autocorrelation-class countermodel was constructed: pair-copy blocks in a Rademacher sequence give one prescribed fixed shift with correlation `asymp N`, while generic other short correlations are small. Thus positive-definiteness/autocorrelation structure alone does not turn the full h-average into a fixed-shift theorem. A deterministic seeded finite instance is in `checker.py`.

### C. Parity

In the n-coordinate, odd h forces n and n+h to opposite parity. If both Lambda factors are nonzero, the even member must be a power of 2. There are O(log N) such possibilities and each term is O(log^2 N), hence `C_h=O(log^3 N)` for odd h. Therefore only the even-shift half is substantive; this is a constant-density localizer and does not expose a singleton.

### D. k=2 wedge

Expanded both Lambda factors as `mu*log`. On `N/3<d,e<N/2`, both quotient variables are forced to 2. For h=2t the exact slice is
`(log 2)^2 sum_d mu(d)mu(d-t) nu_R(N-2d)nu_R(N-2d+h)`
with both d and d-t in the wedge. This is a hard shifted two-Möbius diagnostic, but S131 does not bound it separately because no k/ell localization stability is promised.

Independently rechecked the positive d-energy obstruction: `T_d=(log2)nu_R(N-2d)` on the wedge, and primes p with `R<p<N/6`, `d=N/2-p`, give `nu_R(2p)=1`; hence positive energy `>>N/log N`. Early positive Cauchy/BDH remains too weak.

### E. Fixed-shift Chowla / HL / Goldbach comparison

- Fixed-shift Chowla is not obtained: fixed h may be exceptional; selectors are truncated/reflected; Lambda pair weights remain; the k=2 slice is not localizable.
- Fixed-shift Hardy--Littlewood prime pairs are not obtained: C_h is a signed selector-weighted prime-pair correlation with no positive comparison to the unweighted Lambda-Lambda sum.
- Binary Goldbach is not embedded: to identify Lambda(n+h) with Lambda(N-n) would require h=N-2n varying with n on scale N, while S131 fixes h inside each correlation and only averages h up to polylog N. The theorem is route-closing for the reflected selector error, not a restatement of Goldbach.

### F. Primary-source near-miss check

- Lichtman 1.3 averages Möbius shifts but keeps the prime offsets fixed independently of those shifts; its stated range starts at `(log X)^300`. Theorem 6.2 similarly permits fixed G(n), not a G depending on the same averaged h. This misses the diagonal moving-shift interface.
- MRT Theorem 1.3 averages the prime-pair shift or the Goldbach target over polynomial-length windows (`H >= X^(8/33+eps)`), not the coupled selector/prime shift at each fixed target N.
- Fouvry--Radziwill Cor. 1.1 averages AP moduli with divisor-bounded convolution coefficients and a Siegel--Walfisz input; the averaging parameter and residue interface are different from S131.

### G. Fejér / short-interval energy guardrail

Independently verified current Route134:
`f_N(n)=Lambda(n)nu_R(N-n)` and `C_h=sum_n f_N(n)f_N(n+h)`.
Expanding window squares gives exactly
`sum_{|h|<H}(1-|h|/H) C_h = (1/H) sum_x |sum_{x<n<=x+H} f_N(n)|^2`.
So generic signed differencing is an exact local L2 energy reformulation of the original hard fixed-N sequence, not arithmetic decoupling.

S131 is stronger than this signed energy premise. Combined with the diagonal upper bound it implies the short-interval mean-square target in RESULT Section 5A.

### H. vdC diagonal scale

Improved the crude `N log^2 N` diagonal by the elementary termwise inequality
`Lambda(n)^2 <= (log N)Lambda(n)` and Chebyshev `psi(N)<<N`, giving
`C_0 <= N log N`.
Therefore `H=L^K` with `K>=3+2delta` already suffices in the same van der Corput argument; the original `K>=4+2delta` is conservative by one logarithm.

## Finite checker

`checker.py` / `checker.txt` verify:

- y- and n-coordinate definitions of C_h agree;
- double `Lambda=mu*log` expansion agrees numerically;
- odd-h support count bound;
- exact double-k=2 wedge identity;
- Fejér/van der Corput inequality on the arithmetic sample sequence;
- diagonal `D <= log(N) psi(N)`;
- exponent ledger for the number of allowed hard h atoms;
- deterministic seeded autocorrelation countermodel with a large prescribed h0 atom and small total short-shift l1 norm.

Latest checker output ends with `ALL CHECKS PASS`.

## Result status

Final mathematical classification in `RESULT.md`:

- Route131/S131 is **genuinely weaker than fixed-shift Chowla, fixed-shift Hardy--Littlewood, and binary Goldbach** under its exact non-localization-stable one-H interface.
- It is **not** an independent averaging breakthrough: via Route134 it is a strong autocorrelation / short-interval-energy theorem for the original fixed-N hard sequence.
- It remains a legitimate H3 theorem interface/research target, but proving it requires real fixed-N local cancellation rather than formal differencing.
- Goldbach remains OPEN.

## Terminal actions

Validation completed before durable completion:

- `secret_scan` over `outputs/G332`: no findings.
- `git status --short -- outputs/G332`: only the new `outputs/G332/` tree is in this child's project scope.
- `git diff --check -- outputs/G332`: clean.
- Finite checker rerun after final mathematical edits: `ALL CHECKS PASS`.
- No Lean/lake command was run.
- No Git push was run.
- All project files created by G332 are under `outputs/G332`; source caches are under `outputs/G332/sources`.

`RESULT.md` was frozen read-only (`ReadOnly, Archive`) and then SHA-256 hashed:

`22de34fe92f928961972440ca3d0bbf77cdbc6d0d7890e24e4f03122c15d31fd  RESULT.md`

The same value is stored in `outputs/G332/RESULT.sha256`.

Durable child completion and logical-session finish occur after this TRACE update; their successful command/status is the final terminal step outside the frozen RESULT.
