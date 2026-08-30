# G247 TRACE — adversarial audit of q=1 versus q>R cancellation in Route118

Date: 2026-08-30
Durable child task: `goldbach-g247-260830`
Logical session: `s_ffdbf5a001eea06ca76ecd80`
Active run: `r_ab31f4ab4bdc77fe293bb1c5`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write boundary: **only `outputs/G247/`**.

## T00 — session / Goal mode / binding

Started a new Local Shell MCP durable logical session before substantive work, created a Goal-mode plan, and bound it from the LWS repository with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g247-260830 --session-id s_ffdbf5a001eea06ca76ecd80
```

Binding returned `goldbach-g247-260830 session=s_ffdbf5a001eea06ca76ecd80`.

No Lean/lake command is permitted or used. No push is permitted or used.

## T01 — governing and cited project sources read independently

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G247.md`;
- `synthesis/PARENT_ROUTE_087_fixed_small_factor_Mobius_binary_diagnostic.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`;
- `tasks/G238.md`, `outputs/G238/RESULT.md`, `outputs/G238/TRACE.md`;
- `tasks/G242.md`, `outputs/G242/RESULT.md`, `outputs/G242/TRACE.md`;
- `tasks/G243.md`, `outputs/G243/RESULT.md`, `outputs/G243/TRACE.md`.

To verify the selector meaning behind Route118 rather than inherit it implicitly, also read:

- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`;
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`;
- `outputs/G236/RESULT.md`.

Key exact definitions independently rechecked:

\[
s_R(n)=\prod_{p\mid n,\ p\le R}p,\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R},
\]
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\qquad \nu_R=c_R*\mu,
\]
and `c_R(1)=1`, `c_R(q)=0` for every `2<=q<=R` (indeed for every `q>1` with `rad(q)<=R`).

## T02 — primary-source check of the Möbius BV input

Read the cached primary paper `literature/murty_vatwani_chowla.pdf` directly with `pdftotext -layout` and inspected Proposition 3. SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

The proposition explicitly gives, for every `A`, a `B(A)` such that the sum over moduli up to `x^(1/2)/(log x)^B` of the maximum over **all residue classes** and **all endpoints** of a Möbius progression sum is `O_A(x/log^A x)`. This confirms the theorem interface used in Route118's Type-I deletion.

## T03 — exact q=1 residual after Route118 Type-I deletion

Let

\[
X_q=N/q,\qquad
D_q:=X_q^{1/2}/(\log X_q)^B.
\]

Route118 leaves, up to arbitrary-log error and the already-truncated high-q tail,

\[
\mathcal T(N)=
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\ d/(d,q)>D_q}}
\mu(d)\mu(m)\log k,
\]
with actual q-support only `q=1` or `R<q<=Q_A`, `P^+(q)<=R`, `rad(q)>R`.

At `q=1`, `(d,1)=1`, hence the residual is exactly

\[
\boxed{
T_1(N)=
\sum_{\substack{dk+m=N\\ d>D_1}}
\mu(d)\mu(m)\log k,
\qquad D_1=N^{1/2}/(\log N)^B.
}
\]

The correction band is

\[
\boxed{
T_{>R}(N)=
\sum_{\substack{R<q\le Q_A\\P^+(q)\le R,\ rad(q)>R}}
c_R(q)
\sum_{\substack{dk+qm=N\\ d/(d,q)>D_q}}
\mu(d)\mu(m)\log k.
}
\]

No claim is made that `T_1` is large.

## T04 — coefficientwise recombination exposes where q>R can and cannot cancel q=1

Before Type-I deletion, fix `(d,k)` and put `y=N-dk>0`. The entire q-sum at this additive share is

\[
\mu(d)\log k
\sum_{q\mid y}c_R(q)\mu(y/q)
=\mu(d)\log k\,\nu_R(y).
\]

Thus q>R is not a generic free cancellation reservoir. It implements the exact selector identity:

- if `s_R(y)<=R`, then **no nonzero q>R coefficient can divide y**. Indeed any q on the correction support is R-smooth and has `rad(q)>R`, whereas `q|y` would force `rad(q)|s_R(y)<=R`. Therefore the q>R contribution at that additive share is identically zero and the coefficient is only `mu(y)` from q=1;
- if `s_R(y)>R`, then `nu_R(y)=0`, so the full q>R correction cancels the q=1 coefficient exactly at that same additive share:
  \[
  \mu(y)+\sum_{q\mid y,\ q>R}c_R(q)\mu(y/q)=0.
  \]

Therefore, in the exact undeleted recombination, q>R cancels q=1 **only on selector-excluded shares**. On the actual selector support `s_R(y)<=R`, q=1 is structurally isolated.

## T05 — effect of the Type-I deletion

After Type-I deletion, the coefficient at fixed `(d,k,y)` becomes

\[
\mu(d)\log k\left[
\mu(y)1_{d>D_1}
+
\sum_{\substack{q\mid y\\R<q\le Q_A}}
c_R(q)\mu(y/q)
1_{d/(d,q)>D_q}
\right].
\]

The survivor indicators prevent exact coefficientwise recombination on selector-excluded shares, but the mismatch is precisely part of the aggregate Type-I contribution already proved arbitrary-log negligible by Route118, together with the high-q tail. Crucially, on `s_R(y)<=R` there is still no q>R term at all, regardless of the survivor indicator.

Hence the global Route118 residual satisfies, at the theorem scale,

\[
T_1(N)+T_{>R}(N)
=
\sum_{dk+y=N}\mu(d)\nu_R(y)\log k
+O_A(NL^{-A}),
\]
which is just the original selector face after `Lambda=mu*log`.

This is the central adversarial certificate: the apparent q=1/q>R cancellation is mostly the coefficientwise algebra that deletes `s_R(y)>R`; it does not neutralize q=1 on the retained selector support.

## T06 — finite structural sanity check

A dependency-free Python sanity check (no project writes) used toy `R=5` and verified for every `y<=60`:

\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\mu(y)1_{s_R(y)\le R}.
\]

It also verified:

- for every tested `y` with `s_R(y)<=R`, the entire `q>R` correction sum is exactly zero;
- for squarefree tested `y` with `s_R(y)>R`, the q>R correction is exactly `-mu(y)`;
- toy fixed-target cells with `d>sqrt(N)`, `k>=2`, nonzero q=1 sign, and `s_R(y)<=R` are easy to exhibit, e.g. with `R=5`, `N=100`, `(d,k,y)=(11,3,67)`.

These are sanity checks only; no size conclusion is inferred.

## T07 — support, parity, residue, and d/k localization audit

Write the `q=1` survivor as `T_1=T_1^{+}+T_1^{-}` according as the additive share `y=N-dk` satisfies `s_R(y)<=R` or `s_R(y)>R`. Every correction-band term has `q|y`, `P^+(q)<=R`, and `rad(q)>R`; hence every such term necessarily lies in `s_R(y)>R`. Therefore:

\[
\boxed{T_{>R}\text{ has no term whatsoever on }s_R(y)\le R.}
\]

This is stronger than a parity invariant. Parity alone does **not** separate the families: supported q can be odd or even, and q=1 admits either parity for y. The decisive invariant is small-prime divisibility/radical support.

Residue-wise, a fixed correction `q` requires
\[
y=N-dk\equiv0\pmod q,
\qquad\text{equivalently }dk\equiv N\pmod q.
\]
The q=1 slice has no such congruence. A simultaneous congruence/sieve localization forcing `P^-(y)>R` (hence `s_R(y)=1`) eliminates **every** q>R correction at once.

Accordingly, for any bounded localization weight `W(d,k,y)` supported on `s_R(y)<=R`, one has the exact identity
\[
\sum_{q>R} c_R(q)
\sum_{dk+qm=N}W(d,k,qm)\mu(d)\mu(m)\log k=0,
\]
with or without the Type-II survivor condition. The same remains true after restricting `(d,k)` to an arbitrary finite or dyadic box. This gives a legal algebraic family of test localizations separating q=1 from the correction band. It does **not** imply that the localized q=1 sum is large.

A particularly transparent sublocalization is `P^-(y)>R`: then `s_R(y)=1`, so only q=1 is possible. Singleton shares such as a prime `y>R` are finite exact examples whenever the chosen `(d,k)` relation realizes them.

## T08 — fixed-k diagnostic: k=2 recreates the pointwise two-Möbius obstruction if q=1 is isolated

Inside the exact q=1 post-Type-I residual, the `k=2` slice is
\[
\boxed{
T_{1,k=2}(N)
=(\log2)
\sum_{D_1<d<N/2}\mu(d)\mu(N-2d).
}
\]
For even `N=2M`,
\[
\mu(N-2d)=\mu(2(M-d))
=-\mu(M-d)1_{M-d\text{ odd}},
\]
so
\[
\boxed{
T_{1,k=2}(2M)
=-(\log2)
\sum_{D_1<d<M}
\mu(d)\mu(M-d)1_{M-d\text{ odd}}.
}
\]

Thus any strategy that first isolates q=1 **and also** demands separate control of the fixed `k=2` box has recreated a parity-restricted fixed-target additive two-Möbius correlation, precisely the Route087/G238 warning. Current audited machinery does not provide the needed every-target power-log estimate.

However, the bare fixed-weight q-aggregate does not imply this k=2 estimate, because it is allowed to retain cancellation across k as well as across q. This distinction matters when formulating the weakest legitimate new theorem.

On the additional localization `s_R(N-2d)<=R` (for example the stronger condition that `(N-2d)/2` is R-rough when odd), the q>R correction band is identically absent even inside this hard k=2 geometry. Again this is a structural no-free-lunch certificate, not a lower bound.

## T09 — smooth q-Mellin localization and the atom at q=1

Let the supported q-measure of the Route118 residual be schematically
\[
\mathfrak m= T_1\,\delta_{1}
+\sum_{q\in\mathcal B_R} c_R(q)T_q\,\delta_q,
\qquad \mathcal B_R\subset(R,Q_A].
\]
There is a genuine support gap `(1,R]`.

A smooth multiplicative/Mellin partition is legal **only if the atom is carried explicitly**. In logarithmic coordinate `u=log q`, the Mellin transform is
\[
\widehat{\mathfrak m}(t)
=T_1+\sum_{q\in\mathcal B_R}c_R(q)T_qe^{-it\log q}.
\]
The q=1 atom contributes the constant term `T_1`; it does not acquire oscillation from Mellin frequency because `1^{-it}=1`.

Moreover the support gap makes q=1 *easier*, not harder, to isolate smoothly. Choose a smooth cutoff `w(q)` (equivalently smooth in `log q`) with
\[
w(1)=1,\qquad w(q)=0\quad(q\ge R).
\]
On the actual selector support this multiplier picks out **exactly q=1**, since `c_R(q)=0` for `2<=q<=R`. Its logarithmic derivatives can be as small as powers of `1/log R`, so this is not an irregular cutoff.

Consequences:

1. a theorem uniform under ordinary smooth q-Mellin localizers would automatically include a legal localizer isolating q=1;
2. therefore such a localized theorem is at least as hard as controlling the q=1 residual (and, if also k-localizable, the fixed-target k=2 two-Möbius slice);
3. restricting Mellin weights to the band `q>R` avoids q=1 but then cannot prove cancellation **between** q=1 and q>R;
4. a single broad weight that includes both the atom and the band is legal, but Mellin smoothness itself supplies no cancellation mechanism for the atom.

So “smooth q-Mellin localization” is bookkeeping, not a loophole around the atomic q=1 obstruction.

## T10 — weakest aggregate statement that genuinely allows q=1/q>R cancellation

Let
\[
\mathcal U_q(N):=
\sum_{\substack{dk+qm=N\\d/(d,q)>D_q}}
\mu(d)\mu(m)\log k.
\]
The weakest natural theorem matching Route118 is the **single fixed signed scalar aggregate**
\[
\boxed{
\mathcal U_1(N)+
\sum_{q\in\mathcal B_R}c_R(q)\mathcal U_q(N)
=o(N/L),
}
\]
with the exact Route118 coefficient vector and no promise of uniformity after q-localization. This statement genuinely permits cancellation between q=1 and the correction band and is strictly weaker than termwise q estimates.

A useful linear-algebra no-free-lunch criterion is the following. Suppose a proposed theorem is uniform for q-multipliers `w` in some class `\mathcal W`:
\[
\left|w(1)\mathcal U_1+
\sum_{q\in\mathcal B_R}w(q)c_R(q)\mathcal U_q\right|\le E_N.
\]
If the restrictions of `\mathcal W` to `{1}\cup\mathcal B_R` contain, or their linear span contains, the atom selector
\[
\delta_1(1)=1,\qquad\delta_1(q)=0\ (q\in\mathcal B_R),
\]
then the theorem immediately implies `|\mathcal U_1|\le O(E_N)`. Because of the gap `(1,R]`, standard smooth cutoff classes do contain such a multiplier. Hence any localization-stable q-theorem has secretly reintroduced the singleton q=1 problem.

To **genuinely** avoid this implication, the admissible q-weight information must be nonlocal enough that `delta_1` cannot be synthesized. The safest/minimal version is essentially one-dimensional: control only the actual fixed coefficient vector `c_R(q)` (or a class whose span provably does not isolate q=1), while retaining cancellation across k/d as well.

Finally, exact recombination shows what this aggregate really is. Before the small Type-I/high-q errors,
\[
\sum_qc_R(q)\mathcal U_q^{\rm full}(N)
=
\sum_{dk+y=N}\mu(d)\nu_R(y)\log k.
\]
Thus the q>R band mainly implements the selector zero on `s_R(y)>R`; it is not an independent source of cancellation on `s_R(y)<=R`. The fixed aggregate is legitimate and weaker than pointwise q control, but any argument advertising “q-averaging kills q=1” must remain genuinely global and cannot be stable under the natural q localizations above.

## T11 — adversarial verdict before final writeup

- Route118 algebra and Type-I deletion are not refuted.
- The optimistic interpretation that reciprocal-zeta/c_R cancellation can freely neutralize the q=1 Type-II slice is **structurally refuted on the retained selector support**.
- q>R corrections live only on selector-excluded additive shares `s_R(y)>R`; there they implement the exact convolution identity that cancels q=1 before truncation.
- On `s_R(y)<=R`, q=1 is exactly separated from q>R under arbitrary d/k boxes.
- Smooth q-Mellin localization cannot hide the atom; normal smooth cutoffs can isolate it because of the large support gap.
- The only aggregate theorem that avoids immediately implying q=1 control must be a genuinely nonlocal fixed-weight theorem, not an L1/L2-in-q, dyadic-q, or uniformly smooth-localized estimate.
- No claim that q=1 is large is made. Goldbach remains OPEN.

## T12 — final artifact validation before durable completion

Validated:

- `outputs/G247/` contains only `RESULT.md` and `TRACE.md`;
- `git status --short -- outputs/G247` reports only the owned untracked output directory;
- `RESULT.md` explicitly states Goldbach remains OPEN and makes no lower-bound claim for q=1;
- no Lean/lake command was run;
- no Git push was performed;
- no project file outside `outputs/G247/` was written by this child.

Frozen RESULT.md SHA-256:

`A96F7DD1148E511EA4E2890DA95126D96042B5A750C84C029EF17BF3060E4C69`

## T13 — stale spawn reconciliation and durable completion

The first `child-complete` attempt was blocked by stale spawn `spawn_c0d7fc8da05a4e88` in `RECONCILE_REQUIRED`.

Read-only inspection established:

- the persisted child prompt exactly matches the G247 instruction executed in this conversation;
- the durable logical session `s_ffdbf5a001eea06ca76ecd80` is already bound to `goldbach-g247-260830`;
- the spawn has `conversation_url=null` and `worker_id=null`;
- prior reconciliation evidence recorded the original bound spawn window as absent;
- the read-only `child-spawn-reconcile` explicitly warned not to open/send again.

The LWS registry state machine was inspected and explicitly permits `RECONCILE_REQUIRED -> COMPLETED`. The stale spawn was terminalized through that typed transition with metadata recording the bound logical session and `browser_replay_performed=false`. No browser window was opened, no prompt was replayed, and no send was performed.

The frozen RESULT hash was then accepted by LWS:

```text
child_task_id: goldbach-g247-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:A96F7DD1148E511EA4E2890DA95126D96042B5A750C84C029EF17BF3060E4C69
```

`RESULT.md` was not modified after hashing.
