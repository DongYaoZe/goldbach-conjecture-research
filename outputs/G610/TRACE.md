# G610 TRACE — hostile duplicate of G596 H4 exceptional Fourier/pole channel

Date: 2026-08-31  
Durable child: `goldbach-g610-260831`  
Logical session: `s_86411ffd87791cfa9342655c`  
Write boundary: only `outputs/G610/`.

No Lean/lake command is used. No push is performed. Fixed adversarial even Goldbach target throughout.

## T00 — bootstrap / durable binding

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G610.md`;
- `tasks/G610_PROMPT.txt`.

Started a new Local Shell logical session and Goal plan. The current Local Shell connector did not expose a non-null active-run identifier, so calls used the returned logical `session_id` with the connector-required `session_run_id=null`; the session itself remained durable.

Bound the child:

`goldbach-g610-260831 -> s_86411ffd87791cfa9342655c`.

The task's strict blind fence was activated: do not read `outputs/G596`, Route273, or Route274 before freezing `PROVISIONAL.md`.

## T01 — blind-stage allowed project inputs

Read Route261:

`PARENT_ROUTE_261_hostile_certified_H4_all_tau_primitive_collapse_and_recentering.md`.

Certified coordinate:

\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,\qquad (a,c)=1,
\]

\[
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
\]

Also read the already-certified antecedents Route250, Route251 and Route239 to recover the exact ratio-projector definition, ordinary principal-density distinction, and known H4 open interface. None is blind-fenced by G610.

## T02 — blindness incident

A broad content search was used to locate occurrences of the primitive projector while attempting to exclude Route273/274. The exclusion expression used `Route273`, but the actual filename contains `Route_273`. Therefore the grep output accidentally exposed exactly one Route273 line before provisional freeze:

`sum_M chi(M) P_1^(tau)(M) M^{-s}`.

No Route273 file was opened; no context, formula for the transform, residue, local factors, 2-adic conditions, alignment criterion or verdict was exposed. `outputs/G596` and Route274 remained unread.

Protocol consequence: the subsequent provisional is accurately labelled **near-blind rather than perfectly strict-blind**. The incident is preserved in both PROVISIONAL and RESULT. No attempt is made to hide or retroactively relabel it.

## T03 — primary Guo/KMT audit before comparison

Preserved task-owned copies under `outputs/G610/sources/`.

### Guo

Source archive copied from the project cache:

`guo_2608.23500v3.tar`

SHA-256:

`9DBF542383507343814ACDA2B4DCCB19D81CF6EA77F58C54A5767E807F843EB3`.

Directly read `main.tex` and `sections/09_exceptional_modulus.tex` from the extracted source. The source identifies Jizhou Guo and is dated 26 August 2026.

Source facts used:

1. KMT's real-valued hybrid variance retains a possible real-character main.
2. In Guo's KMT specialization all surviving bad branches are organized by at most one primitive real Landau--Page conductor `q0`.
3. The exceptional shift set is defined by divisibility by that conductor.
4. If `q0` does not divide the relevant KMT modulus, the character main is removed by the source argument; induced branches from the same primitive character are the actual issue.
5. Guo explicitly does not identify this exceptional character with ordinary principal density.

### KMT

Source archive:

`kmt_1909.12280.tar`

SHA-256:

`FD7F866A7A9FEB16A2341FBB62B66E1272CAE6401A3B8AAD963CFECC026CC7B6`.

Directly read `intro.tex`, `mainthms.tex`, and `linnik.tex`.

Source facts used:

- Corollary `HybridReal` retains the one most-correlated real-character main.
- Möbius Corollary `cor_mobius` removes it except possibly on multiples of one `q0`; KMT explicitly says the exclusion is necessary if Siegel zeros exist because they bias Möbius residue classes.
- The relevant zero-free alternative has at most one real simple exceptional zero/real character.

A current external check on 2026-08-31 also found arXiv:2608.23500 still listed under Jizhou Guo and confirmed the published KMT paper at DOI `10.1112/plms.12546`. No withdrawn source was used positively.

## T04 — independent exceptional-pole derivation

From

\[
\mathcal P_1^{(\tau)}(M)
=\sum_{uv=M}\mu(v)\log u\,(u/v)^{i\tau},
\]

and a primitive character `chi`, direct Dirichlet-series multiplication gives

\[
\sum_M\chi(M)\mathcal P_1^{(\tau)}(M)M^{-s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
\]

If `L(beta0,chi)=0` is the possible simple exceptional zero, the denominator zero occurs at

\[
s=\beta_0-i\tau,
\]

with residue

\[
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\]

At `tau=0` this is `-1`. Since `L'(beta0,chi)!=0`, the residue is nonzero throughout a neighborhood of zero material frequency. This proves that the exceptional pole cannot be removed merely by deleting the single point `tau=0`.

No sibling formula was used in this derivation: it follows directly from the factorization defining the projector.

## T05 — independent multiplicative Fourier coefficient

Let the primitive real character have conductor

\[
D=2^\nu d,\qquad \nu\in\{0,2,3\},
\]

with `d` odd squarefree. Define

\[
J_D(a,c)=\frac1{\phi(D)}\sum_{x\bmod D}\chi(x)\chi(c-ax).
\]

This is the same-character coefficient of `chi(c-an)` on the multiplicative unit group. CRT makes it a product of local factors.

### Odd p

Direct Jacobi-sum algebra produced

\[
J_p(a,c)=
\begin{cases}
0,&p|a,\\
\chi_p(-a),&p|c,\\
-\chi_p(-a)/(p-1),&p\nmid ac.
\end{cases}
\]

No bound is used: these are exact.

### 2-adic conductor 4

Exact enumeration/algebra gives

\[
J_4(a,c)=0
\]

unless `a` is odd and `c` even. On that face,

\[
J_4(a,c)=\chi_{-4}(-a)(-1)^{c/2}.
\]

### 2-adic conductor 8

For either primitive quadratic character modulo 8,

\[
J_8(a,c)=0
\]

unless `a` is odd and `4|c`. On that face,

\[
J_8(a,c)=\chi(-a)(-1)^{c/4}.
\]

Thus the 2-adic local factor is an exact zero-or-unit gate.

## T06 — sharp alignment classification before sibling comparison

Let

\[
u_{mis}=\prod_{p|d,p\nmid c}p.
\]

If no exact-zero factor occurs,

\[
|J_D(a,c)|=\prod_{p|u_{mis}}(p-1)^{-1}.
\]

Therefore:

- odd conductor prime in slope `a` -> exact zero;
- failed 2-adic gate -> exact zero;
- odd misalignment -> exact `1/(p-1)` attenuation per prime;
- full unit-magnitude coherence iff
  \[
  D/(D,2)|c.
  \]

On that coherent face the local relations combine pointwise for **all integers**:

\[
\chi(c-an)=\epsilon_\chi(a,c)\chi(n),\qquad |\epsilon|=1.
\]

The exact sign is

\[
\epsilon=\chi(-a),\quad
\chi(-a)(-1)^{c/2},\quad
\chi(-a)(-1)^{c/4}
\]

according as `nu=0,2,3`.

This was the provisional's key new precision point.

## T07 — outer physical Möbius direction

On full coherence,

\[
\mu(n)\chi(c-an)=\epsilon\mu(n)\chi(n).
\]

Euler product:

\[
\sum_n\mu(n)\chi(n)n^{-s}=1/L(s,\chi).
\]

Thus the same exceptional zero is a simple pole of the outer direction. This directly rules out the inference “retain the physical Möbius sign and obtain generic cancellation” on the coherent exceptional face.

This is consistent with the primary KMT reason for excluding multiples of the exceptional conductor.

No lower bound on the complete physical H4 contribution is claimed.

## T08 — finite diagnostic before freeze

Created `checker.py` under `outputs/G610` using only the standard Python library.

Before provisional freeze it verified:

- 1,016 odd local-factor cases for `p=3,5,7,11,13,17,19`;
- all primitive local input pairs mod 4;
- both primitive quadratic characters mod 8;
- local pointwise coherent identities;
- CRT partial-alignment magnitude products.

All passed.

## T09 — provisional freeze

Wrote `PROVISIONAL.md` before reading G596/Route273/Route274.

Frozen read-only SHA-256:

`92CC493BC8EC8863CD15444E36FA0D53E3B8AF211BEF9E18FAB6F02722163F6F`.

`PROVISIONAL.sha256` stores the same digest.

The provisional verdict was already:

**STRUCTURAL PASS / GENUINE FULLY ALIGNED EXCEPTIONAL SURVIVOR / NO H4 CLOSURE**, with sharp coherence `D/(D,2)|c`.

## T10 — post-freeze sibling/route comparison

Only after T09, opened:

- `outputs/G596/RESULT.md`;
- `outputs/G596/TRACE.md`;
- Route273;
- Route274.

G596 RESULT SHA-256:

`3A71E0842C8CB1E529E17D09F20FC9D003AE103B8625B6919BBF18FB883D8BF6`.

Route273 SHA-256:

`09BEB913DB90973FBCCFE7FB585C0EDEC95B499A5E6C05A1B3D5962E9EB31EA2`.

Route274 SHA-256:

`E3AF2B4E85B44AF08E161D70C5473B6041D1981B812741EB5ABA79F58A01F4A5`.

Comparison:

- exceptional transform: exact match;
- pole location/residue: exact match;
- odd local factors: exact match;
- outer `mu chi` pole: exact match;
- no fake `1/q0` density saving: no conflict;
- **2-adic full-alignment frontier: mismatch**.

G596 says the 2-adic primitive factor can have magnitude one on a “partially aligned” face, but then defines the strongest coherent branch and maintained Route273 hard core by `q0|c`. The independent exact factor shows these partially aligned faces are not merely large coefficients: they satisfy the same **pointwise character eigenidentity** and therefore carry the same double-pole mechanism.

## T11 — literal 2-adic counterexamples

After comparison, strengthened `checker.py` with explicit counterexamples to the necessity of `D|c`.

### D=4

Take

\[
a=1,\qquad c=2.
\]

Then `4` does not divide `2`, but

\[
J_4(1,2)=1,
\qquad
\chi_{-4}(2-n)=\chi_{-4}(n)
\]

for every integer `n`.

### D=8

Take

\[
a=1,\qquad c=4.
\]

Then `8` does not divide `4`, but for both primitive quadratic characters modulo 8,

\[
|J_8(1,4)|=1
\]

and the corresponding pointwise eigenidentity holds for every `n`.

These are exact finite identities and directly refute “`q0|c` is necessary for maximal coherence.”

The corrected condition is `q0/(q0,2)|c`.

## T12 — residual/physical p-adic correction

G596 residual:

\[
r_g=q_0/(q_0,c).
\]

For odd conductor `q0`, coherence remains `r_g=1`.

For even primitive quadratic `q0`, the corrected coherent set is

\[
r_g\in\{1,2\}.
\]

The extra `r_g=2` collar is inside Guo's arithmetic bad range because the major-arc cutoff is much larger than 2.

At the physical 2-adic valuation, if `2^nu||q0` with `nu=2` or `3`, the correct coherence requirement is

\[
v_2(C)\ge v_2(Bu)+\nu-1,
\]

not the stronger `+nu` condition used for literal `q0|c`.

Odd-p valuation statements from G596 remain unchanged.

## T13 — double residue normalization

G596's clean-model double-pole functional was audited algebraically. No hidden `1/q0` saving appears. The character coefficient belongs to a normalized unit-group Fourier expansion, while progression density contributes `q0/phi(q0)`.

The same double-pole expression remains valid after the G610 repair; its support is enlarged from `q0|c` to `q0/(q0,2)|c`, with the exact 2-adic sign inserted into `kappa`.

No current theorem was found that sums these explicit mains with arbitrary-log cancellation over the physical outer H4 family.

## T14 — current-source status check

Web verification on 2026-08-31 found:

- arXiv:2608.23500 currently listed under Jizhou Guo, title *Quantitative Logarithmic Chowla Correlations Uniformly over Growing Shifts*;
- KMT arXiv:1909.12280 and the published PLMS article, first published 25 June 2023, DOI `10.1112/plms.12546`.

The locally audited Guo archive is the project's v3 snapshot dated 26 August 2026. G610 does not infer uninspected later theorem text from the web listing.

## T15 — source hash ledger

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
F4F561F9C9F1DF49B864A97DD7F000958B3A7F3D28CD2EFD52B9E07851034092  tasks/G610.md
9A93DBE01D733B2DF365F216A6D10EADC43B4AECFA7365A31F04973BA92DF4C4  tasks/G610_PROMPT.txt
799DB30E92EC56584904115084E312BBE330A7183305C6D9EAE002D7911C8426  Route261
7089255C325322FBA4B6A4F85EC207B8D00346C035FCD3800CB95D3894750E34  Route250
AE503D8CA493F83CF214577F5D89D745DD02BAEB8BE0E005405554D3ABE39399  Route251
5D48E9B9CEB25998C5D3B66F643799FB53B82E032AA773F21B16CD88CD094BA3  Route239
3A71E0842C8CB1E529E17D09F20FC9D003AE103B8625B6919BBF18FB883D8BF6  G596 RESULT
09BEB913DB90973FBCCFE7FB585C0EDEC95B499A5E6C05A1B3D5962E9EB31EA2  Route273
E3AF2B4E85B44AF08E161D70C5473B6041D1981B812741EB5ABA79F58A01F4A5  Route274
9DBF542383507343814ACDA2B4DCCB19D81CF6EA77F58C54A5767E807F843EB3  Guo v3 source archive
FD7F866A7A9FEB16A2341FBB62B66E1272CAE6401A3B8AAD963CFECC026CC7B6  KMT source archive
```

## T16 — mathematical classification before final freeze

- G596/Route273 exceptional pole channel: **PASS structurally**.
- Odd-prime local Fourier ledger: **PASS**.
- 2-adic local ledger: **sharpened exactly**.
- `q0|c` as necessary for maximal coherence: **FAIL / REPAIR**.
- sharp coherence `q0/(q0,2)|c`: **proved**.
- extra coherent `r_g=2` even-conductor collar: **proved**.
- outer Möbius automatic cancellation: **correctly rejected by G596**.
- double-residue main: **passes clean-model normalization, support enlarged**.
- exceptional signed outer-main theorem: **OPEN**.
- generic H4 balanced fixed-reflection survivor: **OPEN**.
- Goldbach: **OPEN**.

The formal verdict is therefore **REPAIR**, not PASS: Route273's qualitative mechanism survives but its exact maintained hard core must be enlarged at the prime 2.

Final RESULT freeze, checker rerun, secret/scope checks, SHA-256 sidecar and durable completion are recorded after this stage.

## T17 — final freeze / durable completion

Final checker output:

```text
odd local checks: 1016
mod4 local checks: 12
mod8 local checks: 96
fully aligned pointwise identities: PASS
2-adic D|c counterexamples: PASS (D/(D,2)|c is sharp)
partial-alignment magnitude checks: PASS
ALL G610 CHECKS PASSED
```

Mechanical validation:

- task-owned secret scan: no findings;
- UTF-8 text guard: no NUL and no U+FFFD in task text artifacts;
- trailing-whitespace guard: pass;
- scoped Git status shows only the untracked owned directory `outputs/G610/`;
- all project writes by this child are under `outputs/G610/` apart from required LWS registry/session operations in the separate supervisor repository;
- `PROVISIONAL.md` remains read-only with SHA-256 `92CC493BC8EC8863CD15444E36FA0D53E3B8AF211BEF9E18FAB6F02722163F6F`;
- `RESULT.md` was frozen read-only before the completion reference was issued.

Final RESULT SHA-256:

`BC52EBC223A2EDCD82AA35C2A2E1FA352235FE2D37342B2AC566CAE41A5C7FC8`

`RESULT.sha256` contains the same digest.

LWS durable completion returned:

- child task: `goldbach-g610-260831`;
- durable status: `completed`;
- legacy state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`;
- completion ref: `outputs/G610/RESULT.md#sha256=BC52EBC223A2EDCD82AA35C2A2E1FA352235FE2D37342B2AC566CAE41A5C7FC8`.

No Lean/lake command was run. No push was performed.
