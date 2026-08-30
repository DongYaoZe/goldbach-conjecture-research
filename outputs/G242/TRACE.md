# G242 TRACE — hostile audit of G238 / Route117 transformed Type-I elimination

Date: 2026-08-30
Durable child task: `goldbach-g242-260830`
Durable logical session: `s_8a8e3116978bfabe5b5386b1`
Active run: `r_1e567d888df2c2c26b3f8338`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write boundary: **only `outputs/G242/`**.

## T00 — session / Goal mode / binding

Started a new Local Shell MCP durable logical session, created a Goal-mode plan, and bound it from the LWS repository using

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g242-260830 --session-id s_8a8e3116978bfabe5b5386b1
```

Binding returned:

```text
goldbach-g242-260830 session=s_8a8e3116978bfabe5b5386b1
```

No Lean/lake command was used. No push was performed.

## T01 — governing/project sources read independently

Read in full or directly inspected the relevant sections of:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G242.md`
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `outputs/G232/RESULT.md`, `outputs/G232/TRACE.md`
- `outputs/G238/RESULT.md`, `outputs/G238/TRACE.md`
- `literature/murty_vatwani_chowla.pdf`, especially Proposition 3 (also checked against G238's extracted text `outputs/G238/sources/murty_vatwani_chowla.txt`)

Recorded SHA-256 values:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
2ED6ABAD9167E210FF4E6E895D6924B9DD7E1C9FBBF9C8D2DD7780DCFE0E2AB3  tasks/G242.md
FD13A3E30755E0222C2B477323A76A60B358BCEDA04FF275AE018334FA1E85EA  synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md
7872FAB693FEBAEB4F89EA19CC93F368F891809EFB51A62962FBE9E39A63C8FB  synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md
E1B9C7132716C1384A533B4C1BF85257AA8B45346AC0750E92A381250C13326E  outputs/G232/RESULT.md
24A3D7AAD35EE97132E1902773629F7660E4ABF829135C95ECBDA2E32F565418  outputs/G238/RESULT.md
E3A88B49245C69AC401E46A0DAA0ABC69994D343769D51E1AAB0B36465435A02  outputs/G238/TRACE.md
8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E  literature/murty_vatwani_chowla.pdf
```

## T02 — primary theorem audit: Murty–Vatwani Proposition 3

The cached paper states a maximal Bombieri–Vinogradov theorem for Möbius: for every fixed exponent `K>0` there is `B=B(K)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a(q)}\mu(n)\right|
\ll_K x(\log x)^{-K}.
\]

Important for G242: the theorem maximizes over all residue classes, not only primitive ones, and already includes the maximal endpoint. Therefore interval sums in a selected class cost at most twice the theorem's maximal prefix quantity.

## T03 — reduction (1): reassembly and endpoints

Re-derived `R(N)=sum_{x+y=N,y>R} F_Q(x)mu(y)` directly by setting `x=ab`. No hidden `b` range is needed because `a>Q` and `x<N` automatically give `b<N/Q`; the `b=1` term is zero.

For endpoints, used

\[
|F_Q(x)|\le \tfrac12\tau(x)\log x.
\]

The lower strip `x<=N/L^C` is `O(NL^{2-C})`. On the upper strip of length `Y=N/L^C`, differencing the standard divisor summatory formula gives `O(YL+sqrt(N))` for `sum tau`, hence `O(YL^2+sqrt(N)L)` for `sum |F_Q|`. Thus `C=A+4` safely gives `O_A(NL^{-A})`.

## T04 — reduction (2): exact square-divisor identity and tail

Checked the identity

\[
\mu(n)=\sum_{d^2|n}\mu(d)\lambda(n/d^2)
\]
prime-power by prime-power and with an independent finite Python sanity check for all `n<=500`.

The absolute tail is

\[
\sum_{d>D}\sum_b(\log b)\#\{m:bd^2m<N-R\}
\ll NL^2\sum_{d>D}d^{-2}
\ll NL^2/D.
\]

All inherited constraints (`d^2m>Q`, central product cutoffs, positivity) were deliberately discarded for the upper bound, so there is no hidden `b/a` issue. `D=L^{A+3}` yields one spare logarithm.

The same finite check also verified for every `2<=a<=500` the proper-divisor identity

\[
\mu(a)=-\sum_{dm=a,m>=2}\mu(d).
\]

## T05 — exact endpoints in the transformed proper-divisor expansion

Starting from

\[
\mathcal R(N)=-\sum_{b>=2}(\log b)\sum_d\mu(d)
\sum_{m>=2,dm>Q,bdm<N-R}\mu(N-bdm),
\]
put `q=bd`. The exact integer endpoints are

```text
M0(d) = max(2, floor(Q/d)+1)
M1(q) = ceil((N-R)/q)-1
```

when `M0<=M1`. Under `n=N-qm` this is a finite interval in the single residue class `N mod q`, with `n>R`. Hence the interval sum is bounded by `2E_N(q)`. Centralizing `qm` only tightens the same interval.

## T06 — hostile `tau(q)` audit, including small/large q and the `+1`

For the deleted sector `q=bd<=Q_*`, factorization multiplicity is at most `tau(q)` and `log b<=L`, so

\[
|T|\le2L\sum_{q<=Q_*}\tau(q)E_N(q).
\]

Used the standard second moments

\[
\sum_{q<=X}\tau(q)^2\ll X\log^3(2X),\qquad
\sum_{q<=X}\tau(q)^2/q\ll\log^4(2X).
\]

A direct derivation is available from the Dirichlet series `zeta(s)^4/zeta(2s)` together with the ordinary `d_4` summatory bound; harmonic partial summation gives the second estimate.

For final exponent `A`, selected

```text
J = A+6
K = 2A+8
Q_* = sqrt(N) / L^{B_MV(K)}.
```

On `tau(q)<=L^J`, maximal Möbius–BV gives after the outer `2L` a bound `O(NL^{-A-1})`.

On `tau(q)>L^J`, used the exact trivial counting bound

\[
E_N(q)\le N/q+1.
\]

The `N/q` term contributes `O(NL^{5-J})=O(NL^{-A-1})`; the `+1` term contributes `O(Q_*L^{4-J})=O(Q_*L^{-A-2})`. Thus no endpoint of the modulus range is omitted. `q=1` is harmless and in fact has no `bd=q` representation with `b>=2`; moduli near `Q_*` are covered by the same trivial bound and divisor second moment.

Conclusion:

\[
T_{bd<=Q_*}=O_A(NL^{-A-1}).
\]

This confirms the actual transformed Type-I deletion and even leaves one spare logarithm for the singular-series factor.

## T07 — first failure: “balanced square-root Type-II only” does not follow

After deletion, the exact constraints are

```text
b >= 2, d >= 1, m >= 2,
dm > Q,
bd > Q_*,
bdm < N-R,
```

plus, if centralization is retained,

```text
N/L^C < bdm < N-N/L^C.
```

These imply only

```text
m < N/Q_* = sqrt(N) L^{B_*}.
```

They do **not** imply `m` is at least square-root/polylog, and they do **not** imply `bd` is at most square-root/polylog. The inequalities themselves allow, for sufficiently large `N`, central tuples with `m=2` and `bd` a fixed positive proportion of `N`; `dm>Q` is then easily satisfied by taking `d` large. Hence the claimed “balanced square-root-scale Type-II core” is not the exact survivor geometry.

The finite Python sanity check likewise exhibited tuples satisfying the formal post-BV inequalities with `m=2` and `bd` tens of thousands of times `sqrt(N)` (using a toy numerical `R` only as a geometry check). The proof-level refutation is the algebraic inequality analysis above, not the finite experiment.

Therefore the first failing assertion in G238/Route117 is the inference immediately after the valid BV deletion, not any preceding exact transformation.

## T08 — corrected theorem

The strongest justified transformed statement is

\[
\mathcal R(N)=
-\sum_{b,d,m:\ dm>Q,\ bd>Q_*,\ bdm<N-R}
(\log b)\mu(d)\mu(N-bdm)
+O_A(NL^{-A-1}),
\]
with `b,m>=2`, `d>=1`, and `Q_*=sqrt(N)L^{-B_MV(2A+8)}`. Endpoint centralization may be intersected with this sector at an additional `O_A(NL^{-A})` cost.

This is a rigorous one-sided transformed Type-I elimination. The remaining sector is still a two-sign affine-correlation problem, and it includes highly unbalanced large-modulus/tiny-quotient slices.

## T09 — classification

- reductions (1) and (2): certified;
- weighted Möbius–BV deletion in reduction (3): certified with explicit loss ledger;
- “all survivors are balanced square-root Type-II”: refuted;
- Goldbach: open.

## T10 — final artifact verification

Verified that the owned directory contains only `RESULT.md` and `TRACE.md`; the transient read-only Chrome-history probe used during stale-spawn reconciliation was removed during final cleanup. `git status --short -- outputs/G242` reported only the untracked owned directory. No Lean/lake command was run and no push was performed.

Final RESULT.md SHA-256:

`04723DD62C8441A4379B9A94832695D4D789C9D2FFA7F757A0F89DA9F55AD251`

## T11 — stale child-spawn reconciliation and durable completion

The first `child-complete` call was blocked by stale spawn `spawn_ef924bb043564f6f`, originally `WINDOW_BOUND`. Read-only `child-spawn-reconcile` moved it to `RECONCILE_REQUIRED` with the instruction not to replay. Read-only UI Automation showed the original HWND was gone/recycled and the only visible Chrome window belonged to another Goldbach child; `probe-uia` also confirmed G242 had no current browser worker.

The exact persisted `child-prompt` was then re-read and matched the active G242 instruction being executed in this conversation, while the durable logical session `s_8a8e3116978bfabe5b5386b1` was already bound. Following the adjacent project reconciliation pattern and the registry's explicit `RECONCILE_REQUIRED -> COMPLETED` transition, the stale spawn was retired with metadata recording: exact active prompt, bound logical session, original HWND absent/recycled, no current browser worker, and **no browser replay performed**. No page was opened, navigated, focused, or sent to during this reconciliation.

The final LWS command

```text
python -m lws child-complete goldbach-g242-260830 --completion-ref sha256:04723DD62C8441A4379B9A94832695D4D789C9D2FFA7F757A0F89DA9F55AD251 --json
```

succeeded with persisted state:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `completion_ref = sha256:04723DD62C8441A4379B9A94832695D4D789C9D2FFA7F757A0F89DA9F55AD251`.
