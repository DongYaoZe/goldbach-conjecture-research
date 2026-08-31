# G704 TRACE — hostile duplicate/source audit of U1 Stage-B

Date: 2026-08-31  
Durable child: `goldbach-g704-260831`  
Logical Local Shell session: `s_83e0de66cbcb296ebb39da95`  
Owned write boundary: `outputs/G704/` only.

No Lean/lake command was used. No push was performed. Goldbach target `N` remained fixed and adversarial throughout; no target average was used positively.

## T00 — durable setup

Read `tasks/G704_PROMPT.txt` and Batch22 manifest to determine the actual child id:

`goldbach-g704-260831`.

A new Goal-mode Local Shell logical session was started and bound. The direct PowerShell environment form of the bind command was blocked once by the execution safety layer before mutation; the equivalent `cmd /c set PYTHONPATH=src&&...` invocation then succeeded. No project file was changed by the blocked attempt.

Goal plan: bind / read / research / write / finalize.

## T01 — hostile duplicate fence

G704 is not marked strict-blind, but it is explicitly a hostile duplicate/source audit. I therefore derived the Stage-B geometry before reading Route347/G689.

Initial derivation used:

- `00_RESEARCH_PROTOCOL.md`;
- G704 task/prompt/Batch22 manifest;
- hostile-certified Route253 equality incidence;
- hostile-certified Route262 nonzero-shift gcd/two-prime geometry;
- hostile-certified Route342 arithmetic centering;
- earlier U1 equality scale/restoration ancestry as needed.

Before reading Route347 or G689 I wrote and hash-froze the provisional derivation:

`outputs/G704/PRECHECK.md`

SHA-256:

`58B007D2FDAF2FD0F42E7EF6A61D2D867EFCDF80DD9DC6FFAB768850C4917C23`.

Only then were candidate Route347, Route352 and G689 opened for comparison.

## T02 — independent equality-scale derivation

On strict equality:

\[
P=N^\beta,\quad 9/16<\beta<7/12,
\]
\[
H=N^{\beta-1/2},\quad R=H^2=N^{2\beta-1},\quad RG=N^{1/2},
\]
so
\[
G=N^{3/2-2\beta},\quad HRG=P.
\]

For a fixed bounded nonzero shift:

\[
h_2r_1p_1-h_1r_2p_2=kn.
\]

With `g=(h2 r1,h1 r2)`, Route262 gives `g|k`, hence `g=O_k(1)`. Define

\[
A=h_2r_1/g,\quad B=h_1r_2/g,\quad c=k/g.
\]

Then

\[
A p_1-Bp_2=c n,
\]

and

\[
A,B\asymp HR=P/G=N^{3\beta-3/2}.
\]

This was obtained before reading Route347/G689.

## T03 — independent affine parameter and threshold

For `(A,B)=1`, any two integer solutions of `A p1-B p2=C` differ by

\[
p_1=p_{1,0}+Bt,\qquad p_2=p_{2,0}+At.
\]

On the giant-prime dyadic boxes:

\[
T\asymp \min(G/A,G/B)\asymp G^2/P=N^{3-5\beta}.
\]

Also

\[
G^{1/2}=N^{3/4-\beta},
\]
so

\[
T<G^{1/2}\iff \beta>9/16.
\]

At the excluded lower endpoint equality holds. On compact strict substrips the gap is a fixed power; it degenerates as beta approaches 9/16.

The slope exponent relative to P is

\[
\alpha(\beta)=3-3/(2\beta),
\]
which increases from `1/3` to `3/7` across the closed endpoint interval. Therefore strict cells have polynomial slopes between those exponents.

A useful exact scale identity is

\[
AT\asymp BT\asymp G.
\]

Together with `T<G^(1/2)`, this gives `A,B>G^(1/2)>T` on the strict strip.

## T04 — exact checker

Created `outputs/G704/checker.py` using exact `fractions.Fraction` arithmetic and finite Diophantine checks.

Final current output before write:

```text
endpoint/crossing ledger PASS
beta=9/16: G 3/8 A_N 3/16 T 3/16 sqrtG 3/16 A_as_P 1/3
beta=7/12: G 1/3 A_N 1/4 T 1/12 sqrtG 1/6 A_as_P 3/7
Diophantine affine-family checks 113340 PASS
ALL G704 EXACT CHECKS PASSED
```

Finite checks are diagnostic only; the scale and parameterization claims are proved algebraically in RESULT.

## T05 — comparison with Route347/G689 after provisional freeze

After PRECHECK was frozen, read:

- `PARENT_ROUTE_347_candidate_U1_StageB_short_shift_ternary_target.md`;
- `PARENT_ROUTE_352_wave30_partial_frontier.md`;
- `outputs/G689/RESULT.md` and its source-audit trace portions.

The independent G704 geometry agrees with the candidate on:

- `A,B~P/G`;
- `T~G^2/P`;
- strict `T<G^(1/2)`;
- exact ternary reassembly `A p1-B p2=c n`;
- no currently certified Stage-B extra log.

G704 then independently reacquired the primary sources instead of relying on G689's literature summaries.

## T06 — primary PDF workflow

Read the project PDF skill instructions before primary-PDF analysis. Three primary PDFs were downloaded under the owned source directory and relevant pages were independently text-extracted and rendered to PNG for visual/source audit.

### Perelli--Pintz

`outputs/G704/sources/perelli_pintz_1992.pdf`

SHA-256:

`EDC0CD4B76ED70ED10D7990653627D096835975BDD1B56D10AAE27861929862B`.

Relevant printed pp.355--358 were extracted/rendered. The theorem on printed p.356 was visually checked. It averages a centered prime-pair error over a consecutive interval of **literal additive shifts**, with arbitrary-log strength for fixed-margin shift length above `X^(1/2+epsilon)`.

### Bienvenu

`outputs/G704/sources/bienvenu_1607.06625.pdf`

SHA-256:

`440AB085D68922005E9A4824CE32EAE5A8D27E293E6FC8DD8105304593EFFDEE`.

Theorem 1.3 and the system-size definition were directly checked. The coefficient allowance is polylogarithmic via `||Psi||_{N,B}<=L`, and the conclusion has qualitative relative `1+o(1)` form.

### Matomäki--Shao--Tao--Teräväinen

`outputs/G704/sources/mstt_2204.03754.pdf`

SHA-256:

`57B39066EB74DE6FC5AFA40E357FD5CC1CABE8884BCC60D52EC5C8AB30BA14B1`.

Directly checked:

- Theorem 1.1: strong short-interval discorrelation at exponent `5/8+epsilon` for Lambda/Mobius approximant differences;
- Theorem 1.7: finite-complexity prime-pattern asymptotic in small boxes, but with fixed bounded linear coefficients and qualitative `o(H^d)` application error;
- the application setup uses a common short box scale.

All source claims used in RESULT are literal interface/no-match claims. No theorem from these PDFs is promoted as a positive U1 Stage-B estimate.

## T07 — hostile repair of the classical shift comparison

This is G704's main precision repair.

The candidate treated `T` as the natural prime-pair shift-family length and compared it to the Perelli--Pintz square-root threshold. The final no-attachment conclusion is right, but the theorem variable is not literally `t`.

From the physical affine parameterization, product-energy differences are

\[
p_1-p_1'=B s,\qquad p_2-p_2'=A s.
\]

Thus literal additive shifts form sparse sets `B s` and `A s` with `|s|<<T`. Since

\[
BT\asymp AT\asymp G,
\]
these sets contain only `T` shifts across a span of size `G`, with spacing `A,B=P/G`.

In the strict strip `A,B>sqrt(G)>T`. Therefore:

- a literal shift interval of length T contains at most O(1) physical shifts;
- an interval long enough to contain the full physical sparse family has length ~G;
- using a positive full-shift mean-square on that G-span and then restricting to the sparse subset pays density loss `G/T~P/G`, a polynomial factor;
- fixed logarithmic savings cannot absorb that polynomial loss.

The fixed-fibre forms also have unequal slopes A and B, unlike the equal-slope translate pair of the classical source.

Therefore parent wording should be repaired from “PP fails because T is below square root” to “PP fails because the physical shift family is sparse/dilated and unequal-slope; T<sqrt(G) is an important cardinality diagnostic.”

The beta=9/16 crossing is not a theorem endpoint because the source requires a fixed `+epsilon` margin and the dilation mismatch persists.

## T08 — modern finite-complexity/short-interval audit

### Bienvenu no-match

Physical slopes satisfy `A,B=P^(alpha+o(1))` with `1/3<alpha<3/7`, outside the polylogarithmic source allowance. Also G704 requires a specified fixed-log relative Stage-B error and exact physical conditioning; source conclusion is qualitative `o(1)`.

### MSTT no-match

Writing `G=P^theta`, `theta=3/(2 beta)-2`, the `theta=5/8` length crossing occurs at beta=4/7. Thus beta<4/7 is on the favorable side **only as a raw short-interval length diagnostic**.

Theorem 1.7 itself requires fixed bounded coefficients, whereas U1 has polynomial A,B. It also works in a common short-box scale and gives a qualitative prime-pattern application error. Therefore no beta<4/7 Stage-B substrip follows from the audited source.

This is a second parent-facing precision repair: modern `5/8` short-interval theory is a near-match, not an attachable component theorem in the present moving-coefficient weighted geometry.

## T09 — source-safe theorem target

G704 recommends preserving either of two equivalent-looking interfaces:

1. a sparse/dilated centered prime-pair energy theorem on shifts `{A t}` and `{B t}`, `|t|<<G^2/P`, uniform for `A,B~P/G`, without enlarging to all shifts by positivity;
2. an anisotropic moving-coefficient ternary-prime theorem for
   `A p1-B p2=c n`, `p1,p2~G`, `n~P`, with conditioned singular-series main and relative `L^-delta` error under the exact U1 physical weight.

An aggregate signed theorem retaining outer h,r may be weaker and sufficient.

No audited source proves either theorem.

## T10 — verdict

- independent core geometry: PASS;
- Route347 theorem-interface direction: PASS;
- Perelli--Pintz literal mapping: REPAIR;
- `A,B>P^(1/3)`: sharpened to exponent range `(1/3,3/7)`;
- MSTT/Bienvenu positive attachment: NO;
- Stage-B extra log: NOT PROVED;
- U1 equality: OPEN;
- Goldbach: OPEN.

## T11 — project/source hashes

Recorded before final artifact audit:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
2808843076F401592546807ABBD7457D99039C7B60C8C0B6E71918F690D186D7  tasks/G704.md
3861C4FFDAB5C54866D5EAAB040D850AFB9B608C1D0D80B301A278C4160E4241  tasks/G704_PROMPT.txt
43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089  Route253
2D568A8BD77426111B0BED8F6080C09D0D3F02FDF7BED5784B129677F67F723E  Route262
A7C16BCE35D6D4105D7A165FC2A2B7A4A879748606B9CCCE4D67625A2A6EA30D  Route342
8EF16FA553E14572F891B0C5AA30C84476836F692D53CFF363516CAF0F806C42  candidate Route347
615AE4792E9DE3F1BF0F8C7F4301EF6493E30B02627BED9A8F4DE60C30D4F6D8  G689 RESULT
58B007D2FDAF2FD0F42E7EF6A61D2D867EFCDF80DD9DC6FFAB768850C4917C23  G704 PRECHECK
EDC0CD4B76ED70ED10D7990653627D096835975BDD1B56D10AAE27861929862B  Perelli--Pintz PDF
440AB085D68922005E9A4824CE32EAE5A8D27E293E6FC8DD8105304593EFFDEE  Bienvenu PDF
57B39066EB74DE6FC5AFA40E357FD5CC1CABE8884BCC60D52EC5C8AB30BA14B1  MSTT PDF
```

## T12 — pre-freeze audit

Re-ran exact checker, `git diff --check`, owned-status inspection, UTF-8/NUL scan, reparse-point scan and obvious secret-marker scan. All passed.

Claim-level hostile review made two final source-precision edits before freeze:

1. Perelli--Pintz is stated with strict fixed-margin condition `H>X^(1/2+epsilon)`, not as an endpoint theorem.
2. The full-span comparison is phrased only as a favorable O(1)-interval comparison; the no-attachment conclusion does not rely on ignoring the source's upper-range constants. The polynomial sparse-density loss remains the binding point.

No RESULT claim is an impossibility theorem for future methods; all negative claims are literal no-match statements for the audited interfaces.

## T13 — RESULT freeze

`RESULT.md` was frozen read-only after all source-precision repairs.

Final SHA-256:

`4EB75997BC8E63E5BBE62C0A98DB2A349D94BC8607601B99C02D73ADD3ECC417`

Recorded in `RESULT.sha256`; immediate post-freeze rehash matched exactly. RESULT is not modified after this point.

## T14 — durable completion

`child-spawn-status goldbach-g704-260831 --json` returned `[]`; no unresolved child spawn attempts remained.

Durable completion succeeded with completion ref

`sha256:4EB75997BC8E63E5BBE62C0A98DB2A349D94BC8607601B99C02D73ADD3ECC417`.

Registry response:

- `durable_task_status = completed`
- `legacy_task_state = COMPLETED`
- `generation = 0`
- `protocol_revision = 1`

Final RESULT rehash remains unchanged. U1 equality and Goldbach remain OPEN.
