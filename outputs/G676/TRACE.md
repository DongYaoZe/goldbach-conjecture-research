# G676 TRACE — H4 auxiliary-conductor bridge audit

Date: 2026-08-31

## 0. Session / protocol / write fence

- Task packet: `tasks/G676.md`.
- Durable child: `goldbach-g676-260831`.
- Logical session: `s_45b1f9a3a8452152845a71f0`.
- Bound by:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g676-260831 --session-id s_45b1f9a3a8452152845a71f0`.
- Goal plan id: `34e90707cdd1431487ca46721261c4e1`.
- Project writes restricted to `outputs/G676/`.
- No Lean/lake invocation.
- No push/reset/rebase/clean.
- Fixed adversarial Goldbach target throughout; no target averaging used as a proof step.

## 1. Assigned question

Route317 had already computed the exact auxiliary mask conductor ledger

\[
D_+(g,a,c;q_0)
=\prod_{\substack{p\mid g,\ p\ {m odd}\\p\nmid acq_0}}p,
\]

and primitive auxiliary conductors

\[
\operatorname{cond}(\chi\psi_d)=q_0d,
\qquad d\mid D_+.
\]

The missing bridge was whether actual physical H4 scales force

\[
R^{-\kappa}\log D_{\max}(R)\to0,
\]

where `R,kappa` belong to Guo's KMT super-parameter system, not to the physical roughness parameter of the Goldbach route.

The task explicitly forbids replacing `N^{o(1)}` by `R^{o(1)}` without tracing the dependence.

## 2. Project sources read

Core task/parents:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G676.md`.
- `synthesis/PARENT_ROUTE_303_hostile_certified_H4_bare_third_direction_no_cancellation.md`.
- `synthesis/PARENT_ROUTE_317_candidate_H4_auxiliary_mask_conductor_ledger.md`.

Physical-selector ancestry:

- Route118 selector compression.
- Route127 derivative actual-modulus Type-I deletion candidate.
- `outputs/G295/RESULT.md`.
- `outputs/G328/RESULT.md`.
- `outputs/G408/RESULT.md`.
- `outputs/G434/RESULT.md`.

Exceptional-conductor ancestry / theorem-attachment guardrails:

- `outputs/G520/RESULT.md`.
- `outputs/G538/RESULT.md`.
- `outputs/G610/RESULT.md`.
- `outputs/G639/RESULT.md`.
- `outputs/G660/RESULT.md`.

Additional H4 scale statements were checked in G538/G552/G568/G573/G581/G609/G630/G638/G639 and the relevant parent syntheses.  The key recurring certified physical facts are `B,X=N^{o(1)}`, `u~X`, `BXY~C` on the heavy bulk, and the exact normalized coordinate `q=Bu=ga`, `C=gc`.

## 3. Primary sources read directly

### Guo v3

Primary archive:

`outputs/G610/sources/guo_2608.23500v3.tar`

SHA-256:

`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

Directly extracted and inspected:

- `sections/09_exceptional_modulus.tex`;
- `sections/10_superpolylog_transfer.tex`.

Exact relevant interfaces recovered:

1. super-parameter region `0<rho<gamma<beta`, `a>0`;
2. `kappa=gamma-200a` with the source requiring `rho<kappa`;
3. `Q_R=e^{R^rho}R^2`;
4. KMT bad-zero window `theta>1-C R^{-kappa}`;
5. source check
   `R^{-kappa} log Q_R -> 0`, used to put all of Guo's own KMT calls in one Landau--Page window;
6. possible global exceptional conductor `q0<=Q_R`;
7. if it exists, `q0 >>_A R^A` for every fixed `A`, ineffectively;
8. KMT bases `X'` lie in the deterministic band with
   `1/2 R^gamma <= log X' <= 2 R^beta` for large `R`;
9. Guo exceptional shift set is only defined for `1<=h<=H_R=e^{R^rho}`.

The optimized fixed-eta choice in Section 10 was also checked:

\[
\beta=5,
\quad \rho=5\eta,
\quad \gamma=\frac52(1+\eta),
\quad a=\frac{1-\eta}{1000},
\]

so

\[
\kappa=\rho+\frac{23}{10}(1-\eta)>\rho.
\]

### Klurman–Mangerel–Teräväinen

Primary files:

- `outputs/G610/sources/kmt_linnik.tex`, SHA-256
  `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`;
- `outputs/G610/sources/kmt_mainthms.tex`, SHA-256
  `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

Checked directly that KMT's zero-free/exceptional machinery allows at most one relevant real exceptional direction in its stated conductor/zero window and that the Möbius specialization must isolate the possible exceptional modulus rather than treat it as a principal-only error.

No external theorem beyond these source-level uniqueness/exceptional facts is used positively in G676.

## 4. Physical conductor derivation

The exact normalized H4 coordinate is

\[
q=Bu=ga,
\qquad C=gc,
\qquad(a,c)=1,
\qquad g=(Bu,C).
\]

Route317 gives `D_+<=g`, hence

\[
D_+\le g\le Bu.
\]

The older selector identities are

\[
A=FA_0,
\qquad v=HJu,
\qquad B=A_0J.
\]

Therefore

\[
q_{\rm orig}=Av=FHBu,
\]

and `Bu<=q_orig` since `F,H>=1`.

The retained derivative high-q cutoff is

\[
q_{\rm orig}\le Q_\partial,
\]

with

\[
Q_\partial
=\mathscr R_{\rm phys}
\exp(C_A\log(2\mathscr R_{\rm phys})\log\log N),
\qquad
\mathscr R_{\rm phys}=\exp((\log\log(3N))^3).
\]

Hence

\[
\log Q_\partial=O_A((\log\log N)^4),
\]

and therefore

\[
\boxed{\log D_{\max}\ll_A(\log\log N)^4.}
\]

This replaced the insufficient shorthand `D_+<=N^{o(1)}` by an explicit quantitative bound.

## 5. Notation collision explicitly separated

Two unrelated parameters had both appeared as “R” in project prose:

1. physical roughness/selector collar
   \[
   \mathscr R_{\rm phys}=\exp((\log\log(3N))^3);
   \]
2. Guo super-parameter `R`, with `log x=R^beta`.

They are not identified anywhere in the hostile-certified H4 ancestry.  Every comparison in G676 keeps them distinct.

## 6. Rejected shortcut: C <= H_R

An initially tempting route was:

- G538 compares the H4 targets `h=C/d` with Guo's exceptional-set arithmetic;
- if `d=1` is exceptional, perhaps `C<=H_R=e^{R^rho}`;
- then a macroscopic `C` would force a lower bound on `R` in terms of `N`.

This was rejected after re-reading G520 and Guo's primary source.

G520 explicitly phrases the comparison only **for an attempted application in which `h=C` lies inside Guo's permitted shift window** and explicitly says the theorem does not attach otherwise.  Later H4 work uses `q0/(q0,C)` as a divisibility diagnostic, but this does not prove that the physical macroscopic `C` is one of Guo's admissible shifts.

Guo's own KMT base band also has `log X' >= ~R^gamma` with `gamma>rho`, confirming that its shift and base parameters occupy distinct scales and cannot be casually identified with an arbitrary physical H4 target.

Therefore no `C<=H_R` inequality was used in the final result.

## 7. The exact missing relation

Physical side:

\[
\log D_{\max}\ll_A(\log\log N)^4.
\]

Guo side:

\[
\mathcal Q_R=e^{R^\rho}R^2,
\quad
\rho<\kappa,
\quad
\text{bad-zero width }R^{-\kappa}.
\]

To conclude the Route317 bridge it would be enough to know

\[
(\log\log N)^4=o(R^\kappa).
\]

No such `N`–`R` relation appears in Route303, Route317, G639, G660, or the earlier H4 exceptional-conductor ancestry.

The source fact `q0 >>_A R^A` does not repair this.  Coherence only gives divisibility of the reduced target by most/all of `q0`, so it implies that the physical target can be much larger than every fixed power of `R`; that is an upper bound on `R` in terms of the target, not the lower bound needed here.

## 8. Ledger-admissible failure family

To test logical force rather than existence of Siegel zeros, fix `R_j->infinity`.  Conditional on a possible Guo exceptional conductor `q0_j` existing, it obeys

\[
R_j^A\ll_A q_{0,j}\le e^{R_j^\rho}R_j^2.
\]

Choose the adversarial Goldbach scale so that

\[
\log\log N_j\sim R_j^{\kappa/2}.
\]

Then

\[
(\log\log N_j)^4\sim R_j^{2\kappa}.
\]

Choose `g_j` odd squarefree, coprime to `q0_j`, with all its primes outside the future `acq0` support and

\[
\log g_j\sim c_A R_j^{2\kappa},
\]

where `c_A` is small enough that `g_j<=Q_partial(N_j)`.

Take the simplest normalized scale choices

\[
B=1,
\quad u=g_j,
\quad q=Bu=g_j,
\quad a=1.
\]

Choose a macroscopic reduced target `c_j` divisible by `q0_j` and coprime to `g_j`, then set

\[
C_j=g_jc_j.
\]

The heavy H4 relation can be met with `X~g_j=N_j^{o(1)}` and a macroscopic `Y~c_j`, since `BXY~C`.  Then

\[
g=(Bu,C)=g_j,
\quad(a,c)=1,
\quad q_0/(q_0,c)=1.
\]

Choosing fixed selector cofactors bounded (in particular the size ledger permits the unit-scale choice) leaves `q_orig` comparable to `g_j`, hence under `Q_partial`.

Because every odd prime of `g_j` avoids `acq0`,

\[
D_+=g_j.
\]

Thus

\[
R_j^{-\kappa}\log D_+
\asymp c_A R_j^\kappa\to\infty.
\]

This is a **scale-ledger counterexample** to the claimed deduction.  It is not a claim that a sequence of Siegel zeros exists; if no exceptional `q0` exists, the exceptional branch is vacuous.

## 9. Conditional positive repair

If a future theorem attachment supplies

\[
(\log\log N)^4=o(R^\kappa),
\]

then the physical bound immediately gives

\[
R^{-\kappa}\log D_{\max}\to0.
\]

A particularly natural sufficient synchronization is

\[
\log x\asymp\log N,
\qquad \log x=R^\beta,
\]

because then

\[
\log\log N=\beta\log R+O(1)
\]

and

\[
\log D_{\max}\ll_A(\log R)^4=o(R^\kappa).
\]

This conditional result is exact and requires no new analytic number theory once the scale identification is established.

## 10. Enlarged Landau–Page target

Let

\[
T_{\rm aux}=q_0D_{\max}.
\]

Every real quadratic auxiliary twist in Route317 has primitive conductor at most `T_aux`.

If the bridge held, then

\[
R^{-\kappa}\log T_{\rm aux}	o0
\]

because `q0<=e^{R^rho}R^2` and `rho<kappa`.  Standard Landau–Page uniqueness would then put all these conductors in one uniqueness window for the inherited zero strip `Re(s)>1-C R^{-kappa}`.

Without the bridge, the minimal theorem needed is:

> among primitive real characters of conductor at most `T_aux`, at most one has a real zero in `Re(s)>1-C R^{-kappa}`, and if the inherited Guo/KMT exceptional character exists, it is that one.

This was recorded in RESULT as `LP_aux(R,N)`.

Important distinction retained:

- successful bridge does **not** prove every `q0d<=Q_R`;
- it proves that every `q0d` lies in one **enlarged Landau–Page uniqueness window** with cutoff `T_aux`.

## 11. Fixed-target / signs / counts audit

- No target average was used.
- No Möbius sign was spent in the size ledger.
- No `kappa` or root-number sign was erased and then reused.
- No Cauchy/positive norm was needed.
- Route317's complete mask expansion remains linear and exact.
- The possible exceptional main remains explicit.
- G676 proves no cancellation for the H4 coherent outer main.
- Therefore no H4 or whole Goldbach closure is claimed.

## 12. Final source hashes

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- task G676: `95fc20a647765b09d1e99a2a166eb84f056f70ca8204b72a0fdd8b826d219118`
- Route118: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- Route127: `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`
- Route303: `10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5`
- Route317: `402e7a1d85d78b09a54335a0984621649bf519318ac39885de81608b7b419c81`
- G295 RESULT: `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`
- G328 RESULT: `716ed1d7aed01a688d78aff416cd78d2ce0534d0250d027f36023a95b2c56529`
- G408 RESULT: `b8a79a54a48cdae4f14ccc912ab6090d83ed59f719346d9ee74e7c7c2afa6710`
- G434 RESULT: `ce3a4dc25928e3df13c0c4476ded9897cd37f285b48e60475bb8fe5d646d3184`
- G520 RESULT: `a10895459c505e1628f9c495fe7ae2811cd5f67e15930e9219da7063cadc88eb`
- G538 RESULT: `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`
- G610 RESULT: `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`
- G639 RESULT: `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`
- G660 RESULT: `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`
- Guo v3 source archive: `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`
- KMT `linnik.tex`: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`
- KMT `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`

## 13. Final classification

- Sharp physical conductor bound: **PROVED**.
- `N`–`R` synchronization in certified ancestry: **ABSENT**.
- Unconditional Route317 bridge: **NOT PROVED / deduction refuted by admissible scale pattern**.
- Conditional bridge under explicit synchronization: **PROVED**.
- One enlarged auxiliary Landau–Page window without synchronization: **OPEN theorem target**.
- H4 coherent exceptional main: **OPEN**.
- Goldbach conjecture: **OPEN**.
