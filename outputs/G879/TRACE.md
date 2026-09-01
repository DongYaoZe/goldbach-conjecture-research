# G879 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g879-260901`
Logical session: `s_a5d36f6c7172bd1accd3d4ca`

## T0 — assignment and scope

Task: strict hostile duplicate of G835 matched-long aggregate corridor.

Required scope enforced:

- fixed adversarial even `N` throughout;
- no target averaging;
- preserve physical Möbius/kappa/root-number signs and one-count chronology;
- do not use unfinished G830 or G824 positively unless they become frozen/hash-valid before the dependency gate;
- no Lean/lake;
- no push;
- writes only under `outputs/G879`.

Started durable Local Shell logical session and Goal plan, then bound durable child id `goldbach-g879-260901` to this session.

## T1 — dependency gate

Read:

- `tasks/G879.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `CURRENT_FRONTIER.md`.

At the dependency gate, `CURRENT_FRONTIER.md` stated Wave34 was 46/48 frozen and G824/G830 remained active.

Direct filesystem check found:

- `outputs/G830/RESULT.md` exists but is writable;
- no `outputs/G830/RESULT.sha256` exists.

Therefore G830 is provisional and was not used positively. G824 was not used.

Frozen G835 target artifact was verified read-only with matching sidecar:

`61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a`.

## T2 — frozen inputs read independently

Read and hash-checked the relevant frozen evidence:

- G784 rowwise actual-conductor theorem;
- G609 hostile mixed-seminorm / tau / fixed-polylog restoration audit;
- G716 hostile primitive-label and sign audit;
- G732 corrected matched third-factor/residue theorem interface;
- Route278 hostile-certified punctured-tau reduction;
- Route357 hostile-certified global exceptional-label synchronization.

The independent reconstruction does not take G835's integration proof as an input; G835 is the theorem being audited.

## T3 — primary-source check

Directly inspected cached primary source:

`outputs/G784/sources/benli_src/main-arxiv-v3.tex`

SHA-256:

`01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f`.

The source explicitly contains Corollary 1.1 with hypotheses `T>=4`, `q>400000`, `beta_1>1-1/(10 log q)` and constants

`c1=10, c2=1, c3=107, c4=1/16`.

It also contains the primitive Phragmen--Lindelof lemma used in the row theorem.

Live arXiv status check on 2026-09-01 confirmed `arXiv:2410.06082v3` is still the current version, last revised 2026-01-08; no later version is listed. The record links the related published DOI.

Thus no corrected/withdrawn/later source supersedes the cached v3 used positively.

## T4 — row theorem restated at the correct interface

For one matched physical row, keep

`u=hv`, `h=(u,rad C)`, `(v,C)=1`,

`g_h=(Bh,C)=h t_h`, `a_h=B/t_h`, `c_h=C/(h t_h)`.

Exact sign chronology:

`mu(hv) mu(g_h) = mu(v) mu(t_h)`.

No independent `mu(h)` remains.

Matched primitive-label condition:

`r_h^*=q_*/(q_*,c_h) in {1,2}`.

Frozen G784 row theorem applies only after genuine Mellin-admissibility is verified and gives row error

`O_{A'}(S_J V_h^{beta_*} L^{-A'})`

under

`log V_h >= C_{A',D,B_J}((loglog N)^2 + log q_*)`.

## T5 — hostile seminorm audit

The potential failure is an unbounded seminorm when the post-residue `x` integral is viewed as a function of `v`.

On the maintained smooth H4 cells the moving affine product is

`m=c_h-a_h v x`,

and the legal macroscopic support has `m~c_h`, so `|a_h v x|/m=O(1)`.

A normalized `v d/dv` derivative is therefore a bounded combination of normalized outer/product derivatives, plus derivatives of `m^{-i tau}`. On the material band `|tau|<=L^D`, a fixed number of such derivatives costs only a fixed power of `L`.

This validates a uniform fixed Mellin exponent `B_J` after the legal subdivision already required by G784.

A hard moving breakpoint is not ignored. If a row cannot be subdivided into a genuine Mellin-admissible cell, it is not placed in the corridor.

## T6 — exact `h` restoration

For outer physical block `u~X`, the target-sharing split is unique and

`V_h~X/h`.

Since `0<beta_*<1` and populated long rows have `V_h>=1`,

`V_h^{beta_*} <= V_h`.

Therefore

`sum_h V_h^{beta_*} <= const * X sum_{h|rad C} 1/h`

and

`sum_{h|rad C}1/h = product_{p|C}(1+1/p) <= sum_{n<=C}1/n <= 1+log C << L`.

Thus the complete positive `h` restoration costs one fixed logarithm, not `tau(C)` and not an unspecified `N^{o(1)}`.

The matching restriction only shrinks this bound. `t_h` and `g_h` are deterministic once `h` is fixed.

## T7 — conductor-count audit

Route357 supplies at most one synchronized primitive exceptional label `chi_*` for the fixed target/precision. Therefore there is one actual exceptional conductor `q_*`, not a family indexed by `h`.

`r_h^* in {1,2}` is determined by `h` and is not separately summed.

Elementary scalar check:

`q/phi(q) <= (1+log q)^2`,

using

`p/(p-1) <= (1+1/p)^2`

and

`product_{p|q}(1+1/p) <= 1+log q`.

Thus even the global conductor scalar is fixed-polylog.

## T8 — tau/lambda/localizer/one-count restoration

Route278/G609 removes `|tau|<=L^-J` and `|tau|>L^D` with arbitrary fixed logarithmic accuracy after choosing fixed `J,D` from the requested precision.

The remaining material band has measure `O(L^D)`.

G784's shifted derivative factor is fixed-polylog on this band. The physical tensor/localizer decomposition uses finitely many coordinates with dyadic and polylog-frequency subdivisions, so the legal `lambda`/cell restoration has total coefficient/count cost `L^{C_lambda}` for a fixed exponent.

No arbitrary divisor-bounded coefficient family is promoted to this class.

The outer physical tuple is counted once; gcd and matched-label data are deterministic selectors, not new independent sums.

Hence all non-`h` restoration is `L^{C_other}` for one fixed exponent.

## T9 — aggregate precision ledger

Collect the fixed restoration costs, including the `h` harmonic factor, material `tau` measure, localizer seminorms, tensor/cell labels and fixed external matched scalars, into `L^{C_rest}`.

Then the complete corridor remainder is bounded by

`XY L^{C_rest-A'}`

in the inherited physical normalization.

For requested final `A`, choose

`A'=A+C_rest+3`.

G784 is valid for every fixed `A'`; increasing `A'` only increases the fixed corridor constant. Therefore, after defining

`C_A^sharp=C_{A',D,B_J}`,

the aggregate remainder is

`O_A(XY L^-A)`

on

`log V_h >= C_A^sharp((loglog N)^2+log q_*)`.

This independently reproduces the G835 aggregate corridor.

## T10 — hostile non-promotions

The following were explicitly not promoted:

- all matched-long rows automatically satisfy Mellin admissibility;
- every fixed target has populated mass in the corridor;
- high-actual-conductor rows lie in the corridor;
- short/finitely localized `v` rows admit a continuous third pole;
- the corrected matched residue vanishes;
- this contour architecture gives a fixed `N^-eta` saving;
- H4 or Goldbach is closed.

The corrected residue factor `G_C(beta_*)/L'(beta_*,chi_*)` remains.

## T11 — diagnostic checker

Created `outputs/G879/CHECKER.py`.

Its successful output is:

```text
PASS reciprocal h-restoration <= X(1+log C)
PASS V_h^beta <= V_h for long rows
PASS q/phi(q) has an elementary fixed-polylog majorant
PASS arbitrary row accuracy absorbs h/tau/lambda/localizer fixed-log restoration
PASS Benli-Goel-Twiss-Zaman v3 cached primary source/constants
PASS frozen positive-dependency hashes
ALL_G879_DIAGNOSTICS_PASSED
```

The checker verifies elementary bookkeeping/source-integrity facts only. It is not a computational proof of the infinite analytic theorem.

## T12 — verdict before freeze

Strict hostile verdict:

**PASS G835 as stated.**

The PASS is specifically for the aggregate arbitrary-log **remainder** on the genuinely Mellin-admissible conductor/length corridor. The residue and the outside-corridor branches survive.

H4 remains OPEN. Binary Goldbach remains OPEN.

Final freeze/hash/scope/secret/durable-completion evidence is appended below.

## T13 — frozen RESULT and pre-completion validation

`RESULT.md` was frozen read-only after final validation.

Final RESULT SHA-256:

`b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`

`RESULT.sha256` contains the same digest.

Pre-completion validation:

- `python outputs/G879/CHECKER.py`: PASS;
- UTF-8/NUL/trailing-whitespace hygiene: PASS for RESULT/TRACE/CHECKER;
- scoped `git diff --check -- outputs/G879 tasks/G879.md`: clean;
- scoped git status shows only the new `outputs/G879/` child output;
- secret scan on `outputs/G879/**`: no findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T14 — durable completion

`lws child-complete` succeeded for `goldbach-g879-260901`:

- durable task status: `completed`;
- completion ref: `sha256:b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT hash is rechecked below and remained unchanged through durable completion.
