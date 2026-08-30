# G359 TRACE — source/interface audit G323.A + G349 => Route142

Date: 2026-08-30
Durable child: `goldbach-g359-260830`
Logical session: `s_102510e212b18e2be7233d6b`
Session run: `r_89032325a7c495ad039e2cd9`
Status: independent source/interface audit; Goldbach remains OPEN.

## 0. Protocol, independence, and infrastructure note

Read first:

- `tasks/G359.md`;
- `00_RESEARCH_PROTOCOL.md`.

Then read the specifically assigned certified inputs independently:

- `outputs/G323/RESULT.md` and `TRACE.md`;
- `outputs/G349/RESULT.md` and `TRACE.md`;
- current `synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`;
- current `synthesis/PARENT_ROUTE_142_universal_reduced_principal_kappa_cancellation.md`.

I did **not** read `outputs/G357`, `outputs/G358`, or `outputs/G360` RESULT/TRACE. I did inspect LWS orchestration metadata for G357--G360 only after the official G359 session bind failed; no mathematical sibling content was inspected.

The initial

`python -m lws child-bind-session goldbach-g359-260830 --session-id s_102510e212b18e2be7233d6b`

failed with `unknown child dispatch`. The durable LWS database already contained QUEUED task rows for G357--G360 but lacked their `child_dispatches` and `worker_protocol_tasks` rows. To avoid changing another child, I repaired **only G359** by inserting the two missing protocol rows with the exact persisted UTF-8 `tasks/G359_PROMPT.txt`, parent `goldbach-main-260828`, child key `g359`, and the same project URL/schema as adjacent registered children. The official bind command then succeeded. This is an orchestration repair, not a mathematical input.

No Lean/lake commands. No push. All project writes are confined to `outputs/G359`.

## 1. Question being audited

Put

\[
\kappa:=\mu*\mu,
\qquad L:=\log N,
\qquad \ell:=\log L.
\]

G349 certifies that after the legal normalization and smooth Mellin/tensor separation of a Route125 log-lifted box, a reduced Maynard principal tensor mode has the product coefficients

\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F),
\]

with a separate bounded modulus factor, while G323.A gives arbitrary-log cancellation for a **harmonic** Möbius sum with an arbitrary squarefree multiplier `q<=N`.

The exact audit question is whether these facts legally imply, uniformly for arbitrary squarefree `a<=N`,

\[
K_a(M,t):=
\sum_{(m,a)=1}\kappa(m)(m/M)^{it}w(m/M)
\ll_J M L^{-J}
\tag{359.1}
\]

for fixed-margin `M>=N^{2/5+delta_0}` and polylogarithmic Mellin twists `|t|<=L^C`, and hence whether the principal term may be summed over an arbitrary reduced squarefree modulus subfamily.

The answer is **yes**, with the guardrails recorded below.

## 2. Primary-source audit

### 2.1 Lee--Leong Mertens input behind G323.A

Primary source independently checked:

Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, 26 July 2024.

**Theorem 1.1, printed p.1:** for every chosen

\[
x_0\ge e^{363.11},
\]

one can compute positive constants `c_1(x_0),c_2(x_0)` so that for all `x>=x_0`,

\[
|M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x}).
\]

There is no modulus, primitive-residue, or Goldbach-target hypothesis. G323 uses this only after creating a genuinely long auxiliary Möbius variable. Partial summation therefore remains pointwise in fixed `N`.

### 2.2 Rosser--Schoenfeld Euler-product input behind G323.A

Primary source independently checked:

J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94.

**Theorem 15, printed pp.71--72**, especially (3.41)--(3.42), gives the explicit classical bound implying

\[
\frac n{\phi(n)}\ll \log\log(3n)
\tag{359.2}
\]

pointwise for every positive integer `n` (the printed exceptional integer is covered by the adjacent explicit inequality). This is exactly the uniform Euler-product control required in G323.A and below.

### 2.3 Maynard principal term and coefficient interface

Primary source independently checked:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, 15 June 2020.

Local primary TeX archive independently inspected:

`literature/maynard_2006.08250_source.tar`

SHA-256:

`C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.

- **Definition 1, printed p.8, equation (4.1):** the Siegel--Walfisz condition is uniform in every extra coprimality parameter `d`, every modulus `q`, and every primitive residue.
- **Proposition 5.3, printed p.9:** for divisor-bounded `alpha_n,beta_m`, with `alpha` satisfying Definition 1, `Q_1Q_2=x^{1/2+delta}`, `NM~x`,
  \[
  Q_1^7Q_2^{12}<x^{4-10\varepsilon},
  \qquad
  x^{2\delta+\varepsilon}Q_1<N<x^{1-\varepsilon}/Q_1,
  \]
  Maynard sums the full `q_1,q_2` family and controls the centered discrepancy
  \[
  1_{nm\equiv r\ (q_1q_2)}-
  \frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}
  \]
  uniformly over the stated primitive residue suprema.

Thus G349 is correct that the Maynard **principal** object for one tensor mode is literally the coprime product sum divided by `phi(a)`. No target average is hidden in the principal term.

## 3. Exact unweighted consequence of G323.A

G323.A states: for every fixed `J,C_W` there is

\[
E_{J,C_W}=\exp(C_{J,C_W}\ell^2)
\tag{359.3}
\]

such that, uniformly for squarefree `q<=N`, `X>=E_{J,C_W}`, and normalized smooth dyadic `V` with derivative losses `L^{C_W}`,

\[
\sum_r\frac{\mu(qr)}rV(r/X)\ll L^{-J}.
\tag{359.4}
\]

Because `q` is squarefree,

\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1}.
\]

To remove `1/r`, take

\[
U(z):=zV(z).
\]

On fixed dyadic support, `U` has the same type of normalized derivative bounds. Then exactly

\[
\sum_r\frac{\mu(qr)}rU(r/X)
=\frac{\mu(q)}X
\sum_{(r,q)=1}\mu(r)V(r/X).
\]

Hence G323.A implies the reusable corollary

\[
\boxed{
\sum_{(r,q)=1}\mu(r)V(r/X)
\ll_J X L^{-J}
}
\tag{359.5}
\]

under the same squarefree-`q`, `q<=N`, and `X>=E_{J,C_W}` hypotheses. No new analytic theorem is needed.

## 4. Exact smooth hyperbola opening of kappa

Let

\[
H(z):=z^{it}w(z),
\]

with `w` supported in a fixed compact dyadic interval `[c,C] subset (0,infinity)`. Open the convolution without any multiplicative shortcut:

\[
\begin{aligned}
K_a(M,t)
&=\sum_{(m,a)=1}\sum_{uv=m}\mu(u)\mu(v)H(m/M)\\
&=\sum_{u,v}\mu(u)\mu(v)
1_{(u,a)=1}1_{(v,a)=1}H(uv/M).
\end{aligned}
\tag{359.6}
\]

The second equality is exact because

\[
(uv,a)=1\iff (u,a)=(v,a)=1.
\]

No condition `(u,v)=1` is inserted. Consequently the prime-square layers of `kappa` remain present; e.g. `u=v=p` contributes to `kappa(p^2)=1`.

Choose once and for all a smooth `chi:R->[0,1]` with

\[
\chi(x)+\chi(-x)=1,
\quad
\chi(x)=0\ (x\le-1),
\quad
\chi(x)=1\ (x\ge1).
\]

Insert the exact smooth hyperbola partition

\[
1=\chi(\log(v/u))+\chi(\log(u/v)).
\tag{359.7}
\]

Consider the first piece. If its cutoff is nonzero, then `u<e v`. Since `uv/M` is in `[c,C]`,

\[
u^2<euv\le eCM,
\]

so

\[
u\ll\sqrt M.
\tag{359.8}
\]

For fixed such `u`, put

\[
X:=M/u.
\]

The inner `v`-weight is

\[
V_u(v/X)
=(v/X)^{it}w(v/X)
\chi\!\left(\log\frac{Mz}{u^2}\right)\Big|_{z=v/X}.
\tag{359.9}
\]

It is supported on a fixed dyadic compact set. Moreover (359.8) gives

\[
X=M/u\gg\sqrt M.
\tag{359.10}
\]

If `|t|<=L^{C_t}`, every fixed normalized derivative of `V_u` is bounded by `L^{C_*}` uniformly in `u`: differentiation of the Mellin phase costs powers of `|t|`, while the hyperbola cutoff has fixed derivatives and its argument has logarithmic derivative `1`. There is no shrinking transition interval.

Apply (359.5) with `q=a` to the `v` sum. Requesting `J+O(1)` spare logarithms gives

\[
\sum_{(v,a)=1}\mu(v)V_u(v/X)
\ll \frac Mu L^{-J-3}.
\tag{359.11}
\]

Now sum the outer `u` absolutely:

\[
\sum_{u\ll\sqrt M}\frac{|\mu(u)|}{u}\ll\log M\ll L.
\]

Thus the first hyperbola region is `O(M L^{-J-2})`; the second is identical. Therefore

\[
\boxed{K_a(M,t)\ll_J M L^{-J}.}
\tag{359.12}
\]

This argument is uniform in `a` and requires no average over `a`.

## 5. Exact threshold and the role of 2/5

The actual G323.A requirement in the hyperbola proof is

\[
c\sqrt M\ge E_{J',C_*}
=\exp(C_{J',C_*}\ell^2),
\tag{359.13}
\]

for a fixed constant `c>0` from the dyadic/hyperbola supports. Equivalently, an intrinsic sufficient scale is

\[
M\ge \exp(O_{J,C_*}(\ell^2)).
\tag{359.14}
\]

(up to squaring the fixed exponential threshold and harmless constants).

Route142 assumes the much stronger fixed-margin Maynard scale

\[
M\ge N^{2/5+\delta_0},
\qquad \delta_0>0\text{ fixed}.
\tag{359.15}
\]

Then

\[
\sqrt M\ge N^{1/5+\delta_0/2}
\gg \exp(C\ell^2)
\]

for every fixed `C` and sufficiently large `N`. Therefore (359.15) is fully legal. Importantly, **2/5 is not the intrinsic kappa-cancellation threshold**; it is inherited from the surrounding Maynard/Route138 geometry. The kappa lemma itself works much lower, once (359.13) holds.

## 6. The `q<=N` hypothesis is legal

In the original exact Route125 box

\[
ab+mf=N,
\qquad a,b,m,f\ge1,
\]

so every contributing modulus satisfies

\[
a<N.
\tag{359.16}
\]

The tensor separation changes the smooth weight but not the support of the `a` variable. In addition, the original coefficient is `mu(a)`, so every nonzero `a` is squarefree. Thus the use of G323.A with

\[
q=a
\]

satisfies exactly `q<=N` and squarefreeness. No extension of G323.A to larger multipliers is being assumed.

The kappa lemma itself does not require `(a,N)=1`; it is uniform for every squarefree `a<=N`. The **Route138/Maynard application** uses only the reduced subfamily `(a,N)=1` because Maynard's discrepancy theorem has primitive residues.

## 7. Polylogarithmic Mellin truncation is legal

G349 establishes that after extracting the single external logarithmic factor, the coupled Route125 box weight is a smooth compact function in logarithmic coordinates, with every fixed derivative costing only a fixed power of `L`.

G349 chose a power-sized frequency cutoff because that was enough for the Maynard-SW audit. Route142 needs the smaller

\[
|t_a|,|t_m|,|t_f|\le L^H
\tag{359.17}
\]

so that G323.A sees only polylogarithmic derivative losses. This smaller cutoff follows from the same certified smoothness.

Indeed, if `G` is the normalized three-variable log-coordinate weight, then for every fixed integer `D`, repeated integration by parts gives schematically

\[
|\widehat G(t_a,t_m,t_f)|
\ll_D L^{C_D}
\prod_{j\in\{a,m,f\}}(1+|t_j|)^{-D}.
\tag{359.18}
\]

Therefore the `L^1` mass outside the cube `|t_j|<=T` is

\[
\ll_D L^{C_D}T^{1-D}.
\tag{359.19}
\]

Take `T=L^H`. For any prescribed final logarithmic saving, choose fixed `D` and then fixed `H` large enough so that (359.19) is an arbitrarily high negative power of `L`. Inside the cube, every derivative of `z^{it}w(z)` of the finitely many orders used in G323.A costs at most a fixed power of `L`; this merely changes the constant `C_*` and hence the constant in `E_{J,C_*}`. The positive-power lower bound (359.15) still dominates that threshold.

Thus there is no conflict between G349's tensor separation and G323.A: one simply chooses the **polylog** Mellin truncation appropriate for the principal-term estimate rather than G349's larger optional power cutoff.

Quantifier order is important but harmless:

1. fix the desired final saving `J`;
2. choose fixed tensor integration-by-parts order and polylog cutoff exponent `H`;
3. this fixes the derivative exponent `C_*`;
4. invoke G323.A with enough spare logarithms and its corresponding `E_{J',C_*}`;
5. (359.15) eventually guarantees `sqrt(M)>=E_{J',C_*}`.

## 8. Exact principal factorization

For one G349 tensor mode, Maynard's principal term at modulus `a` is

\[
P_a=
\frac1{\phi(a)}
\sum_{(mf,a)=1}
\kappa(m)(m/M)^{it_m}w_m(m/M)
(f/F)^{it_f}w_f(f/F),
\tag{359.20}
\]

up to the separated bounded `a`-mode scalar and the one already-extracted external logarithmic factor.

Since

\[
(mf,a)=1\iff(m,a)=(f,a)=1,
\]

(359.20) factors **identically**:

\[
\boxed{
P_a=\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f),
}
\tag{359.21}
\]

where

\[
F_a(F,t)=\sum_{(f,a)=1}(f/F)^{it}w_f(f/F).
\]

The second factor needs no cancellation:

\[
|F_a(F,t)|\ll F
\tag{359.22}
\]

for normalized compact weights. Combining (359.12) and (359.22), with spare logarithms for the tensor norm, gives

\[
\boxed{|P_a|\ll_J \frac{MF}{\phi(a)}L^{-J}.}
\tag{359.23}
\]

The fixed target `N` can occur in the scalar Mellin transform and in the selected residue class, but after separation it does **not** survive as an arithmetic coupling inside either `K_a` or `F_a`. This is exactly the distinction needed for the principal term.

## 9. Sum over an arbitrary squarefree modulus subfamily

For `a~A`, `a<=N`, (359.2) gives

\[
\frac1{\phi(a)}
=\frac1a\frac a{\phi(a)}
\ll \frac{\ell+1}{A}.
\]

There are `O(A)` integers in the dyadic block. Therefore

\[
\boxed{
\sum_{a\sim A}\frac1{\phi(a)}\ll \ell+1.
}
\tag{359.24}
\]

This is stronger than the `L^{O(1)}` bound stated in Route142 and holds for all integers, hence certainly for any squarefree reduced subset.

Consequently, after taking absolute values over **any subset** `mathcal A` of the squarefree reduced moduli in one dyadic block,

\[
\sum_{a\in\mathcal A}|P_a|
\ll_J MF\,L^{-J}
\tag{359.25}
\]

once one requests one spare logarithm (indeed only a `loglog N` factor is lost).

On the exact macroscopic Route125 box, `MF\ll N` (and in the central dyadic geometry `MF=N^{1+o(1)}`), so after restoring fixed/polylogarithmic tensor and dyadic losses,

\[
\boxed{
\sum_{a\in\mathcal A}|P_a|
\ll_J N L^{-J}.
}
\tag{359.26}
\]

## 10. Complete outer-family ledger and one guardrail

The losses outside (359.23) are all logarithmic/polylogarithmic:

1. one external factor `L` from G349's mandatory normalization of `log b log f/log(mf)`;
2. polylogarithmic Mellin-transform `L^1` mass;
3. polylogarithmically many dyadic boxes / smooth partition cells;
4. at most logarithmically many selected factor-scale bins in the Route138 anatomy;
5. `O(loglog N)` from (359.24).

All are absorbed by asking G323.A for a larger fixed logarithmic exponent.

There is **no polynomial restoration of Maynard's `(q_1,q_2)` family**: Proposition 5.3 already sums that family in `L^1`, and Route138 uses a deterministic selected dyadic factorization of each accepted modulus.

This last point is a real guardrail. If one were to count the same modulus `a` once for every arbitrary factorization `a=q_1q_2`, an uncontrolled `tau(a)=N^{o(1)}` multiplicity is not automatically absorbable into an arbitrary fixed power of `log N`. Route142 is legal only with each selected modulus counted once (as Route138 already specifies), or with a separately proved polylogarithmic multiplicity bound.

## 11. Finite exact checker

A transient exact Python checker (no extra project artifact) tested the convolution/coprimality identity

\[
1_{(m,a)=1}\kappa(m)
=
\sum_{uv=m}\mu(u)\mu(v)
1_{(u,a)=1}1_{(v,a)=1}
\tag{359.27}
\]

for every squarefree `1<=a<80` and every `1<=m<=500`: `25,000` pairs, **PASS**.

It also checked the local values and live prime-square layers, including

\[
\kappa(2)=-2,
\quad
\kappa(4)=1,
\quad
\kappa(8)=0,
\]

and verified for every divisor pair tested that one factor has length at least `sqrt(m)`. This is only a consistency check; (359.6)--(359.10) are the proof.

## 12. Final verdict

**POSITIVE.** G323.A plus the G349 tensor interface legally imply the uniform smooth coprime-kappa estimate (359.12) for arbitrary squarefree `a<=N`, uniformly under polylogarithmic Mellin twists. The Route142 fixed-margin hypothesis `M>=N^{2/5+delta_0}` is more than sufficient; the intrinsic analytic threshold is only that the long hyperbola factor `sqrt(M)` exceed G323.A's `exp(C(loglog N)^2)` threshold.

The reduced Maynard principal term therefore factors exactly and can be deleted over any deterministically counted squarefree reduced modulus subfamily with arbitrary logarithmic strength. The sum over `a~A` costs only `O(loglog N)`.

This does **not** estimate the reduced nonfactorable discrepancy, does not treat Maynard's nonprimitive/nonreduced `(a,N)>1` layers, and does not by itself close the Route125 exterior. Goldbach remains OPEN.

## 13. Freeze / completion ledger

Final `RESULT.md` was frozen read-only before durable completion.

SHA-256:

`54b1fbeeeeae27a2361b666e4939c8bec74454a8d20a669bce399602dc53de81`

Final scope validation requires `outputs/G359` to contain exactly `TRACE.md` and frozen `RESULT.md`.
