# G443 TRACE — replacement independent beyond-square-root H4 reduced-E signed dispersion attack

Date: 2026-08-30
Durable child: `goldbach-g443-260830`
Logical session: `s_2cbebaf13456c8066a327136`
Session run: `r_fcdd7b5c03b916afab92e562`

## Isolation / protocol

- Read `tasks/G443.md` and `00_RESEARCH_PROTOCOL.md`.
- G443 is the replacement for infrastructure-orphan G434. I did **not** read any unfinished G434 `RESULT`, `TRACE`, scratch file, browser/session state, or mathematical content. The pre-existing workspace file listing happened to contain the filename `tasks/G434.md`; it was not opened.
- Only G443-owned files are written, under `outputs/G443/`.
- No Lean/lake command was run. No push/reset/rebase/clean or other destructive workspace command was run.
- Goldbach is treated as OPEN throughout.

## Sources read

### Certified project ancestry

1. `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`.
2. `synthesis/PARENT_ROUTE_159_certified_H4_higher_pivotal_prime_power_deletion.md`.
3. `synthesis/PARENT_ROUTE_164_candidate_H4_reduced_complementary_modulus_collar.md` (normalization ancestry only; its candidate status was not silently promoted).
4. `synthesis/PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`.
5. `synthesis/PARENT_ROUTE_182_hostile_certified_H4_residual_n_square_root.md`.
6. `synthesis/PARENT_ROUTE_183_hostile_certified_H4_residual_n_full_pre_sqrt_map.md`.
7. After independently reconstructing the normalization, I used `outputs/G431/RESULT.md` and `outputs/G432/RESULT.md` as allowed hostile-certified cross-checks for exact endpoints, finite-prime exclusions, and outer-family ledgers. These are not the prohibited G434 state.

### Primary / external analytic sources

1. É. Fouvry and M. Radziwiłł, *Level of distribution of unbalanced convolutions*, local primary TeX `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex` (arXiv:1811.08672). I inspected:
   - the definition of Siegel--Walfisz sequence;
   - the product-congruence discrepancy `E(alpha,beta,M,N,q,a)` and `Delta`;
   - Corollary `cor:Main` and all three size/residue regimes;
   - Theorem `Generalresult` and its fixed-residue bound `1<=|a|<=MN/3`;
   - the character-large-sieve use in the prime-modulus no-SW variant.
2. Montgomery--Vaughan classical multiplicative large-sieve inequality was used only as a benchmark for what primitive-character energy would predict. It is **not** claimed to prove the exact composite-E H4 packet.
3. Murty--Vatwani / Siebert--Wolke maximal all-residue Möbius BV is accepted only as the already-certified Route182/183 one-dimensional input; the present task starts beyond its square-root frontier.

## Independent exact normalization reconstruction

Starting with one pivotal slope

\[
q=Av,\qquad A=p^e h,
\]

and a nonzero Möbius tuple

\[
g=(d,m),\qquad d=gD,\qquad m=gn,
\]

the original equation becomes

\[
Dk+Avn=N/g.
\]

Put

\[
F=(D,A),\quad D=FD_1,\quad A=FA_0,
\]

and

\[
H=\gcd(D_1,N/(gF)),\quad D_1=HE,\quad N/(gF)=HC.
\]

Solvability forces `H|v`; after `v=Hw`, then the second gcd split `w=Ju` gives the exact normalized core

\[
\boxed{Ek+A_0Jun=C},\qquad C=N/(gFH).
\]

With the corresponding forced factor `G`,

\[
\boxed{q=AHJu},\qquad \boxed{d/(d,q)=GE}.
\]

The exact Möbius sign is

\[
\boxed{\mu(v)\mu(d)\mu(m)=\mu(F)\mu(E)\mu(J)\mu(u)\mu(n)}.
\]

On `v~V`, define

\[
X\asymp V/(HJ),\qquad Y\asymp N/(gAV),\qquad XY\asymp N/(gAHJ).
\]

For fixed outer data and `u`, the normalized equation gives

\[
n\equiv C(A_0Ju)^{-1}\pmod E,
\]

and a populated solution forces `(E,CA_0Jun)=1`. The residual finite-prime restriction is `(n,gFH)=1`; this is exactly the restriction already handled in Route182/183 by the semigroup convolution.

The positivity condition `k>=1` gives the actual endpoint

\[
n\le \frac{C-E}{A_0Ju},
\]

and

\[
\log k=\log\frac{C-A_0Jun}{E}.
\]

This logarithmic weight is monotone in `n` and has `O(log N)` sup norm plus total variation, so endpoint smoothing/Abel summation itself is only logarithmic. The difficulty below is not the moving endpoint.

## Exact local object beyond Route183

Write `B=A_0J`. On a dyadic reduced-modulus block `E~Q`, suppressing fixed outer signs/factors, the exact theorem-facing signed packet has the model form

\[
\mathcal H_Q=
\sum_{\substack{E\sim Q\\ E\text{ in exact H4 state}}}\mu(E)
\sum_{u\sim X}\mu(u)
\sum_{\substack{n\le (C-E)/(Bu)\\ Bun\equiv C\ (E)\\(n,gFH)=1}}
\mu(n)\log\frac{C-Bun}{E}.
\]

The live region assigned by G443 is

\[
Q>\max\{X,Y^{1/2}L^{-C_0}\},\qquad L=\log N.
\]

The natural local mass, before cancellation, is `XY` up to logarithms, because the certified reciprocal normalization gives

\[
\sum_{u\sim X}Y_u\asymp XY\asymp N/(gAHJ).
\]

Thus a useful local theorem needs a bound `O_A(XY L^{-A})` (or stronger) so that the already-certified outer reciprocal Euler factors can be restored.

## Complementary divisor switching

From the normalized equation,

\[
\boxed{E=(C-Bun)/k}.
\]

Therefore the same packet can be reorganized schematically as

\[
\sum_{k\ge1}(\log k)
\sum_{u\sim X}\mu(u)
\sum_{\substack{n\\ k\mid C-Bun\\(C-Bun)/k\sim Q}}
\mu(n)\mu\left(\frac{C-Bun}{k}\right)
\times(\text{exact H4 selectors}).
\]

The `k=1` slice vanishes because `log 1=0`. The **first possible nonzero hard fixed-k cell is `k=2`**:

\[
(\log2)
\sum_{u\sim X}\mu(u)
\sum_{\substack{n\\ C-Bun\equiv0\ (2)\\(C-Bun)/2\sim Q}}
\mu(n)\mu\left(\frac{C-Bun}{2}\right)
\times(\text{selectors}).
\]

This is a pointwise fixed-target affine/product **two-Möbius correlation**. Divisor switching has therefore not created an average over the Goldbach target; it has merely made the second Möbius sign explicit.

## Cauchy/dispersion off-diagonal

For fixed `E`, let `T_E` be the inner signed `(u,n)` sum. If one applies Cauchy/dispersion in the `E` family, the congruence conditions for two copies imply

\[
B u_1n_1\equiv C\pmod E,
\qquad
B u_2n_2\equiv C\pmod E.
\]

Since populated states have `(B,E)=1`, subtraction gives the exact family

\[
\boxed{u_1n_1-u_2n_2=hE}.
\]

The diagonal is `h=0`; the first unavoidable off-diagonal is `h!=0`, together with one target congruence and the sign

\[
\mu(u_1)\mu(n_1)\mu(u_2)\mu(n_2).
\]

This is the product-difference energy which a genuine beyond-square-root theorem must control. Applying Cauchy too early also discards the outer `mu(E)` sign, so an argument that subsequently pays the whole E-family absolutely has violated the assigned method discipline.

## Primitive-character benchmark and why it is not yet a theorem

For a *hypothetical* family in which all relevant characters modulo `E~Q` were primitive and there were no conductor lifts, the classical multiplicative large sieve plus Cauchy suggests a nonprincipal product-congruence energy of order

\[
Q\sqrt{XY}\,L^{O(1)}.
\]

Compared with the natural mass `XY`, this suggests the tempting joint-square-root condition

\[
Q\le (XY)^{1/2}L^{-B_A}.
\]

The exact putative collar is therefore

\[
\max\{X,Y^{1/2}L^{-C_0}\}<Q\le (XY)^{1/2}L^{-B_A}.
\]

It is nonempty only when both comparisons have room, equivalently (up to dyadic constants)

\[
\boxed{Y>X L^{2B_A}},\qquad\boxed{X>L^{2(B_A-C_0)}}
\]

when `B_A>C_0` (with the evident weakened interpretation otherwise). This matters because in the actual H4 ancestry `X<=R=N^{o(1)}` is often subpower: the possible gain over `sqrt(Y)` is generally a **subpower collar** of multiplicative width about `sqrt(X)`, not a new fixed power of `N`.

For power-scale calibration only, if

\[
X=N^{x+o(1)},\quad Y=N^{y+o(1)},\quad Q=N^{e+o(1)},
\]

then the same inequalities become

\[
\boxed{\max\{x,y/2\}<e<(x+y)/2},
\]

which is nonempty precisely when `0<x<y`. At the actual exponent-level case `x=0`, both power exponents meet at `e=y/2`; only the subpower/logarithmic width above records a possible extension.

However, this is **not proved for the exact H4 E-family**. For composite `E`, an imprimitive character has a conductor `r|E`; writing `E=rs` produces repeated conductor contributions over the lift quotient `s`. The exact outer coefficient contains

\[
\mu(E)=\mu(r)\mu(s)
\]

on squarefree coprime lifts. If that sign is discarded, standard character-energy estimates can pay the conductor-lift family too expensively. Hence the exact new input required is not merely the ordinary character large sieve: it must exploit cancellation in the signed lift quotient `s` (or give an equivalent conductor-sensitive signed estimate).

Thus the joint-square-root collar is a **sharp theorem target / primitive benchmark**, not a positive G443 lemma.

## Fouvry--Radziwill primary-source audit

The normalized congruence can be written

\[
(Bu)n\equiv C\pmod E.
\]

This superficially matches the product-congruence form in Fouvry--Radziwill. The exact mapping fails before their saving can be used.

Every populated normalized solution satisfies

\[
(Bu)n=C-Ek<C.
\]

For their Corollary `cor:Main`, the product is localized by `x<mn<=2x`, while the same fixed integer residue `a` is used for every modulus and their large-residue cases require

\[
1\le |a|\le x/12
\]

(the third case is much smaller). Mapping `a=C` is impossible because every exact product block has `x<C`.

Their general dispersion theorem `Generalresult` likewise assumes `1<=|a|<=MN/3`, whereas the H4 product support has `MN<C`. Again `a=C` is outside the source range.

Replacing `C` by a least positive representative `C mod E` separately for each `E` does not repair the theorem: Fouvry--Radziwill's `Delta` is defined with one fixed integer `a` across the entire modulus average. A modulus-dependent `a_E` is a different theorem.

The coefficient/Siegel--Walfisz issue is therefore secondary here. Even if the Möbius factor is given its classical small-modulus Siegel--Walfisz property and all coefficients are divisor-bounded, the fixed-residue-size condition already blocks the exact insertion.

## Spectral / Kloosterman audit

Fouvry--Radziwill's proof ultimately reaches trilinear Kloosterman-fraction estimates, but the published theorem interface above is not legal for this exact fixed-target packet. I did not find a verified primary theorem in the audited project sources that simultaneously accepts:

- the exact composite `E` family and its `mu(E)` sign;
- the two Möbius arrays `mu(u),mu(n)`;
- the fixed large target residue `C` with no target averaging;
- the moving `k`/endpoint selector;
- the H4 structural `E` subfamily and finite-prime exclusions.

A spectral completion could therefore be an ingredient in a **new** signed conductor-lift theorem, but it is not an application available here.

## Target-divisor audit

The outer variables `g,F,H` contain genuine divisors of the fixed target and are already paid reciprocally in Route171--183. By contrast, the reduced complementary modulus satisfies

\[
E\mid C-Bun,
\]

not `E|C`. Thus the algebra does not force a free target-divisor average over `E`.

Completing the restricted `E` family to all divisors of the moving difference would invoke Möbius/log divisor identities and recombine toward a reflected prime/two-Möbius correlation; it is not a negligible completion error. No target average was invented in G443.

## Finite algebra sanity check

A transient local Python checker (no project file written) tested 20,000 random normalized parameter choices. 6,871 valid coprime/populated cases were checked with zero failures in:

- `C=Ek+Bun`;
- `E=(C-Bun)/k`;
- `Bun≡C mod E`;
- the same-E difference/off-diagonal identity.

This is only corroboration of exact algebra, not analytic evidence.

## Conclusion before freeze

No unconditional nonempty beyond-Route183 region was proved with currently audited theorems. The sharpest reusable output is the signed conductor-lift theorem interface recorded in RESULT.md. Its first exact obstacles are the fixed-k two-Möbius correlation after complementary switching and, after E-dispersion, the product-difference family `u1 n1-u2 n2=hE` together with imprimitive conductor lifts.

## Final freeze / scope audit

- Final G443 file set: `RESULT.md`, `TRACE.md`, `RESULT.sha256` only.
- `RESULT.md` frozen SHA-256: `deff0eb25e79db750c4d0ed190b81e74dc0fe62c03f99702e011662ba5aa3d2e`.
- SHA-256 was recomputed after the sidecar was written and matched exactly.
- After freezing, `RESULT.md` was not modified; only this audit paragraph was appended to `TRACE.md`.
- All project writes made by this child are confined to `outputs/G443/`.
- No unfinished G434 scratch/session state was read.
- No Lean/lake command, push, reset, rebase, clean, or destructive workspace operation was used.
- Goldbach remains OPEN.
