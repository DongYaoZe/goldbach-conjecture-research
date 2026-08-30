# G253 TRACE — hostile audit of Route121 q=1 isolation and Route111/117 unification

Date: 2026-08-30  
Durable child task: `goldbach-g253-260830`  
Durable logical session: `s_81471a63a1696e06ed00035c`  
Active run: `r_bad53b30d6acef967aa69a6d`  
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`  
Write boundary: **only `outputs/G253/`**.

## T00 — session / Goal mode / binding

Started a new Local Shell MCP durable logical session before substantive work, created a Goal-mode plan, and bound the LWS child with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g253-260830 --session-id s_81471a63a1696e06ed00035c
```

Binding returned

```text
goldbach-g253-260830 session=s_81471a63a1696e06ed00035c
```

No Lean/lake command is used. No push is used. No shared synthesis file is edited.

## T01 — governing and cited project sources read independently

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G253.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`;
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`;
- `tasks/G238.md`, `outputs/G238/RESULT.md`, `outputs/G238/TRACE.md`;
- `tasks/G242.md`, `outputs/G242/RESULT.md`, `outputs/G242/TRACE.md`;
- `tasks/G243.md`, `outputs/G243/RESULT.md`, `outputs/G243/TRACE.md`;
- `tasks/G245.md`, `outputs/G245/RESULT.md`, `outputs/G245/TRACE.md`;
- `tasks/G247.md`, `outputs/G247/RESULT.md`, `outputs/G247/TRACE.md`.

Important inherited correction checked rather than silently adopted: G242 refutes G238's overstatement that Route117 leaves only a balanced square-root Type-II region. The valid Route117 statement is the one-sided transformed deletion `bd>sqrt(N)/log^B N`, with highly unbalanced survivors still allowed. The current Route117 synthesis already contains that correction.

## T02 — primary Möbius-BV theorem checked independently

Primary cached source:

`literature/murty_vatwani_chowla.pdf`

Independent SHA-256:

```text
8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E
```

Used `pdftotext -layout` directly on the PDF and inspected Proposition 3. The statement says: for every fixed `A>0` there is `B=B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Hostile points confirmed from the primary paper:

- all residue classes are allowed; no coprimality condition is present;
- the endpoint maximum is explicit;
- `B` depends only on the requested fixed saving exponent;
- the modulus level is square root divided by a logarithmic power.

This is sufficient to coordinate a common q=1 cutoff between Routes111 and 118, after requesting enough spare logarithms for the larger loss ledger.

## T03 — selector coefficient implication rederived from scratch

Route118's coefficient is

\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,s\le R}\mu(s).
\]

If `q>1` and `rad(q)<=R`, every nonzero Möbius divisor `s|q` is squarefree and therefore `s|rad(q)<=R`; the truncation removes none of them, so

\[
c_R(q)=\sum_{s|q}\mu(s)=0.
\]

Hence

```text
c_R(q) != 0 and q>1
=> P^+(q)<=R and rad(q)>R.
```

If also `q|y`, every prime in `rad(q)` is at most `R` and divides `y`; thus

```text
rad(q) | s_R(y).
```

Therefore `s_R(y)>=rad(q)>R`. Repeated prime powers disappear under `rad`; no squarefreeness of q is required.

This proves the challenged implication exactly.

## T04 — independent finite repeated-prime diagnostic

Ran a dependency-free in-memory Python checker for toy cutoffs `R=5,10,30`.

It verified:

- `nu_R(y)=sum_{q|y} c_R(q)mu(y/q)` for all tested `y<500`;
- no tested nonzero repeated-prime `q` dividing `y` had `s_R(y)<=R`;
- explicit repeated-prime nonzero coefficients exist, so the test was not vacuous.

Examples printed:

```text
R=5:  q=12,18,20,24,36 have c_R(q)=-1 and rad(q)>R
R=10: q=28,45,56,63,75 have c_R(q)=-1 and rad(q)>R
R=30: q=68,76,84,92,99 have nonzero c_R(q) and rad(q)>R
PASS selector convolution and support implication through toy ranges.
```

These checks are sanity evidence only. T03 is the proof.

## T05 — exact same-share selector projection

Fix `(d,k)` and set `y=N-dk>0`. Before any Type-I deletion,

\[
\sum_{q|y}c_R(q)\mu(y/q)=\nu_R(y).
\]

Two cases:

1. `s_R(y)<=R`: T03 rules out every nonzero q>1 divisor term, so only q=1 remains and the coefficient is exactly `mu(y)`.
2. `s_R(y)>R`: `nu_R(y)=0`, so the complete q>R correction band cancels the q=1 coefficient on that same share.

This is precisely the Route121 projector interpretation. No counterexample was found.

## T06 — q=1 comparison with Route111 and the y<=R endpoint

After choosing a common q=1 Type-I threshold `D`, Route118 leaves

\[
U_1(D)=\sum_{dk+y=N,d>D}\mu(d)\mu(y)\log k.
\]

Route111 is

\[
R_{111}(D)=\sum_{dk+y=N,y>R,d>D}\mu(d)\mu(y)\log k.
\]

Their exact difference is the `1<=y<=R` sum. Bound it absolutely. For `n=N-y`,

\[
\sum_{dk=n}|\mu(d)\log k|\le\tau(n)L\le2\sqrt N L.
\]

Thus

\[
|U_1(D)-R_{111}(D)|\le2R\sqrt N L.
\]

Because `R=N^{o(1)}`, this is `O_A(NL^{-A})` for every fixed A. This settles the endpoint challenge without any Möbius cancellation.

Also, the implicit Route111 upper bound on `k` is automatic: from `d>D` and `dk<N-R`,

\[
k<(N-R)/D<\sqrt N L^B.
\]

The `k=1` term has weight `log1=0`.

## T07 — cutoff/exponent mismatch audit

The route notes use letters `B` chosen for different final error budgets. Literal equality of the archived thresholds is therefore unjustified.

Safe procedure:

1. fix desired final exponent `A`;
2. choose a primary-theorem saving `K(A)` strong enough for both Route111 and the selector-weighted Route118 Type-I proof;
3. take the single `B=B_MV(K(A))` from Proposition 3;
4. define `D=sqrt(N)L^{-B}` and use it in both q=1 arguments.

At q=1, Route118's actual modulus is `d/(d,1)=d` and `X_1=N`, so the two boundaries coincide exactly under this choice.

If formulas with two prior admissible thresholds are compared after the fact, their symmetric-difference collar is not zero. It must be bounded separately, or one route must be rerun with the common stricter exponent. The same warning applies to the `log N` versus `log(3N)` convention.

Conclusion: Route121's phrase “up to the choice of spare logarithmic exponent” is correct, but it is a reparameterization statement, not a literal identity of archived numerical cutoffs.

## T08 — Type-I deletion mismatch: exact aggregate accounting

Write Route118's exact full q-component after `Lambda=mu*log` as `S_q=S_q^I+S_q^II`, where `I` is the actual-modulus range

\[
d/(d,q)\le D_q.
\]

Let `Q_A` be the hostile-certified high-q cutoff. Route118/G245 proves

\[
E_I:=\sum_{q\le Q_A}c_R(q)S_q^I=O_A(NL^{-A}),
\]

and

\[
E_H:=\sum_{q>Q_A}c_R(q)S_q=O_A(NL^{-A}).
\]

Hence exactly

\[
(\Lambda\oplus\nu_R)(N)
=\sum_{q\le Q_A}c_R(q)S_q^{II}+E_I+E_H.
\]

Thus the loss of coefficientwise cancellation on selector-excluded shares after q-dependent survivor indicators is globally accounted for by the already-controlled aggregate errors.

Hostile caveat: this does not imply `E_I` is small after arbitrary additive-share, d/k, or other localization. Route118 proves the full aggregate bound. The phrase “the mismatch lies in the error” must not be reused coefficientwise or under new localizers without checking stability.

On retained shares no aggregate caveat is needed: q>R terms are support-forbidden before and after deletion.

## T09 — global cross-share cancellation remains possible

The support argument is local in `y=N-dk`. It gives no positivity or orthogonality between scalar totals coming from different y.

Therefore the following is not proved and must not be inferred:

```text
q>R is absent on retained shares
=> total q>R cannot cancel total q=1.
```

It may cancel numerically across excluded versus retained shares in the final sum. Route121 explicitly states this caveat; G253 confirms it is necessary and sees no theorem in the audited chain removing that possibility.

## T10 — Route117 transform and why termwise intersection is illegal

With the common cutoff, the Route111 q=1 core is

\[
R_{111}(D)=\sum_{dk+y=N,y>R,d>D}\mu(d)\mu(y)\log k.
\]

Because `d>D>1` for large N, use

\[
\mu(d)=-\sum_{et=d,t>=2}\mu(e).
\]

This gives exactly

\[
R_{111}(D)
=-\sum_{k,e,t:\ et>D,\ ket<N-R}
(\log k)\mu(e)\mu(N-ket),
\]
with `k,t>=2`, `e>=1` (k=1 is harmless zero weight).

Route117's additional maximal-BV deletion is in modulus `ke`; after removing `ke<=D_*`, it leaves its one-sided transformed survivor.

This transformation is not term-preserving relative to Route118:

- one Route118/Route111 term with coefficient `mu(d)` becomes a signed sum over all proper factorizations `d=et`;
- Route117's new modulus is `ke`;
- Route118's general-q modulus is `d/(d,q)`;
- survivor conditions therefore live on different variable spaces.

So a statement such as “keep only terms satisfying both Route117 and Route118 survivor inequalities” has no justification. The legal operation is to replace the **entire scalar q=1 component** by its exact Route117 expansion and then its proven aggregate deletion.

## T11 — strongest safe hybrid unification

For fixed `A`, after choosing a common initial q=1 cutoff `D`, Route118 gives

\[
P_R(N)=U_1(D)+\sum_{q\in\mathcal B_R}c_R(q)U_q^{II}(N)+O_A(NL^{-A}),
\]
where

\[
\mathcal B_R=\{q:R<q\le Q_A,\ P^+(q)\le R,\ rad(q)>R\}.
\]

By T06,

\[
U_1(D)=R_{111}(D)+O_A(NL^{-A}).
\]

By Route117/G242,

\[
R_{111}(D)=H_{117}(D,D_*)+O_A(NL^{-A}),
\]
where

\[
H_{117}
=-\sum_{k,e,t:\ et>D,\ ke>D_*,\ ket<N-R}
(\log k)\mu(e)\mu(N-ket).
\]

Hence

\[
\boxed{
P_R(N)=H_{117}(D,D_*)+
\sum_{q\in\mathcal B_R}c_R(q)U_q^{II}(N)
+O_A(NL^{-A}).
}
\]

This is the strongest exact unification found. It is hybrid rather than termwise: Route117 supplies a theorem-facing coordinate for q=1; Route118 keeps the selector correction band in its own q-dependent coordinate.

No part of this identity proves either scalar is individually small or excludes cancellation between them.

## T12 — verdict ledger

- challenged radical/support implication, including repeated primes: **proved**;
- exact same-share selector isolation: **proved**;
- `y<=R` difference between q=1 Route118 and Route111: **arbitrary-log negligible absolutely**;
- q=1 core alignment: **valid after choosing one common BV exponent/cutoff**;
- different archived cutoffs may be silently equated: **no**;
- Type-I survivor destroys exact excluded-share cancellation: **yes locally**, but the global discrepancy is the already-controlled aggregate Type-I/high-q error;
- aggregate error control may be localized for free: **no**;
- global cross-share q=1/q>R cancellation is impossible: **not proved / may remain possible**;
- Route117 and Route118 survivor estimates intersect termwise: **false as a method**;
- Route117 may replace the scalar q=1 Route118 component after exact reassembly: **yes**;
- hybrid remaining aggregate is known small: **open**;
- Goldbach conjecture: **OPEN**.

## T13 — no forbidden operations

No Lean/lake command was run. No Git push was performed. No project write outside `outputs/G253/` was made by this child.

## T14 — frozen RESULT hash and final validation

Final `RESULT.md` SHA-256 (RESULT frozen before this TRACE append):

```text
62574006B65F9A818DC081C539463B09F1E4C3A5D46F30E74ED89220A69DA8AB
```

Validation passed:

- `outputs/G253/` contains only `RESULT.md` and `TRACE.md`;
- both files decode as strict UTF-8;
- `git diff --check -- outputs/G253` reports no whitespace error;
- scoped `git status --short -- outputs/G253` shows only the owned untracked output directory;
- RESULT explicitly keeps Goldbach OPEN;
- no Lean/lake command was run;
- no Git push was performed.

`RESULT.md` will not be modified after this hash.

## T15 — stale spawn reconciliation and durable completion

The first official `child-complete` attempt was blocked by stale spawn `spawn_5cc46a4a9e7c49e3` in state `ARMED`.

Read-only `child-spawn-status` established that the attempt had

```text
window_handle = null
browser_pid = null
conversation_url = null
worker_id = null
```

so no browser-side spawn/send effect had begun. The LWS registry state machine was inspected and explicitly permits `ARMED -> FAILED`. The exact persisted G253 prompt was also re-read and matched the task executed by this already-bound durable session.

The stale pre-side-effect attempt was therefore retired through `Registry.update_child_spawn_attempt` with state `FAILED` and metadata recording `browser_replay_performed=false`, the bound logical session/run, and the reason. No browser window was opened, no prompt was replayed, and no send was performed.

The official completion command then succeeded with:

```text
child_task_id: goldbach-g253-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: outputs/G253/RESULT.md#sha256=62574006B65F9A818DC081C539463B09F1E4C3A5D46F30E74ED89220A69DA8AB
```

`RESULT.md` was not modified after hashing.
