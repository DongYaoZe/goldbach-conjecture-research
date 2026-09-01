# G816 TRACE — weighted Irving for moving hard-modulus coefficient arrays

Date: 2026-09-01

Logical Local Shell session: `s_d503cd2f7f2559f054b2c5ab`

Task: prove or locate a source-safe extension of Irving's averaged-modulus Kloosterman machinery that can tolerate the hard-modulus dependence which blocked G721 in hostile audit G747.

## T01 — task and protocol

Read `tasks/G816.md` and `00_RESEARCH_PROTOCOL.md` before writing under `outputs/G816`.

Hard constraints retained throughout:

- one fixed adversarial even target `N`;
- no target average used as a positive substitute;
- physical Möbius/kappa/root-number signs are never reused after positivity;
- only this child directory is written;
- no Lean/lake, no push;
- Goldbach remains OPEN.

## T02 — maintained packet and exact blocking defect

Frozen G721 proposes a Vaughan–Irving bridge for the deterministic prescribed-`J=7` equality packet. Its scales are

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]

\[
R=H^2=N^\lambda,\quad \lambda=2\beta-1,
\qquad
G=Q_0/R=N^\nu,\quad \nu=3/2-2\beta,
\]
with `lambda+nu=1/2`.

Hostile G747 verifies the Irving/Vaughan exponent geometry but blocks promotion because the maintained equality packet retains

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]
where the joint physical weight `w_n` is allowed to depend on the running hard prime modulus `n~P`. Route314 deliberately keeps all exact one-count, smooth/localizer, gcd/numerator, target-dependent and already-normalized physical couplings inside this joint coefficient; it does not certify a factorization or a modulus-variation norm.

G747 identifies the exact source issue in Irving Lemma 3.2: after fixing the first bilinear variable and applying Cauchy in the varying modulus, a modulus-dependent coefficient product remains inside the reciprocal modulus sum.

## T03 — primary Irving source read directly

Primary cached TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256:

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372; Funct. Approx. Comment. Math. 51 (2014), 221–235.

Current arXiv/publisher metadata was checked on 2026-09-01; no withdrawal/correction affecting the used lemmas surfaced.

The source Type-II lemma is, for fixed integer `a>0`,

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
\tag{T03.1}
\]

The Type-I average is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(aQ)^\epsilon
\tag{T03.2}
\]
when the long coefficient is constant; smooth/log weights may be handled by Abel summation.

## T04 — where modulus independence enters Irving's proof

For fixed `l`, Irving writes

\[
W_1(l)=\sum_{q\sim Q}
\left|\sum_{m\sim M}\beta_m e_q(a\overline{lm})\right|
\]
and applies Cauchy in `q`. Expanding gives an inner sum over `q` with phase

\[
e_q\!\left(a(m_1-m_2)\overline{lm_1m_2}\right).
\]

Additive reciprocity rewrites it as

\[
f(q)
 e_{lm_1m_2}\!\left(-a(m_1-m_2)\overline q\right),
\]
where

\[
f(t)=e\!\left(\frac{a(m_1-m_2)}{lm_1m_2t}\right),
\qquad
|f'(t)|\ll \frac{a}{LMQ^2}.
\]

Irving removes `f` by summation by parts and then applies his short-Kloosterman/Weil lemma to the unweighted reciprocal `q`-sum.

This observation suggests the exact repair: the coefficient product need not be constant in `q`; it only needs small total variation so it can be removed in the *same* Abel step as `f`.

## T05 — discrete BV lemma

For an integer interval `I=[A,B]\cap\mathbb Z`, define

\[
\|z\|_{BV(I)}
:=\sup_{j\in I}|z_j|
 +\sum_{j=A}^{B-1}|z_{j+1}-z_j|.
\tag{T05.1}
\]

Elementary summation by parts gives

\[
\left|\sum_{j=A}^{B}z_j a_j\right|
\le
\|z\|_{BV(I)}
\max_{A\le T\le B}
\left|\sum_{j=A}^{T}a_j\right|.
\tag{T05.2}
\]

Also

\[
\|uv\|_{BV}
\le 2\|u\|_{BV}\|v\|_{BV}
\tag{T05.3}
\]
with the present normalization. If `|f|=1` and the total variation of `f` is `O(A_0)`, then

\[
\|uvf\|_{BV}
\ll \|u\|_{BV}\|v\|_{BV}(1+A_0).
\tag{T05.4}
\]

All four statements are elementary exact inequalities; no external theorem is used.

## T06 — weighted Type II theorem derived from Irving's proof

Let

\[
W_q(\Gamma)
=
\sum_{l\sim L}\sum_{\substack{m\sim M\\(lm,q)=1}}
\Gamma_q(l,m)e_q(a\overline{lm}).
\tag{T06.1}
\]

Assume the joint array may be completely nonseparable in `(l,m)` but satisfies

\[
\sup_{l\sim L,m\sim M}
\|q\mapsto\Gamma_q(l,m)\|_{BV([Q,2Q))}
\le V_Q.
\tag{T06.2}
\]

Repeat Irving's proof. After triangle in `l`, Cauchy in `q`, and expansion in `m_1,m_2`, the new reciprocal `q` weight is

\[
\Gamma_q(l,m_1)\overline{\Gamma_q(l,m_2)}f(q).
\]

By (T05.3)–(T05.4) and Irving's derivative bound,

\[
\left\|
\Gamma_\bullet(l,m_1)
\overline{\Gamma_\bullet(l,m_2)}f(\bullet)
\right\|_{BV}
\ll
V_Q^2\left(1+\frac{a}{LMQ}\right).
\tag{T06.3}
\]

Use (T05.2). Every remaining reciprocal partial sum is now exactly the source object to which Irving's short-Kloosterman/Weil estimate applies. Therefore all subsequent diagonal, off-diagonal and gcd sums are unchanged except for the factor in (T06.3). Taking the square root after Cauchy gives a *linear* `V_Q` loss:

\[
\boxed{
\sum_{q\sim Q}|W_q(\Gamma)|
\ll_\epsilon
V_Q
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
}
\tag{T06.4}
\]

Irving's final removal of `(lm,a)=1` by `a=uvc`, `l=uk`, `m=vj` is unchanged. Restricting `(l,m)` to those subfamilies does not increase the `q`-BV norm. The same divisor-count factor is absorbed by `(aQ)^epsilon`.

Classification: **proved lemma from the primary Irving proof + elementary Abel/BV inequalities**.

## T07 — weighted Type I theorem

For Type I, no regularity in the running modulus is needed. Assume instead

\[
\sup_{q\sim Q,l\sim L}
\|m\mapsto\Gamma_q(l,m)\|_{BV([M,2M))}
\le V_M.
\tag{T07.1}
\]

For each fixed `(q,l)`, Abel summation in `m` gives

\[
\left|\sum_{\substack{m\sim M\\(m,q)=1}}
\Gamma_q(l,m)e_q(a\overline{lm})\right|
\le
V_M
\max_{M'}
\left|\sum_{\substack{M\le m<M'\\(m,q)=1}}e_q(a\overline{lm})\right|.
\]

Apply Irving's Lemma 2.1 / source Type-I proof to the partial reciprocal sum. Summing `l` and `q`, including the same fixed-`a` gcd ledger as Irving, yields

\[
\boxed{
\sum_{q\sim Q}|W_q(\Gamma)|
\ll_\epsilon
V_M(LM+Q^{3/2}L)(aQ)^\epsilon.
}
\tag{T07.2}
\]

Thus arbitrary `q` dependence is legal in Type I provided the theorem-facing long-variable weight has controlled BV.

Classification: **proved lemma**.

## T08 — smooth and projective corollaries

The BV hypotheses are directly checkable for the structures G816 was asked to quantify.

### Smooth running-modulus factor

If

\[
\Gamma_q(l,m)=F(q/Q;l,m)
\]
and uniformly in `(l,m)`

\[
\sup_{1\le x\le2}|F(x;l,m)|
+\int_1^2|\partial_xF(x;l,m)|dx
\le C,
\]
then

\[
V_Q\ll C.
\tag{T08.1}
\]

### Projective separation

If

\[
\Gamma_q(l,m)=\sum_j u_j(q)v_j(l,m)
\]
with absolute convergence and

\[
\sum_j
\|u_j\|_{BV([Q,2Q))}
\sup_{l,m}|v_j(l,m)|
\le \mathcal P,
\tag{T08.2}
\]
then

\[
V_Q\le\mathcal P.
\tag{T08.3}
\]

Hence finite/polylog projective rank is only one sufficient implementation; low *projective BV mass* is the actual theorem-facing quantity.

The analogous long-variable condition gives Type I.

This is stronger conceptually than requiring literal coefficient independence: an arbitrary moving smooth scalar family can remain inside Irving.

## T09 — quantitative application to the G721 geometry

On a Type-II Vaughan cell from G721, write the synthetic factor `s=N^delta`, group `ell=rs`, and put

\[
\theta=\lambda+\delta.
\]
The source margins are

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}=\frac\delta4.
\]
For a compact `K\Subset(9/16,4/7)` and fixed Vaughan exponent `eta>0`, a valid uniform Type-II margin is

\[
c_{II}
=\min\left(
\frac12\min_{\beta\in K}(\nu/2-\lambda),
\frac\eta4
\right)>0.
\tag{T09.1}
\]

Type I has margin

\[
c_I
=
\min_{\beta\in K}
\left(2-\frac{7\beta}{2}-\eta\right)>0
\tag{T09.2}
\]
when `eta` is chosen below the compact boundary.

Therefore the weighted theorem still gives fixed-power deletion provided, after normalizing the coefficient amplitude in the same way as the unweighted packet,

\[
V_Q\le N^{\kappa_{II}},\quad \kappa_{II}<c_{II},
\qquad
V_M\le N^{\kappa_I},\quad \kappa_I<c_I.
\tag{T09.3}
\]

In particular **every `N^{o(1)}` variation norm, hence every fixed polylogarithmic BV/projective cost, is harmless on compact `9/16<beta<4/7`**.

This proves that G747's source-level modulus-independence requirement was stronger than necessary.

## T10 — exact beta=4/7 endpoint budget

G772 is only candidate guidance because its G721 interface was not hostile-certified. Its explicit endpoint ledger, conditional on a legal interface, gives both critical Type I and Type II at

\[
N(\log N)^{-6/5+o(1)}.
\]

If the new weighted interface costs

\[
V_Q,V_M\ll (\log N)^{C+o(1)},
\]
then that candidate endpoint becomes

\[
N(\log N)^{-6/5+C+o(1)}.
\]
To remain `o(N/log N)` one must have

\[
\boxed{C<1/5.}
\tag{T10.1}
\]

Thus an unspecified `log^{O(1)}N` projective/BV cost is **not** sufficient at the exact endpoint. G817 must charge the literal exponent.

## T11 — can the hostile-certified exact equality packet be inserted now?

No, not yet from the currently frozen inputs.

Route314 intentionally defines the exact one-copy physical family only abstractly as

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p)
\]
and preserves the full joint moving `w_n`. G747 explicitly records that no equality-specific modulus-separation lemma had been proved. No frozen file located in this task supplies either

\[
\sup_{h,r,p}\|n\mapsto w_n(h,r,p)\|_{BV(n\asymp P)}
\le N^{o(1)}
\tag{T11.1}
\]
or the stronger endpoint logarithmic version, nor a projective decomposition implying it.

Therefore G816 proves the **analytic weighted theorem** but does not invent membership of the physical packet in its coefficient class.

A sibling Wave34 result `outputs/G813/RESULT.md` was visible during work but had no `RESULT.sha256` at inspection time. It was therefore treated only as explicitly **provisional sibling evidence**, not as a positive premise. Its discussion independently points to the same moving-`n` physical family, but G816's conclusion does not rely on it.

## T12 — exact successor lemma

For compact `K\Subset(9/16,4/7)`, a sufficient equality-specific repair is now much weaker and more concrete than G747 Repair A:

> For every normalized G721 Vaughan cell, prove either the Type-II rowwise modulus-BV estimate
> \[
> \sup_{l,m}\|n\mapsto\Gamma_n(l,m)\|_{BV(n\asymp P)}=N^{o(1)},
> \]
> or the Type-I long-variable estimate
> \[
> \sup_{n,l}\|m\mapsto\Gamma_n(l,m)\|_{BV}=N^{o(1)},
> \]
> as appropriate, after preserving the exact deterministic one-count/gcd/target chronology.

No literal low projective rank is required if these BV bounds can be proved directly.

For beta=4/7 the normalized logarithmic exponent must satisfy the stricter budget (T10.1) if one uses the candidate G772 ledger unchanged.

## T13 — final classification

- discrete Abel/BV lemma: **proved_lemma**;
- weighted modulus-dependent Irving Type II, same source powers times `V_Q`: **proved_lemma**;
- weighted Type I with arbitrary modulus dependence and long-variable BV, same source powers times `V_M`: **proved_lemma**;
- smooth/projective BV corollaries: **proved_lemma**;
- compact G721 conditional source geometry survives any `N^{o(1)}` BV cost: **proved algebraic consequence**;
- endpoint conditional budget `C<1/5` relative to G772: **proved ledger conditional on G772's candidate normalization**;
- exact hostile-certified `w_n` satisfies the required BV/projective norm: **OPEN / not certified by current frozen packet**;
- G721/Route370 promotion from G816 alone: **NO**;
- Goldbach conjecture: **OPEN**.

## T14 — final freeze and durable completion

Final protocol completion on 2026-09-01:

- `RESULT.md` frozen Windows read-only;
- final SHA-256: `2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`;
- `RESULT.sha256` contains the identical digest;
- LWS `child-complete goldbach-g816-260901` returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation `0`, protocol revision `1`;
- completion ref: `sha256:2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`.

No change was made to frozen `RESULT.md` after hashing.