# G732 TRACE — H4 matched long third-pole localized contour attack

Date: 2026-09-01
Durable child: `goldbach-g732-260831`
Logical session: `s_f8661777ccebcbd09db24248`

Hard constraints observed: fixed adversarial even `N`; no target averaging used as evidence; only `outputs/G732` written; no Lean/lake; no push; signs/localizers retained until explicitly spent.

## T00 — task/session setup

Read `tasks/G732.md`, SHA-256

`6330029d7cc8001a9d79cabe0b4a76f8a7913776ba61678381e8ee2c519d2956`.

The task asks for the label-preserving `r_g in {1,2}` long-`V` branch only, with moving `h,v,tau` localizers kept inside the contour/Mellin analysis; it explicitly forbids assigning a global `E/L` identity to one short block.

Read `00_RESEARCH_PROTOCOL.md`, SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Started a new Goal-mode logical session and bound

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g732-260831 --session-id s_f8661777ccebcbd09db24248
```

which succeeded.

## T01 — certified project inputs

Read Route357:

`synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md`, SHA-256

`830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`.

Key imported certified scale:

- `R=(log N)^(1/5)`;
- `rho=5/2`, `kappa=73/20`;
- `Q_N=e^{R^rho}R^2`;
- `T_{N,A}=Q_N Q_partial,A`;
- `R^{-kappa} log T_{N,A}->0`;
- at most one global primitive real near-one label `chi_*` in the synchronized family;
- Guo is used only to synchronize the zero/conductor family, not on the macroscopic physical H4 target.

Read current G709 RESULT for notation and the matched-pole candidate. Current disk SHA-256:

`7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

Before treating it as certification, checked its sidecar and read-only state: sidecar records the same hash and RESULT is read-only. However G716 records a genuine text/provenance defect in G709, so G709 is not used alone for the critical primitive-label deletion.

Read frozen hostile G716 RESULT, SHA-256

`c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`.

G716 independently proves the primitive-label version of the matched-pole deletion and the stability under imprimitive lift/descent. G732 therefore uses G716 as the certified source for:

- a nonprincipal mask cannot return to the matched `(chi_*,chi_*)` row;
- the surviving matched long wall is the localized double residue plus explicit long `v` sum;
- pole orders do not multiply across separate mask summands.

Also read G639, G660, G661 and G693 as structural background for the long/short split and sign/localizer guardrails. In particular:

- G639: global bare `E/L` does not justify a localized third residue;
- G660: exact auxiliary conductor product ledger;
- G661/Route332: finite short `v` transform is entire, so no third pole there;
- G693/Route361: exact `z=un` compression consumes the apparent independent `g_h^{-itau}` phase and natural shared-prime toggles do not reverse the sign.

## T02 — exact long matched object rederived

On squarefree physical support split

`u=hv`, `h=(u,rad C)`, `(v,C)=1`.

Write

`g_h=h t_h`, `t_h=(B,C/h)`, `a_h=B/t_h`, `c_h=C/(h t_h)`.

The physical signs satisfy exactly

`mu(hv)mu(g_h)=mu(v)mu(t_h)`.

Thus no `mu(h)` remains for later cancellation.

On the matched label-preserving row `xi=eta=chi_*`, the coherent condition is

`r_h^*=q_*/(q_*,c_h) in {1,2}`.

After the projector and long-`n` exceptional extractions, the remaining moving arithmetic coefficient is exactly `mu(v)chi_*(v)` times the literal `h,v,tau`-dependent physical density. I rechecked G709.33/G716.20 and kept the endpoint, `Gamma_{h,*}`, factor/ratio localizers, one-count structure and `tau` kernel inside the weight.

## T03 — repaired third Dirichlet factor

For the completed target-coprime long sequence,

`F_C(s)=sum_{(v,C)=1} mu(v)chi_*(v)v^{-s}`.

Prime-by-prime Euler algebra gives

`F_C(s)=G_C(s)/L(s,chi_*)`,

where

`G_C(s)=prod_{p|C}(1-chi_*(p)p^{-s})^{-1}`.

At the simple exceptional zero `beta_*`,

`Res_{s=beta_*} F_C(s)=G_C(beta_*)/L'(beta_*,chi_*)`.

This exposes a small repair to G709.34: G709 explicitly printed the target-coprime factor in 709.24 and said it is nonzero, but the subsequent schematic triple residue did not visibly carry `G_C(beta_*)`. `Gamma_{h,*}` is a different finite factor (the label-preserving primitive gcd mask), so the target-coprime factor must be restored explicitly unless deliberately absorbed into a newly defined multiplier.

For real `chi_*` and real `beta_* in (0,1)`, every local factor is positive:

- `chi(p)=0`: factor `1`;
- `chi(p)=1`: `(1-p^{-beta})^{-1}>0`;
- `chi(p)=-1`: `(1+p^{-beta})^{-1}>0`.

Therefore `G_C(beta_*)>0`; the target-coprime correction cannot kill the third pole.

## T04 — cancellation attempts

Retested the visible arithmetic mechanisms before asking for a contour theorem.

1. `mu(h)` is unavailable: it cancels algebraically in `mu(hv)mu(g_h)=mu(v)mu(t_h)`.
2. The natural `r=1/r=2` toggle gives the bare local factor `1-2^{-s-itau}`, nonzero at `s=beta_*` for every real `tau`.
3. The `g_h^{-itau}` phase is not independent after the affine exceptional density is restored (G693 exact compression).
4. Shared-prime `h/t_h` complement moves preserve, rather than reverse, the complete bare sign on the unit channel.
5. The repaired `G_C(beta_*)` is positive.

No exact cancellation of the matched third residue was found.

## T05 — Ford--Maynard--Tao primary Landau--Page source

Read directly:

`outputs/G699/sources/ford_maynard_tao_1511.04468.txt`, SHA-256

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Its Lemma 2.1 states the Landau--Page alternative for primitive characters of modulus at most `Q`: every zero is either at distance `>>1/log(Q(1+|t|))` from 1, or is the unique real quadratic exceptional character; if the exceptional character exists, its conductor satisfies

`q_Q >> log^2 Q / log_2^2 Q`.

This source is used positively in the scale/conductor comparisons below.

## T06 — physical outer length versus synchronized cutoff

From the H4 ledger used by G709/Route357,

`Bu <= q_orig <= Q_partial,A`

and

`log Q_partial,A=O_A((loglog N)^4)`.

Since `B>=1` and `v<=u`, any physical long dyadic block satisfies

`log V=O_A(ell^4)`, where `ell=loglog N`.

Route357 gives

`log T_{N,A}=R^(5/2)+O_A(ell^4)=(log N)^(1/2)+O_A(ell^4)`.

Hence

`log V/log T_{N,A} << ell^4/(log N)^(1/2) ->0`.

Also the synchronized inherited bad-zero depth is `R^{-kappa}=(log N)^(-73/100)`, so

`R^{-kappa} log V << ell^4/(log N)^(73/100)->0`.

This gives a quantitative version of the G639 localization warning: a contour confined to the global cutoff's ordinary Landau--Page width `eta~1/log T` yields only

`V^{-eta}=exp(-eta log V)=1-o(1)`.

It cannot pay a fixed `1/log N` factor even if every other analytic quantity is optimistically assumed to have only fixed-polylog growth.

## T07 — exceptional conductor lower bound

Apply the same FMT conductor lower bound at cutoff `Q=2T_{N,A}`. Since the synchronized `chi_*` lies inside this cutoff and its zero is much closer to 1 than `1/log Q`, it is the exceptional character in that Landau--Page window. Therefore

`q_* >> log^2 T / log_2^2 T`.

With `log T=(log N)^(1/2)+O_A(ell^4)`, this gives

`q_* >>_A (log N)/ell^2`

and hence

`log q_* >= (1-o(1))ell`.

This lower bound is used only as a scale comparison; no target averaging is involved.

## T08 — Tao--Teräväinen primary exceptional Möbius source

Read directly:

- `outputs/G290/sources/tt_2107.02158/intro.tex`, SHA-256 `6b40b1630b83df2287c1e357b0afca55931e05ada549e6bdf7ea055ecc19e03e`;
- `outputs/G290/sources/tt_2107.02158/orthogonality.tex`, SHA-256 `053e2eb33641db6b8a6c115af44413bc5a42acf999f90c048e1a631562cb38eb`;
- `outputs/G290/sources/tt_2107.02158/sieve.tex`, SHA-256 `c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`.

Primary facts checked:

1. Their `Q`-Siegel zero is a simple real zero with conductor `<Q` and `beta>1-c0/log Q`.
2. Their Möbius AP asymptotic prints the exceptional main explicitly with `1/L'(beta,chi)` and pseudopolynomial error on its ambient length scale.
3. Their local Siegel-zero argument proves `1/L'(beta,chi_Siegel) << 1`.

### New scalar consequence

Because Route357 has `R^{-kappa} log T->0`, for `Q=2T` the synchronized `beta_*` eventually lies inside the TT `Q`-Siegel strip. Thus the printed local argument gives

`1/L'(beta_*,chi_*) << 1`.

This removes one possible scalar blow-up but does not make the residue small.

### Rescaling attempt to the physical `V` variable

TT fixes `Q_M=exp((log M)^(1/10))` at ambient length `M`. To apply the progression asymptotic with `M~V`, it would require

`log q_* < (log V)^(1/10)`.

But `log V=O_A(ell^4)`, so the right side is `O_A(ell^(2/5))`, while FMT gives `log q_*>=(1-o(1))ell`. This is asymptotically impossible.

Keeping the ambient scale at the original `N` also fails as a local theorem: the printed error is an ambient-`N` error, vastly larger than a `V<=exp(O(ell^4))` packet.

Conclusion: TT supplies the useful derivative bound, but not the physical third-contour asymptotic.

## T09 — KMT primary source audit

Read directly:

- `outputs/G610/sources/kmt_linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`;
- `outputs/G610/sources/kmt_intro.tex`, SHA-256 `b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce`;
- `outputs/G699/sources/kmt_mainthms.tex` (same preserved KMT source family).

Checks:

- KMT explicitly discusses narrow zero-free regions and pointwise `L'/L` costs in its Linnik/Rodosskii argument.
- Its clean Möbius short-AP statement is a mean square integrated over interval starts. It is not a theorem for one fixed H4 physical packet.
- Using that mean square as fixed-target evidence would violate G732's fixed-adversarial-target protocol.

No KMT theorem read here performs the needed fixed `h,v,tau` third contour.

## T10 — MSTT all-intervals direct Möbius-character theorem

Read directly:

`outputs/G290/sources/mstt1_2204.03754/All_intervals_arXiv-v4.tex`, SHA-256

`28146a209432bfa745c19da60d42123424d7711d6c5b068f4381719c7a3b7f30`.

Lemma `le:nitcancel` part (ii) states, for fixed `alpha>0`, arbitrary fixed `A`, `r<=X`, and character modulus `q<=log^A X`, an arbitrary-log bound for

`sum_{ell in I} mu(r ell) chi(ell) / ell^(1/2+it)`

uniformly over intervals `I subset [X^alpha,2X^alpha]`.

This is a strong direct source match to the arithmetic coefficient but not to the H4 scales. To make the interval length comparable to `V`, one must rescale `X^alpha~V` with fixed `alpha`; the modulus condition becomes `q_* <= (log V)^{O_A(1)}`. Yet FMT gives

`q_* >> (log N)/ell^2`,

while every fixed power of `log V` is at most a fixed power of `ell`. Thus the source range fails asymptotically.

Keeping `X=N` makes the theorem interval power-sized, outside the subpower physical `V` branch.

## T11 — exact theorem-design contour criterion

I then separated what is elementary Mellin algebra from what still needs a theorem.

For one literal smooth physical `v` weight `J(v)` supported on `v~V`, repeated integration by parts gives the usual fixed-polylog Mellin decay. If a future theorem supplies a contour left of `beta_*` by `eta>0`, crossing no other poles and satisfying a fixed-polylog bound for

`G_C(s)/L(s,chi_*)`

through the physical height range, then Mellin inversion yields

`sum_(v,C)=1 mu(v)chi_*(v)J(v)`

`= [G_C(beta_*)/L'(beta_*,chi_*)] integral J(v)v^(beta_*-1)dv`

`+ O(V^(beta_*) L^B exp(-eta log V))`.

Therefore a requested `L^{-A}` gain requires

`eta log V >= (A+B+O(1)) ell`.

If a future result reaches the ordinary actual-conductor Landau--Page width

`eta~1/log(q_*H)`

with physical height `H=L^{O_A(1)}`, the numerical gate is

`log V >>_A ell log(q_*H)`.

Since `log V=O_A(ell^4)`, standard-width contour architecture can only possibly cover

`log(q_*H)=O_A(ell^3)`.

Thus there is a new theorem-design split:

- low actual conductor `log q_* <= O_A(ell^3)` plus sufficiently long `V`: contour extraction is numerically feasible but not source-certified here;
- high actual conductor `log q_* >>_A ell^3`: even an ideal fixed-polylog reciprocal bound on an ordinary Landau--Page-width contour cannot pay the requested fixed logarithm at maximal physical `V`.

This criterion is elementary once the analytic contour hypotheses are granted. It is not promoted to an estimate because no primary theorem read here supplies those hypotheses uniformly with the literal H4 localizer.

## T12 — diagnostic

Created `outputs/G732/check_g732.py`.

Initial run exposed one purely diagnostic finite-threshold mistake: at sample `ell=200`, the assertion that the asymptotic fixed-`A` inequality had already become true failed for `A=10`. This did not affect the mathematical statement (“for every fixed A, eventually”). I repaired the sample to `ell=1000` and reran.

Final checker SHA-256:

`c13e3f9466ab1b9d73d5f6e33e080d7a907fd23c7cc637d3af19df6c839667c5`.

Final output ends with

`G732 CHECK PASS`.

The checker verifies:

- `rho/5=1/2`;
- `kappa/5=73/100`;
- `(kappa-rho)/5=23/100`;
- global-window products `ell^4/L^(1/2)` and `ell^4/L^(73/100)` tend to zero;
- FMT lower `log q_*` dominates the TT rescaled cap `ell^(2/5)`;
- `q_*` eventually dominates every fixed `(log V)^A` at maximal physical `V`;
- real target-coprime Euler factors are positive.

Finite computation is diagnostic only.

## T13 — RESULT drafted

Wrote self-contained `outputs/G732/RESULT.md` with classification:

**PARTIAL STRUCTURAL PROGRESS + SOURCE-CERTIFIED NO-GO FOR A UNIFORM THIRD-CONTOUR EXTRACTION.**

Main new reusable points:

1. corrected third residue contains `G_C(beta_*)`;
2. `G_C(beta_*)>0`;
3. `1/L'(beta_*,chi_*)<<1` by the TT primary local Siegel-zero argument applied at synchronized cutoff;
4. global synchronized cutoff width gives no logarithmic Mellin decay at physical `V`;
5. TT and MSTT direct Möbius source ranges do not rescale to the synchronized exceptional conductor;
6. actual-conductor contour feasibility requires rowwise `log V >>_A ell log(q_*H)`, with candidate ceiling `log q_*=O_A(ell^3)`.

No H4 or Goldbach closure is claimed.

## T14 — freeze / hash / validation

Final text-integrity validation passed after repairing three write-transport escape artifacts in RESULT (`\\text` once and `\\to` twice). The final validation found no invalid UTF-8, NUL/backspace/tab/form-feed/CR control characters, replacement characters, trailing whitespace, or unbalanced `\\[` / `\\]` display delimiters.

The final diagnostic rerun ended with `G732 CHECK PASS`.

Scoped pre-freeze status showed only the task-owned untracked directory

`?? outputs/G732/`

and the exact ordinary files at that point were `check_g732.py`, `RESULT.md`, and `TRACE.md`. No shared project file was modified by this child.

Local Shell secret scan over `outputs/G732/**` returned zero findings.

`RESULT.md` was then frozen read-only. Its final SHA-256 is

`21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`.

`RESULT.sha256` records exactly

`21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258  RESULT.md`.

RESULT is not modified after this checkpoint. Durable completion and post-completion scope/secret verification follow without changing RESULT.

## T15 — durable completion

Ran

`python -m lws child-complete goldbach-g732-260831 --completion-ref sha256:21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258 --json`.

LWS returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, and the identical completion reference `sha256:21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`.

No Lean/lake command was run. No push, reset, rebase, clean, commit, or shared-source mutation was performed.
