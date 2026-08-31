# G522 TRACE — blind hostile duplicate of sparse-support Irving `/2`

Date: 2026-08-31 local (+08:00)  
Durable child: `goldbach-g522-260831`  
Logical session: `s_5f9508507861ed880db7f313`  
Active run: `r_bb4b556771b3fa5ffbf910b3`

## T00 — scope and write discipline

Task packet: `tasks/G522.md` (UTF-8 BOM; decoded without modifying it).

Goal: blindly duplicate the G503 sparse-support extension of hostile-certified G486/G502 and decide PASS/REPAIR/FAIL for the strict

\[
\rho<(4-7\beta)/2
\]

window, with all Type-I/II factors and restoration ledgers explicit.

Write discipline:

- project writes restricted to `outputs/G522`;
- required `PROVISIONAL.md`, `TRACE.md`, `RESULT.md`, and hash sidecar only;
- no Lean/lake;
- no push;
- no shared synthesis edits.

## T01 — durable session and binding

Started new Local Shell MCP Goal-mode session:

- session `s_5f9508507861ed880db7f313`;
- run `r_bb4b556771b3fa5ffbf910b3`.

The prior-day guessed child id `goldbach-g522-260830` was absent. The current durable assignment was successfully bound as

`goldbach-g522-260831`.

No browser window was opened.

## T02 — blindness fence

Before provisional freeze, explicitly did **not** read:

- G503 RESULT/TRACE/PROVISIONAL;
- Parent Route222;
- Parent Route227;
- any synthesis derived from G503.

Allowed blind inputs read:

1. `00_RESEARCH_PROTOCOL.md`;
2. G522 task packet;
3. `PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`;
4. `PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`;
5. `outputs/G486/RESULT.md`;
6. `outputs/G502/RESULT.md`;
7. Irving author source `outputs/G483/sources/irving-src/kloost_paper2.tex`.

The Irving source SHA-256 returned by Local Shell was

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Source sections checked directly:

- Theorem 1.3 (`thm2` in TeX);
- Lemma 3.2 (`typeiinomax`) and full proof;
- Lemma 3.3 short Kloosterman Type-I input;
- Lemma 3.4 (`typei`);
- Vaughan setup and proof of Theorem 1.3;
- prime-power and partial-summation prelude.

## T03 — inherited certified geometry

Route205/216 supplies the strict structural complement

\[
q_{phys}=pr\asymp N^{1/2},
\quad p\text{ unique giant prime},
\quad r=N^{\rho+o(1)},
\]

with theorem modulus after additive reciprocity

\[
n\asymp Q=N^\beta,
\qquad 9/16<\beta<7/12.
\]

For fixed residual

\[
X_r\asymp N^{1/2}/r.
\]

For fixed nonzero material frequency `h`, numerator `A=|Nh|` obeys

\[
|A|\ll rX_rQ N^{o(1)}.
\]

Zero mode remains globally Route135 bookkeeping.

## T04 — first blind observation: G486 dense insertion is avoidable

G486/G502 `/6` applies printed Lemma 3.2 after replacing one Vaughan variable by `m'=rm`, then treats the coefficient as dense over length `rM`. The true coefficient is supported only on `r`-multiples.

At minimum this changes the support norm from interval length `rM` to actual count `M`. The first Type-II diagonal therefore has no `r^(1/2)` loss.

This was the initial independent route to `/2`.

## T05 — blind sparse Lemma-3.2 proof, provisional version

The first blind proof reindexed `m'=rm` and retained the sparse support. It obtained a valid but nonoptimal estimate with Type-II residual factors

`1` and `r^(1/2)`

instead of G486's

`r^(1/2)` and `r^(3/2)`.

After Type-II orientation and Type-I repair this gave fixed-r terms

\[
Q^{7/6}X_r^{2/3},
\quad
r^{1/2}Q^{1/2}X_r^{11/8},
\quad X_r,
\]

and restored exponents

\[
J_1=7\beta/6+1/3+\rho/3,
\]

\[
J_2=\beta/2+11/16+\rho/8,
\]

\[
J_I=1/2.
\]

The first branch already yields exactly

\[
\rho<(4-7\beta)/2,
\]

while the weaker second branch remains nonbinding there.

Thus the blind `/2` conclusion did not depend on any knowledge of G503.

## T06 — blind Type I audit

The residual must not be paid as a dense Type-I length.

For theorem modulus `n`, define `a_n=A\bar r mod n`. Since `(r,n)=1`,

\[
(a_n,n)=(A,n).
\]

Irving Lemma 3.3 gives pointwise

\[
|W_n|
\ll
(A,n)(X_r/Q+L)+Q^{1/2}L
\]

up to divisor powers. Summation uses

\[
\sum_{n\sim Q}(A,n)\ll Q\tau(A).
\]

Hence Type I is

\[
T_I(r)\ll N^{o(1)}(X_r+Q^{3/2}U),
\]

with no polynomial residual factor and without assuming numerator primitivity.

This was derived independently before unblinding.

## T07 — blind Vaughan optimization

Using the sparse first Type-II branch

\[
QX_rU^{-1/2}
\]

and Type-I branch `Q^(3/2)U`, choose

\[
U=Q^{-1/3}X_r^{2/3}.
\]

The source conditions are legal on the proposed strict region:

- `U>=1` and `X_r>=Q^(1/2)` require `rho<=(1-beta)/2`;
- the `/2` ceiling is strictly below this by `3beta-3/2>0`;
- `U<=X_r^(1/3)` is automatic for beta>1/2.

## T08 — blind residual restoration

Use actual `X_r=N^(1/2)/r` and only divisor-bounded absolute residual weights.

First branch:

\[
Q^{7/6}N^{1/3}\sum_{r\sim R}r^{-2/3}
\ll Q^{7/6}N^{1/3}R^{1/3}N^{o(1)},
\]

giving

\[
J_1=7beta/6+1/3+rho/3.
\]

Type-I linear branch:

\[
N^{1/2}\sum_{r\sim R}r^{-1}
=N^{1/2+o(1)}.
\]

Prime powers:

\[
Q N^{1/4}\sum_{r\sim R}r^{-1/2}
\ll QN^{1/4}R^{1/2}N^{o(1)},
\]

giving

\[
J_{pp}=beta+1/4+rho/2.
\]

All are subcritical in the `/2` polygon except the intended equality of `J1` on its boundary.

A local Python exact-rational check confirmed:

- at beta=9/16, `/2` ceiling = `1/32`;
- the old `/6` ceiling = `1/96`;
- every competing source/Vaughan/prime-power ceiling is weaker in the strip.

## T09 — blind provisional freeze

Wrote the independent blind derivation to

`outputs/G522/PROVISIONAL.md`.

Then set the Windows read-only attribute before opening any blinded sibling/synthesis file.

Frozen provisional SHA-256:

`5D681FA9B79D709F775E09CA9BBDDCB0303F88DB6F1251A9A02C0D92CE49A4AC`.

Blind frozen verdict:

**PASS candidate for `rho<(4-7beta)/2`.**

## T10 — unblinding

Only after T09 opened:

- G503 RESULT;
- G503 TRACE;
- Parent Route222 reopened U1 frontier;
- Parent Route227 maintained frontier.

Hashes read by Local Shell:

- G503 RESULT `3479b7c66a752a07998ecd230c3eb0a4bfd4543037edd74dba892e35ef33be8c`;
- G503 TRACE `de61beebe3d08a2933a1cc5880714cd7deda8e2565fae264e679aede1b2caa44`;
- Route222 `a73bd819a48116b7db93e5639847e5b4839bd774ae1be0236fa9d2add8c52b00`;
- Route227 `b8145e8af40285a6627656046e1f2051adc7ccb47b14036446a227ead4c43500`.

Both parent routes explicitly list a blind/source duplicate of G503 as the next certification gate.

## T11 — post-freeze correction of the nonbinding Type-II branch

G503 simplified the reciprocal difference one step earlier than the G522 provisional:

\[
\overline{rlm_1}-\overline{rlm_2}
=(m_2-m_1)\overline{rlm_1m_2}\pmod q.
\]

Therefore the short Kloosterman modulus after reciprocity is

\[
c=rlm_1m_2,
\]

not an unsimplified `lr^2m_1m_2` representation.

Weil contributes `r^(1/2)` **inside the post-Cauchy square**, so only

\[
r^{1/4}
\]

survives in the bilinear bound.

The corrected sparse Type-II lemma is

\[
\sum_{q\sim Q}|W^{(r)}_{A,q}|
\ll N^{o(1)}
(1+|A|/(rLMQ))^{1/2}
(QLM^{1/2}+Q^{1/2}r^{1/4}L^{5/4}M^{3/2}).
\]

This yields fixed-r second branch

\[
r^{1/4}Q^{1/2}X_r^{11/8}
\]

and restored exponent

\[
F_2=beta/2+11/16-rho/8.
\]

This is stronger than the blind provisional. The binding `F1` and `/2` window are unchanged.

## T12 — hostile gcd check after correction

For `g=(A,r)`, cancel exactly:

\[
A\overline{rlm}\equiv(A/g)\overline{(r/g)lm}\pmod n
\]

because theorem moduli are coprime to `r`.

The conductor ratio is invariant. After this cancellation the remaining residual is coprime to the reduced numerator. Irving's own factorization of numerator gcds with `l,m` costs divisor-many layers and does not densify the residual support.

Thus the `r^(1/4)` proof is stable under arbitrary fixed adversarial numerator.

## T13 — material-frequency and smooth-weight restoration

Material frequencies:

\[
H=N^{beta-1/2+o(1)}.
\]

The full `h` count cancels the inherited Route205 Poisson `H^-1` prefactor. No fixed power is lost.

Smooth weights:

- `pr~N^(1/2)` gives an r-dependent dyadic prime interval;
- hyperbolic Vaughan cutoff is removed by Irving's Fourier step;
- reciprocity Archimedean factor has scaled derivatives subpower because `A/(rXQ)=N^o(1)`;
- Route205's hostile-certified Abel/Mellin separation applies.

All costs are `N^o(1)` on fixed-margin cells.

## T14 — exact final exponent ledger

Corrected restored exponents:

\[
F_1=7beta/6+1/3+rho/3,
\]

\[
F_2=beta/2+11/16-rho/8,
\]

\[
F_3=1/2,
\]

\[
F_{pp}=beta+1/4+rho/2.
\]

The only binding condition is

\[
F_1<1
\iff
rho<(4-7beta)/2.
\]

Exact-rational Python checks included the separating cell

`beta=113/200`, `rho=1/100`:

- dense G486 `J1=401/400>1`;
- sparse `F1=239/240<1`.

At `beta=9/16`, `rho=1/32`, `F1=1`; hence the endpoint is strict. At that same boundary `F2=247/256<1`.

## T15 — classification before final freeze

Final mathematical classification:

**PASS.**

The `/2` strengthening is correct and independently duplicated. The blind G522 provisional had a weaker but still sufficient secondary Type-II term; post-freeze source comparison sharpens that term but does not repair the claimed polygon.

The theorem remains component-only. Transition/equality collars and all other global sectors remain live. Goldbach remains open.

## T16 — final mechanical checks and durable completion

Final output directory contains exactly:

- `PROVISIONAL.md` (read-only blind freeze);
- `RESULT.md` (read-only final freeze);
- `RESULT.sha256`;
- `TRACE.md`.

Scoped `git status --short -- outputs/G522` reports only the new untracked G522 directory. `git diff --check -- outputs/G522` returned clean. Secret scan found no findings.

Frozen `RESULT.md` SHA-256:

`010783DDD5C7AF44EB74EFC974127F561ABDBD8BEC0B44694F3299D2AECB4B11`.

`RESULT.sha256` was checked against a fresh `Get-FileHash` result and matches exactly.

LWS durable completion succeeded:

- child task: `goldbach-g522-260831`;
- durable status: `completed`;
- legacy state: `COMPLETED`;
- completion ref: `sha256:010783DDD5C7AF44EB74EFC974127F561ABDBD8BEC0B44694F3299D2AECB4B11`.

No Lean/lake command was run. No push was performed. `RESULT.md` was not modified after freezing/hashing.
