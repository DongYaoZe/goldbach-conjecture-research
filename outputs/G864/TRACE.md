# G864 TRACE

Task: Stage-A actual-material covariance / Poisson-coefficient route.  
Logical session: `s_e9acbacac80514132337592b`.  
Write scope: `outputs/G864` only.

## Protocol intake

- Read `tasks/G864.md` and `00_RESEARCH_PROTOCOL.md` first.
- Fixed adversarial even `N` throughout.
- Preserved physical material/Mobius/root-number chronology; no sign is reused after positivity.
- No Lean/lake. No push.
- G824 was unfinished at dispatch but later became read-only with matching sidecar; inspected only after independent work and not needed as a premise.
- G830 remains unfinished and was not used positively.
- G323 is read-only but has no current `RESULT.sha256`; excluded from positive evidence.

## Frozen/hash-valid ancestry independently rechecked

- G819 `4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9`.
- G706 `b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611`.
- G688 `5b9cf7aaa42903e550531c00d2e99ef80ba033515e0f629f509cdc56a33287f0`.
- G583 `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`.
- G273 `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`.

## Source reconstruction

1. Re-read G273 exact Route125 gcd split and `f` progression.
2. Re-derived ordinary Poisson in that progression directly:
   `sum_{f=r(q)} W(f/F) = (F/q) sum_h hat W(hF/q)e(hr/q)`.
3. Identified `H_q=q/F`, hence actual normalized material coefficient `c_h=hat W(h/H_q)` before bounded smooth/Stieltjes superpositions.
4. Inspected Pascadi primary source copy `outputs/G304/sources/arxiv_2404.04239/main.tex`, SHA-256 `1681aa...a1ca5`, and found the same coefficient after the source's extra-step separation:
   `c_{j,u}(h)=Psi_j(|h|/H_j)e(-h u N/Q)` (source notation).  This is a provenance cross-check only; no external analytic theorem is imported positively.
5. Mapped U1 scales `F~N/P`, `q~Q0`, hence `q/F~Q0P/N=H`.

## Exact tests / deductions

### Full-lattice zero mean

For a compact pre-Poisson `f` profile supported away from zero, reverse Poisson gives exactly
`sum_h hat W(h/H)=H sum_m W(Hm)=0` for large H.
This newly certifies a global two-sided mean identity for the untruncated coefficient.  It does not imply the nonzero family sums to zero: its sum is `-hat W(0)`.

### Chronology/sign-sector guard

The live U1 analysis is done in compact oriented material cells.  Cancellation between `h>0` and `h<0` is not a cellwise identity, and frozen G706 gives Hermitian `X_-c=conj X_c`, not antisymmetry.  Therefore G864 does not use the global two-sided mean to delete an oriented A0 cell.

### Same-scale slow tests

For fixed sign and smooth compact Stage-A test `U(a/H,s)`, Euler/Poisson summation gives the explicit limiting operator
`P_{sigma,e,W}U(s)=int_0^infty hat W(sigma e x)U(x,s) dx`.
This is generally nonzero.  Hence actual `c_h` alone does not prove the G819 uniform slow-test bound.

### Primitive divisibility

On `d|a`, mesh size becomes `d/H`, yielding one-side main factor `1/d` times the same Archimedean operator.  This matches the existing two-side `d^-2` restoration; no extra logarithm appears.

### Ramanujan / nonprincipal residue modes

For `b != 0 mod D`, Poisson summation of the compact normalized test gives frequencies `H(m-b/D)`.  Distance to the nearest integer is at least `H/D`, hence repeated integration by parts gives `(D/H)^A L^{C_A}`.  Polylog `D` is fixed-power negligible because `H=N^{beta-1/2}` with beta strictly above 1/2.  If a later exact divisibility condition makes the frequency principal, it is classified as resonant and returned to A0; no double counting.

### Spectral route

After frozen G706 phase collapse and G819 Stage-A continuous-shell replacement, the remaining actual-material object is an Archimedean Fourier functional with no discrete modulus/Kloosterman variable.  No direct Kuznetsov/exceptional-spectrum theorem attaches.  A spectral use of the Pascadi-style coefficient would require retaining/restoring the pre-Stage-A determinant convolution, i.e. a new unsplit theorem.

## Failed/diagnostic computation

A purely diagnostic numerical attempt to evaluate the concrete G583 polynomial cutoff was abandoned because the isolated Local Shell Python environments lack NumPy/mpmath and the pure-Python quadrature exceeded the tool timeout.  No mathematical claim depends on this computation; all promoted statements are exact Fourier/Poisson deductions.

## Result

New positive structural results:
- exact actual physical coefficient formula;
- exact global two-sided mean identity;
- fixed-power cancellation of genuine low-modulus nonprincipal material modes;
- explicit actual-material compression operator on oriented Stage-A side forms.

Negative/remaining result:
- fixed-sign same-scale projective tests have a generally nonzero Archimedean main;
- no direct Stage-A spectral theorem;
- G819 A0 fixed-log target remains open, but is narrowed to resonant Archimedean material/residual covariance.

Goldbach remains OPEN.

## Closeout continuation — 2026-09-01

- Resumed durable logical session `s_e9acbacac80514132337592b` and bound LWS child `goldbach-g864-260901` to it.
- Re-read `tasks/G864.md` closeout requirements.
- Corrected one document-only LaTeX typo in `RESULT.md`: a split `\tag{7.2}` line; no mathematical content changed.
- UTF-8 check: no replacement characters; required `Goldbach OPEN` guardrail present.
- `git diff --check -- outputs/G864` passed; `outputs/G864` is an untracked task-local directory containing only G864 artifacts.
- Local secret scan on `outputs/G864/*.md`: zero findings.
- Durable completion will use the final frozen `RESULT.md` SHA-256 as completion reference after final hash verification.
- Final frozen `RESULT.md` SHA-256: `41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028`; sidecar matched and `RESULT.md` verified read-only.
