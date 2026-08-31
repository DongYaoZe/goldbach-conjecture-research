# G661 TRACE — H4 exceptional short-v branch without a fictitious third contour

Date: 2026-08-31  
Durable child: `goldbach-g661-260831`  
Logical session: `s_e1338e626e78ec89552df7d1`

## Scope

Task: resolve Route303's second source gap on the target-sharing split
\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad h\mid\operatorname{rad}C,\qquad (v,C)=1,
\]
when the physical target-coprime length `V\asymp X/h` is too short for any legal third-pole asymptotic, including `V=O(1)`. Fixed adversarial target throughout. No target averaging, no Lean/lake, no push.

## Inputs read

Project sources: Route288, Route303, G630, blind G638, hostile G639, plus H4 scale/context pieces G499/G552/G567/G596. Primary cached source text read directly: KMT `kmt_linnik.tex`, `kmt_mainthms.tex`, and Guo `guo_exceptional_modulus.tex`, copied to `outputs/G661/sources/`.

The KMT source states that the possible exceptional zero in its relevant alternative is real and simple and corresponds to a unique real character. Guo supplies the inherited one-exceptional-conductor organization only in its printed family. No source is used to assert a localized third H4 contour theorem.

## Certified coordinate

On a coherent primitive row,
\[
q=Bu=ga,\quad C=gc,\quad M=c-an,\quad (a,c)=1,
\]
and
\[
\mathcal P_{Bu}^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]
For the possible primitive real exceptional character `\chi` with simple real zero `\beta_0`, the projector factor is
\[
-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)},
\]
with residue, if legally crossed,
\[
\rho_{\rm proj}(\tau)=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\]
After the unique squarefree split `u=hv`,
\[
g_h=(Bh,C),\quad a_h=Bh/g_h,\quad c_h=C/g_h,
\]
and on a coherent row `r_h=q_0/(q_0,c_h)\in\{1,2\}`,
\[
\kappa(a_hv,c_h;q_0)=\sigma(r_h)\chi(-a_h)\chi(v),
\quad \sigma(1)=1,\ \sigma(2)=-1.
\]
Hence the moving bare coefficient is a fixed `h,\tau` scalar times `\mu(v)\chi(v)`.

## New lemma 1 — finite physical short-v transform is entire

Fix one tensor/cell `\lambda`, one `h`, one material frequency `\tau`, and let `\mathcal V^{sh}_{h,\lambda}` be the exact finite set of `v` surviving the physical `u=hv` localizer, `(v,C)=1`, Möbius support, the short-length cutoff, factor/product windows, endpoints and exact selectors. For any fixed physical coefficient `W(v)` independent of a newly introduced third Mellin variable `s`, define
\[
D^{sh}_{h,\lambda,\tau}(s)
=\sum_{v\in\mathcal V^{sh}_{h,\lambda}}\mu(v)\chi(v)W(v)v^{-s}.
\]
This is a finite sum of entire functions `e^{-s\log v}`. Therefore
\[
\boxed{D^{sh}_{h,\lambda,\tau}(s)\text{ is entire}.}
\]
In particular it has no pole at `s=\beta_0`.

Thus the pole of the global identity
\[
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
=\frac1{L(s,\chi)}\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}
\]
belongs to the infinite unlocalized series, not to a finite physical short packet. A third contour crossing on the genuinely finite short branch would be fictitious.

Classification: **proved exact lemma**.

## New lemma 2 — deterministic short-state count

Take a representative dyadic support `X\le u\le2X`. If `v\le V_*`, then for each integer `v`, `h` must be a divisor of `rad(C)` lying in `[X/v,2X/v]`. Hence
\[
\boxed{
\#\{(h,v):hv\asymp X,\ h\mid\operatorname{rad}C,\ (v,C)=1,\ v\le V_*\}
\ll V_*\tau(\operatorname{rad}C).
}
\]
For `v\asymp V` the count is `O(V\tau(rad C))`.

This is only subpower sparsity in the current H4 geometry. It gives no uniform arbitrary-log saving without a strong per-state exceptional-main bound, which is not presently available.

## No universal finite Euler cancellation

A short physical support is not multiplicatively closed. Its weights depend on `v` through `a_hv`, affine endpoints, factor/ratio localizers and the gcd mask. The global Euler product cannot be truncated into an exact finite Euler cancellation.

The inherited hypotheses also do not exclude a populated singleton `v=1` state, for which
\[
\mu(1)\chi(1)=1.
\]
Therefore there is no universal theorem saying every short finite `v` packet cancels from its Möbius-character signs alone.

Diagnostic only: an exact small-grid checker verified the split on 3900 squarefree `(C,u)` cases; with `C=2310`, `X=10`, several physical squarefree rows in `[10,20]` have `v=1`.

## No exact h/r_g physical recombination

Route303/G630/G638 already give the most favorable bare `r_g=1/r_g=2` toggle polynomial
\[
1-2^{-s-i\tau},
\]
which is nonzero at `s=\beta_0`. On the physical short branch, toggling the target-sharing factor changes `h`, `g_h`, `c_h`, rescaled factor windows and the affine endpoint. Thus the two localized terms are not scalar copies of a common integral, and the opposite bare character sign cannot be reused as an exact physical cancellation. No such involution or current theorem was found.

## Exact finite main to retain

For each coherent `h`, define
\[
A_{h,\tau}=\frac{q_0}{\varphi(q_0)}\rho_{\rm proj}(\tau)
\sigma(r_h)\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-a_h).
\]
Let `\mathscr W_{\lambda,\tau}(hv,n;g_h)` be the exact physical transformed weight, extended by zero outside the factor/product windows and affine endpoint. After a source-legal projector exceptional crossing, the short-`v` same-character residue functional is
\[
\boxed{
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,sh}
={}&\int_{\mathbb R}\sum_h A_{h,\tau}
\sum_{v\in\mathcal V^{sh}_{h,\lambda}}\mu(v)\chi(v)\\
&\times\sum_n\mu(n)\chi(n)
1_{(c_h-a_hvn,g_h)=1}
(c_h-a_hvn)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,n;g_h)\,\frac{d\tau}{2\pi}.
\end{aligned}}
\]
This retains the finite `v`-sum, `h`, `\tau`, physical Möbius/root-number factors, exact gcd mask, localizers and endpoints. It inserts no third residue.

If a future source-legal theorem first extracts the long-`n` same-character pole with every mask-descendant character retained, denote the resulting exact localized density by `\mathcal J^{mask}_{h,\lambda,\tau}(v;C)`. The correct short post-double-residue main is then
\[
\boxed{
\mathfrak S^{(2)}_{\lambda,sh}
=\int\sum_h B_{h,\tau}
\sum_{v\in\mathcal V^{sh}_{h,\lambda}}
\mu(v)\chi(v)\mathcal J^{mask}_{h,\lambda,\tau}(v;C)
\frac{d\tau}{2\pi}.}
\]
The inner `v` sum remains finite, so its third-Mellin transform remains entire. Even after two legal exceptional extractions, short `v` contributes a finite exceptional main, not a third continuous residue.

A future proof must either bound this finite main directly, prove an exact recombination with another retained physical main, or keep it explicitly in the exceptional-main ledger.

## Long-v compatibility

G661 does not rule out a true third-pole theorem on sufficiently long `V`. A future theorem may choose an explicit admissible threshold `V_0` and prove a localized `1/L` residue asymptotic only for `V\ge V_0`. For `V<V_0`, the finite main above must remain.

## Source hashes

```text
086cebbccb5cfafd66d91c1ab80c836291f1598e9f85eecac00744fc5a1ce04b  tasks/G661.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89  Route288
10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5  Route303
375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b  outputs/G630/RESULT.md
291c906c1a5bb93ece27762cb5bc38b56eabf992a4332627a6b2db7d0e5082ce  outputs/G638/RESULT.md
2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012  outputs/G639/RESULT.md
39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a  sources/kmt_linnik.tex
48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6  sources/kmt_mainthms.tex
698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2  sources/guo_exceptional_modulus.tex
```

## Classification

- finite short-v third transform entire: **proved exact**;
- no intrinsic beta0 third pole on finite short packet: **proved exact**;
- short-state count `O(V_* tau(rad C))`: **proved**;
- count alone yields H4 arbitrary-log negligibility: **not proved**;
- universal finite Euler cancellation: **refuted as a general mechanism**;
- exact physical h/r_g cancellation: **not found / open**;
- finite exceptional main must be retained absent another bound: **proved theorem-interface statement**;
- long-v third-pole asymptotic: **open/source-dependent**;
- complete localized H4 exceptional main: **open**;
- H4 and binary Goldbach: **OPEN**.

No Lean/lake was run. No push was performed.
