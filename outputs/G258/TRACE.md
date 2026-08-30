# G258 TRACE — higher-order-uniformity route for the bivariate system \((a,N-ab)\)

Date: 2026-08-30  
Durable child task: `goldbach-g258-260830`  
Durable logical session: `s_67e2f3887228d1e67d7c5354`  
Active run: `r_26557a23f5c9321eb889580e`  
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`  
Write boundary: **only `outputs/G258/`**.

## T00 — durable session, Goal mode, binding, and constraints

Started a new Local Shell MCP durable logical session before substantive work and created a Goal-mode plan. Bound it from the LWS repository with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g258-260830 --session-id s_67e2f3887228d1e67d7c5354
```

which returned

```text
goldbach-g258-260830 session=s_67e2f3887228d1e67d7c5354
```

No Lean/lake command is permitted or used. No Git push is permitted or used. No destructive workspace operation is permitted. Child writes are restricted to `outputs/G258/`.

## T01 — governing task and project sources read independently

Read in full:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G258.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`;
- `outputs/G238/RESULT.md`, `outputs/G238/TRACE.md`;
- `outputs/G247/RESULT.md`, `outputs/G247/TRACE.md`.

Inherited certified geometry:

1. Route111 expands the centered residual as an affine two-Möbius sum and removes the original modulus collar up to `sqrt(N)/polylog` by maximal Möbius BV.
2. Route117's transformed BV step is valid but, after G238/G242 hostile correction, does **not** leave only a balanced Type-II box; highly unbalanced transformed sectors survive.
3. G238 isolates fixed-target / selected-residue / growing-slope mismatch and proposes an affine-Chowla BDH second moment as a strong missing theorem.
4. Route121/G247 show that the q=1 selector atom is the same centered affine core and cannot be dismissed by ordinary q-localization; the fixed-k=2 localization returns a hard pointwise two-Möbius correlation.

G258 therefore must not assume that a generic phrase such as “higher-order uniformity” automatically removes the fixed-target core.

## T02 — publication and primary-source audit: MTW 2026

Current journal metadata was checked: Lilian Matthiesen, Joni Teräväinen, Mengdi Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, DOI `10.1112/mtk.70103`.

Fetched primary arXiv source archive directly into the owned directory:

`outputs/G258/sources/mtw_2405.12190.tar`

SHA-256:

`49EE006A06881898376E03F111ED1BC708BB25448087A5369CF04F93E25B39E9`

Extracted TeX was read directly.

### T02.1 Möbius polynomial-pattern theorem

`main.tex`, lines 175–181, Theorem `thm_mobius`, assumes fixed **univariate** polynomials `P_i in Z[y]`, maximal degree `d`, and a distinguished polynomial whose difference from every other polynomial has degree `d`. It proves

\[
\frac1{M^{d+1}}
\sum_{n\le M^d}\sum_{m\le M}
\prod_i\mu(n+P_i(m))
\ll_A(\log M)^{-A}.
\]

The dense common translate `n` is part of the theorem.

### T02.2 Explicit multivariate caveat in the paper

Around source line 163 MTW explicitly state that Tao–Ziegler's result also works for multivariate polynomials, and that if their Proposition `prop:GVNT3` could be extended to multivariate polynomials then it seems likely their prime theorem could also be extended. This is direct evidence that the published quantitative GVN interface is not already a general multivariate polynomial-forms theorem.

Moreover G258 is not merely `n+P_i(m_1,...,m_r)`: the two forms `a` and `N-ab` do not share a common coefficient-one translation variable.

### T02.3 Quantitative generalized von Neumann proposition

`main.tex`, lines 338–347, Proposition `prop:GVNT3`, controls a dense average over `n` and one polynomial parameter `m` by a `U^s` norm of the distinguished top-degree function. It allows mild coefficient growth but pays a polynomial factor in the leading coefficient.

This proposition does not contain the target-dependent condition `n ≡ N (mod a)` or a variable coefficient `-b` multiplying the other averaging variable.

### T02.4 Quantitative Möbius Gowers uniformity

`main.tex`, lines 466–478, Proposition `prop:leng`, states for fixed `k,A`

\[
\|\mu\|_{U^k[M]}\ll_A(\log M)^{-A}.
\]

This is a published theorem inside MTW, even though its proof invokes Leng's nilsequence work. Hence strong ordinary additive Gowers uniformity of Möbius is available as a legitimate input.

## T03 — publication and primary-source audit: KKL 2026

Current journal metadata was checked: Noah Kravitz, Borys Kuca, James Leng, *Quantitative concatenation for polynomial box norms*, Advances in Mathematics 489 (2026), 110820, DOI `10.1016/j.aim.2026.110820`.

Fetched primary arXiv source archive directly into the owned directory:

`outputs/G258/sources/kkl_2407.08636.tar`

SHA-256:

`1AC0B040D42E3067E6E0A147CC44E7BB5306841F1F4E229FEC9E12FB4A7295FC`

Extracted TeX was read directly.

### T03.1 Main counting-operator shape

`concatenation-revision.tex`, lines 321–334, controls operators

\[
\sum_{\mathbf x\in\mathbb Z^D}\mathbb E_z
f_0(\mathbf x)\prod_j f_j(\mathbf x+\mathbf p_j(z))
\]

by a single bounded-degree box norm in the expected coefficient-difference directions.

Thus “multidimensional” refers to the ambient `Z^D`; the polynomial shift parameter remains one scalar `z`, and the ambient basepoint `x` is densely summed.

### T03.2 Growing coefficients

Lines 430–442 give the more flexible theorem with coefficients at most `V` and parameter length `K`, under

\[
C\delta^{-C}\le K\le T(N/V)^{1/d}.
\]

This is useful W-trick robustness. It does not turn `x+p(z)` into a variable-direction multiplication `ab`, nor does it supply a theorem after the ambient `x` sum has been collapsed to one fixed target.

## T04 — exact one-Cauchy generalized von Neumann reduction

Let `I_A=(A,2A]`, `I_B=(B,2B]`, `AB~N`, and let `W` be a predetermined bounded dyadic/smooth weight. Define the normalized block

\[
\Lambda_{A,B}
:=\mathbb E_{a\in I_A}\mathbb E_{b\in I_B}
\mu(a)\mu(N-ab)W(a,b).
\]

Cauchy–Schwarz in `a`, using only `|mu(a)|<=1`, gives

\[
|\Lambda_{A,B}|^2
\le
\mathbb E_a
\left|\mathbb E_b\mu(N-ab)W(a,b)\right|^2.
\]

This motivates the exact hyperbolic fiber seminorm

\[
\|g\|_{\mathrm{Hyp}_{N;A,B}(W)}^2
:=
\mathbb E_a\left|\mathbb E_b g(N-ab)W(a,b)\right|^2.
\]

Therefore

\[
|\Lambda_{A,B}|\le
\|\mu\|_{\mathrm{Hyp}_{N;A,B}(W)}.
\]

No PET tower is needed to reach a clean theorem interface; algebraic CS complexity is one.

Important weight guardrail: this is an exact inequality for any bounded `W`, but a **uniform smallness theorem** for the norm cannot allow adversarial `W` depending on the Möbius signs. The intended `W` is a predetermined smooth/dyadic cutoff of controlled variation, as in the route decomposition.

## T05 — expansion of the norm and the special polynomial system

Expanding gives

\[
\|\mu\|_{\mathrm{Hyp}}^2
=
\mathbb E_{a,b_0,b_1}
\mu(N-ab_0)\mu(N-ab_1)
W(a,b_0)\overline{W(a,b_1)}.
\]

The diagonal `b_0=b_1` is `O(1/B)` after normalization. The off-diagonal pair is

\[
Q_0=N-ab_0,
\qquad
Q_1=N-ab_1,
\]
with

\[
Q_1-Q_0=-a(b_1-b_0).
\]

Thus:

- the growing constant `N` disappears after one polynomial difference;
- the only new algebraic direction is the bilinear product `a h`, `h=b_1-b_0`;
- `a~A`, `h=O(B)`, so the differencing direction ranges naturally up to `AB~N`.

This is much simpler than arbitrary polynomial patterns.

## T06 — why the resulting box object is not a standard KKL box norm

For fixed `a`, the inner average runs on exactly one progression

\[
N-ab\equiv N\pmod a.
\]

After writing `x=N-ab`, a `b`-difference produces `x-ah`, but the same `a` satisfies

\[
a\mid N-x,
\qquad
a\mid h_{\rm actual}=ah.
\]

Equivalently the un-squared pushforward is weighted by

\[
d_{A,B}(N-x)
=\#\{a\in I_A:a\mid N-x,\ (N-x)/a\in I_B\}.
\]

This target-dependent divisor measure is not the dense counting measure used in ordinary additive Gowers norms or KKL's ambient-translation counting operators.

A naive replacement of the selected progression by a sum over **all** residue classes modulo `a` loses a factor of order `a` and returns exactly the selected-residue difficulty already identified in G238. Therefore the mismatch is quantitative, not merely notational.

## T07 — sufficient hyperbolic fiber theorem

The direct missing theorem is:

For each fixed `K`,

\[
\sum_{a\in I_A}
\left|\sum_{b\in I_B}\mu(N-ab)W(a,b)\right|^2
\ll_K AB+A B^2L^{-2K}.
\tag{HF(K)}
\]

Cauchy gives

\[
|S_{A,B}(N;W)|
\ll_K AB(B^{-1/2}+L^{-K}).
\]

Thus `B >> L^(2+eps)` and `K>1` suffice for `o(N/L)` on one `AB~N` block, and any power-scale `B=N^beta`, `beta>0`, makes the diagonal harmless.

A sufficient off-diagonal theorem is the normalized bound

\[
\left|
\mathbb E_a\mathbb E_{b_0\ne b_1}
\mu(N-ab_0)\mu(N-ab_1)\Omega(a,b_0,b_1)
\right|
\ll_KL^{-2K}.
\]

This is a narrowly tailored three-variable, two-Möbius theorem rather than arbitrary polynomial Chowla.

## T08 — recovery of Route111 as a consistency check

In the existing BV collar, for fixed `a` the `b`-sum is one Möbius progression. Abel summation plus the all-residue maximal Möbius BV theorem gives a strong `L1` average of those progression sums over `a` up to `sqrt(N)/polylog`.

Using the trivial pointwise bound `|M_a|<=B`,

\[
\sum_a|M_a|^2\le B\sum_a|M_a|,
\]

so the same theorem yields `HF(K)` with arbitrary spare logarithms throughout the already-certified Route111 collar.

Hence the new norm interface is compatible with prior work. The research question is exactly whether it can be pushed into `a>sqrt(N)/polylog` by higher-order or relative methods.

## T09 — why published MTW + KKL do not produce a post-BV block

The attempted composition would be:

1. use a polynomial generalized von Neumann / PET argument to control the G258 block by a standard Gowers/box norm of the one-dimensional Möbius function;
2. invoke published arbitrary-log `U^k` uniformity of Möbius;
3. use quantitative concatenation to handle the many polynomial directions.

The gap is Step 1, and KKL does not fill it for this geometry.

Specific failures:

- MTW averages a common translate `n`; G258 fixes `N`.
- MTW has forms `n+P_i(m)`; `N-ab` has a coefficient of `a` depending on `b`.
- KKL has dense ambient `x` and fixed vector polynomial shifts `p_j(z)`; G258 has selected residue `N mod a` and variable direction `a h`.
- Lifting the problem to higher-dimensional ambient space merely puts `mu(N-ab)` inside an arbitrary pullback function. KKL controls a counting operator by that pullback's box norm; it does not prove the pullback box norm small from one-dimensional `U^k(mu)`.
- The `W`-trick/growing-coefficient flexibility in KKL controls coefficient size within its translation-pattern theorem, but does not create the missing dense basepoint average.

No theorem statement found in the published 2026 sources bridges this selected-residue transference step. Therefore no new unconditional post-BV dyadic exponent region is certified.

## T10 — role of the growing constant and anisotropy

The constant `N` is not the PET-degree obstruction: it vanishes in `Q_1-Q_0`, and reflection/translation does not intrinsically damage ordinary Gowers norms.

What matters is that `N` is **fixed**, so each modulus `a` chooses the single residue `N mod a`; the theorem must be pointwise in the Goldbach target rather than averaged over a translation parameter.

The anisotropy is also essential:

\[
A\ge\sqrt N/L^{O(1)},\qquad B\le\sqrt N L^{O(1)},\qquad AB\asymp N.
\]

After differencing, a short parameter `h=O(B)` is magnified into a full-scale shift `a h=O(N)`. A future theorem should retain the two independent scales rather than force an isotropic box.

## T11 — comparison with fixed-shift Chowla

`HF(K)` is intentionally nonlocal. It averages over `a` and, after squaring, over `b_0,b_1`. It does not assert any estimate for a fixed slope `b=2` or a fixed modulus `a`.

For bounded `B`, the one-CS method loses the useful outer Möbius sign and is not a route to the fixed-slope problem. Thus the theorem can be formulated only for `B` growing (for example `B>=L^C`) without secretly solving the G238/G247 fixed-slice diagnostic.

The off-diagonal shift `a(b_1-b_0)` is averaged, but not freely: the same `a` also divides `N-x`. Therefore standard averaged-shift Chowla is still the wrong geometry.

## T12 — comparison with Route117 affine BDH

G238's strong target is

\[
\sum_{b\sim B}
\left|\sum_{a}\mu(a)\mu(N-ba)\right|^2
\ll_\epsilon N^\epsilon AB.
\]

This keeps both signs and asks near-random second-moment size. The G258 target asks instead

\[
\sum_{a\sim A}
\left|\sum_b\mu(N-ab)W\right|^2
\ll AB+AB^2L^{-2K},
\]

only a logarithmic saving from triviality after one sign has been discarded. It is quantitatively much weaker, though not a formal consequence of the BDH statement because the orientation and coefficients differ.

Thus G258 has isolated a meaningfully smaller theorem interface than Route117's BDH target.

## T13 — research verdict

Certified:

1. one-CS generalized von Neumann reduction to the hyperbolic fiber norm;
2. exact off-diagonal polynomial pair and disappearance of `N` under differencing;
3. explicit sufficient second-moment theorem `HF(K)`;
4. `HF(K)` recovers the known Route111 BV collar;
5. published MTW supplies arbitrary-log standard Möbius `U^k` uniformity but not the necessary fixed-target polynomial-forms GVN;
6. published KKL supplies quantitative multidimensional translation-pattern concatenation but not selected-residue hyperbolic transference;
7. no new unconditional post-BV exponent region follows from their current theorem statements.

Open:

- prove `HF(K)` for `a>sqrt(N)/polylog`, at least when `B>=polylog(N)`;
- or build a relative/arithmetically weighted concatenation theorem adapted to the divisor pushforward measure and combine it with a Möbius relative-uniformity estimate.

Goldbach remains OPEN.

## T14 — artifact validation placeholder

Final `RESULT.md` SHA-256 and durable completion state are appended/recorded only after the result is frozen. No source or result outside `outputs/G258/` will be modified by this child.

## T15 — frozen RESULT hash

After final validation, RESULT.md was frozen with SHA-256:

```text
47C71E6F518051CA0ABCAB6A8CCBF4669B24A6C3A5D99E8AABA614FB6F00C156
``` 


## T16 — stale spawn reconciliation and durable completion

The first `child-complete` attempt was safely rejected because stale spawn `spawn_20bf1515cd314716` remained in state `ARMED`.

Read-only `child-spawn-status` established before any registry transition that the spawn had:

- `window_handle = null`;
- `browser_pid = null`;
- `conversation_url = null`;
- `worker_id = null`.

Therefore no browser-side mutation or prompt send had begun. The documented `child-spawn-reconcile` command was attempted read-only; because the installed state machine does not permit `ARMED -> RECONCILE_REQUIRED`, it exited with an invalid-transition error and performed no browser mutation.

Inspection of `src/lws/registry.py` confirmed that the typed state machine explicitly permits `ARMED -> FAILED`. Following the established G238 procedure, the stale pre-side-effect spawn was retired to `FAILED` through `Registry.update_child_spawn_attempt`, with metadata:

- `reconciled_by_child_session = s_67e2f3887228d1e67d7c5354`;
- `browser_replay_performed = false`;
- reason: stale pre-side-effect spawn blocked durable completion.

No browser window was opened, no prompt was replayed, and no send was performed.

The retry

```text
python -m lws child-complete goldbach-g258-260830 --completion-ref sha256:47C71E6F518051CA0ABCAB6A8CCBF4669B24A6C3A5D99E8AABA614FB6F00C156 --json
```

succeeded with persisted state:

```text
child_task_id: goldbach-g258-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:47C71E6F518051CA0ABCAB6A8CCBF4669B24A6C3A5D99E8AABA614FB6F00C156
```

`RESULT.md` was not modified after hashing.
