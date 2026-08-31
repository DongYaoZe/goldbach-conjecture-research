# G539 TRACE — direct attack on the heavy H4 d=1 layer

Date: 2026-08-31
Durable child: `goldbach-g539-260831`
Logical session: `s_57589262969859d99c6d813c`
Active run: `r_9c79ff81a19d1c88bead05c2`

## 0. Scope / blindness / protocol

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G539.md`;
- `synthesis/PARENT_ROUTE_183_hostile_certified_H4_residual_n_full_pre_sqrt_map.md`;
- `synthesis/PARENT_ROUTE_208_exact_H4_Route195_integration.md`;
- `synthesis/PARENT_ROUTE_212_H4_beyond_joint_root_bulk_obstruction.md`;
- `synthesis/PARENT_ROUTE_219_H4_critical_outer_convolution_map.md`;
- `synthesis/PARENT_ROUTE_226_H4_I30_wave19_frontier.md`;
- `outputs/G479/RESULT.md`, `outputs/G499/RESULT.md`, `outputs/G500/RESULT.md`, `outputs/G520/RESULT.md` and the exact d-layer calculations in `outputs/G520/TRACE.md`.

G539 is not marked as a blind duplicate. No sibling result was treated as theorem authority without re-deriving the G539 algebra below. Fixed adversarial target `C` is preserved throughout. No target averaging is introduced. No Lean/lake command and no push.

Primary theorem sources independently inspected for the requested interfaces:

1. Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915, especially Theorem 1.1 and Theorems 2.1–2.2.
2. Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969v2 / QJM.
3. Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117v2.
4. Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, 26 Aug 2026.
5. Targeted current search through 31 Aug 2026 for a stronger pointwise reflected Liouville/Möbius theorem; no stronger unconditional fixed-target quantitative reflected theorem was located.

## 1. Exact H4 d=1 packet

Route219/226 give the normalized beyond-joint-root bulk

\[
\mathcal S=
\sum_{k\asymp K}(\log k)
\sum_{u\asymp X}\mu(u)
\sum_{\substack{E\asymp Q,\ n\asymp Y\\ kE+Bun=C}}
\mu(E)\mu(n)W(k,E,u,n),
\tag{1.1}
\]

with

\[
K\asymp C/Q,\qquad BXY\asymp C,
\qquad X,B=N^{o(1)},
\tag{1.2}
\]

and all inherited H4 smooth/support/coprimality selectors contained in `W`.

For a fixed `(u,k)` define

\[
d=(Bu,k),\quad a=Bu/d,\quad b=k/d,\quad C'=C/d.
\]

The G539 layer is exactly

\[
\boxed{d=1\iff(Bu,k)=1.}
\tag{1.3}
\]

Hence its determinant is not merely large:

\[
\boxed{\Delta=C.}
\tag{1.4}
\]

If one solution `(E_0,n_0)` exists then all solutions are

\[
E=E_0-Bu\,t,\qquad n=n_0+k t,
\tag{1.5}
\]

and on a generic bulk box

\[
T_{u,k}\asymp\min(Q/(Bu),Y/k)\asymp Q/(BX).
\tag{1.6}
\]

The exact signed fiber is therefore

\[
\boxed{
\mu(u)(\log k)
\sum_{t\in I_{u,k}}
\mu(E_0-Bu t)\mu(n_0+k t)W_{u,k}(t),
\quad (Bu,k)=1.
}
\tag{1.7}
\]

No principal term has been deleted.

## 2. Heavy mass and dyadic count

For `d=1`, the dyadic `(u,k)` density is

\[
\delta_B=
\prod_{p\mid B}(1-p^{-1})
\prod_{p\nmid B}(1-p^{-2})
=
\frac1{\zeta(2)}\prod_{p\mid B}\frac1{1+1/p}.
\tag{2.1}
\]

Thus

\[
\#\{u\asymp X,k\asymp K:(Bu,k)=1\}
\asymp \delta_B XK
\tag{2.2}
\]

on ordinary macroscopic smooth boxes, and multiplying by (1.6) gives

\[
\boxed{
\mathfrak M_1^{abs}\asymp
\delta_B XK\frac{Q}{BX}
\asymp \delta_B XY.
}
\tag{2.3}
\]

Even for very composite subpower `B`, `delta_B` is only Euler/loglog-small, not `L^{-A}` for arbitrary `A`. This is a support statement, not a lower bound on the signed sum.

## 3. Exact reflected Liouville form on every d=1 fiber

On nonzero Möbius support,

\[
\mu(E)\mu(n)=\lambda(E)\lambda(n)\mu^2(E)\mu^2(n).
\]

Put

\[
x=Bu\,n,\qquad C-x=kE.
\]

Complete multiplicativity gives the exact identity

\[
\lambda(E)\lambda(n)
=\lambda(Buk)\lambda(x)\lambda(C-x).
\tag{3.1}
\]

Multiplying the outer `mu(u)` and using `mu(u)lambda(u)=mu(u)^2` on nonzero support,

\[
\boxed{
\mu(u)\mu(E)\mu(n)
=
\lambda(B)\mu^2(u)\lambda(k)
\lambda(x)\lambda(C-x)
\mu^2(E)\mu^2(n).
}
\tag{3.2}
\]

Thus the d=1 layer is literally a **weighted reflected Liouville correlation at the single fixed target C**, with:

- sparse multiplicative support `x=Bu n`;
- squarefree selectors on `u,n,E`;
- the factorization selector `C-x=kE`, `k~K,E~Q`;
- coprime projector `(Bu,k)=1`;
- weight `lambda(k) log k` plus the smooth H4 tensor.

This is stronger and cleaner than describing d=1 as merely a growing-coefficient Chowla fiber. It also explains exactly why a theorem for the whole unweighted reflected convolution cannot be assigned componentwise.

## 4. Exact coprime prime-projector identity

This is the main new G539 algebraic lemma.

For positive integers `q,m` define

\[
\mathcal P_q(m):=
\sum_{\substack{kE=m\\(k,q)=1}}
\mu(E)\log k.
\tag{4.1}
\]

Insert

\[
1_{(k,q)=1}=\sum_{r\mid(k,q)}\mu(r).
\]

Writing `k=rk'` gives

\[
\begin{aligned}
\mathcal P_q(m)
&=\sum_{r\mid(q,m)}\mu(r)
\sum_{k'E=m/r}\mu(E)(\log r+\log k')\\
&=\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+1_{m\mid q}\mu(m)\log m.
\end{aligned}
\tag{4.2}
\]

Therefore

\[
\boxed{
\mathcal P_q(m)=
\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+1_{m\mid q}\mu(m)\log m.
}
\tag{4.3}
\]

The identity was independently checked for every `1<=q<50`, `1<=m<100`; the maximal floating residual was below `9e-16`.

In the H4 equation take

\[
q=Bu,\qquad m=C-Bun.
\]

Then exactly

\[
(q,m)=(q,C),
\tag{4.4}
\]

so after **complete** `(k,E)` reassembly the d=1 projector becomes

\[
\boxed{
\mathcal P_{Bu}(C-Bun)
=
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\!\left(\frac C r-\frac{Bu}{r}n\right)
+\mathcal B_{u,n},
}
\tag{4.5}
\]

where

\[
\mathcal B_{u,n}
=1_{C-Bun\mid Bu}\mu(C-Bun)\log(C-Bun).
\tag{4.6}
\]

On the ordinary H4 bulk `C/(Bu)~Y` with a strict long-`Y` margin, `C-Bun~C` while `Bu~BX`, hence the atom (4.6) is absent; if an endpoint state does not guarantee this, (4.6) must be retained rather than silently discarded.

In particular, on the coprime sublayer `(Bu,C)=1`, complete reassembly is exactly

\[
\boxed{
\mathcal P_{Bu}(C-Bun)=\Lambda(C-Bun)
}
\tag{4.7}
\]

(up to the explicit boundary atom if present).

Thus the completed d=1 object is a finite divisor combination of fixed-target affine Möbius–prime correlations

\[
\boxed{
\sum_u\mu(u)
\sum_n\mu(n)
\Lambda\!\left(\frac C r-\frac{Bu}{r}n\right),
\qquad r\mid(Bu,C),
}
\tag{4.8}
\]

with the exact H4 selectors restored.

### Critical component warning

The actual Route226 bulk has `k~K`, `E~Q`. Define the truncated projector

\[
\mathcal P_{q;K,Q}(m)=
\sum_{\substack{kE=m\\k\asymp K,E\asymp Q\\(k,q)=1}}
\mu(E)(\log k)w_K(k)w_Q(E).
\tag{4.9}
\]

A complete smooth partition over all `(K,Q)` cells reconstructs (4.3). A single dyadic `Q` cell does **not** equal the prime weight. Therefore cancellation of the completed prime convolution cannot be assigned to one factor cell. This is the exact component-vs-whole fence required by G539.

## 5. Titchmarsh divisor methods

Assing–Blomer–Li Theorem 1.1 proves, uniformly in long positive/negative shifts, an asymptotic for

\[
\sum\Lambda(n)\tau(\sigma n+f)
\]

with `O_A(X log^{-A}X)` error. Their Theorem 2.2 replaces `tau` by a convolution of two fixed small-conductor Dirichlet characters. Theorem 2.1 is a powerful averaged prime-AP discrepancy theorem.

None is a black-box theorem for (4.8): the second coefficient is a localized Möbius or localized `mu*mu` factorization packet, with slope `Bu/r` and the fixed intercept `C/r`. Replacing it by `tau` destroys both signs. Opening it gives exactly the fixed-target Möbius–prime problem rather than the divisor/character coefficient class printed in ABL.

The auxiliary arbitrary sequences in the Kloosterman stage of ABL occur after transformations/Cauchy; they do not state the pre-Cauchy signed theorem needed here.

Verdict: **Titchmarsh analogy is structurally exact on the prime side but no source theorem accepts the H4 coefficient class.**

## 6. Fixed-shift Möbius–prime correlation

Lichtman's source explicitly describes

\[
\sum_{p\le x}\mu(p+h)=o(\pi(x))
\]

for each fixed `h>0` as the folklore fixed-shift conjecture and proves it only on average over `h` (under a growing shift-window condition).

The simplest completed G539 coprime face already contains

\[
\sum_n\mu(n)\Lambda(C-Bu n).
\tag{6.1}
\]

Even the slope-one model `B=u=1` is

\[
\sum_{n<C}\mu(n)\Lambda(C-n),
\tag{6.2}
\]

a reflected prime–Möbius correlation with the shift/intercept tied to the growing endpoint `C`, not a fixed `h` as `x->infinity`. Lichtman's shift average cannot be manufactured from the subpower `u` family because changing `u` changes the slope, not an additive translation, while `C` remains fixed.

Verdict: **no fixed-target theorem attachment.**

## 7. Circle method

On the coprime completed face, grouping `r=un` gives schematically

\[
\sum_{Br+m=C}A_X(r)\Lambda(m),
\qquad
A_X(r)=\sum_{un=r}\mu(u)\mu(n)w(u,n).
\tag{7.1}
\]

The exact circle representation is the `C`-th coefficient of

\[
F_B(\alpha)S_\Lambda(\alpha),
\quad
F_B(\alpha)=\sum_{u\asymp X,n\asymp Y}
\mu(u)\mu(n)w(u,n)e(Bun\alpha).
\tag{7.2}
\]

The Möbius factor has strong one-variable Fourier cancellation on long blocks, so standard major arcs do not create a new principal term for it. The obstacle is the minor product.

Parseval gives, with divisor-weight losses only,

\[
\|F_B\|_2^2\ll XY L^{O(1)},
\qquad
\|S_\Lambda\|_2^2\asymp C\log C.
\]

Hence raw Cauchy gives

\[
\boxed{
|\mathcal S_{1,\rm comp}|
\ll (XY\,C)^{1/2}L^{O(1)}
\asymp XY\sqrt{B}\,L^{O(1)},
}
\tag{7.3}
\]

because `C~BXY`. This is critical/worse, not `XY L^{-A}`. Using a Davenport-type `L^infinity` bound for one Möbius polynomial against an `L^1` prime norm loses a positive square-root scale and is worse.

Thus ordinary circle norms do not delete d=1. A successful circle method would need a genuinely coupled minor estimate, essentially (6.1)/(7.1), not separated norms.

## 8. Dispersion / Kloosterman

Dispersion in `E`, `n`, or the product variable can create reciprocal/Kloosterman phases, but the heavy d=1 diagonal has natural size `XY` by (2.3). A first Cauchy that turns either Möbius family into an energy has already spent the sign whose cancellation is needed to beat that diagonal by arbitrary logs.

The current Kloosterman technology audited in the Route219 ancestry can improve transformed off-diagonal pieces, but it does not estimate the original signed d=1 component before this sign-spending step. The fixed numerator/determinant remains `C`.

Verdict: **no current pre-Cauchy dispersion theorem found; first diagonal is already at the target scale.**

## 9. Modern reflected Liouville theorems

Mangerel proves for every sufficiently large fixed target `M`

\[
\left|\sum_{1\le x<M}\lambda(x)\lambda(M-x)\right|<M-1.
\tag{9.1}
\]

This is the correct fixed-sum, pointwise-target geometry. But G539 needs arbitrary-log cancellation in a strongly selected weighted component (3.2). The source itself notes that a quantitative strengthening `M-g(M)` with growing `g` would be a substantially stronger problem. Strict non-extremality of the complete unweighted convolution gives no cancellation assignable to the squarefree/factorization/coprime d=1 component.

Guo v3 is quantitatively much stronger but logarithmically weighted and translation-oriented. Its arbitrary-1-bounded-second-sequence Theorem 1.3 can encode reflection only after averaging the translation variable; under the reversal encoding that is an average over reflected targets. G539 has the single adversarial target `C`, so the required averaging resource is absent. Guo also explicitly records that ordinary fixed-shift two-point Chowla remains open even at shift one.

A current search through 31 Aug 2026 found no unconditional theorem superseding Mangerel with `M log^{-A}M` (or even `o(M)`) pointwise reflected cancellation for all targets.

Verdict: **correct geometry exists only at insufficient quantitative/component strength; strong quantitative theorems have the wrong fixed-target quantifier.**

## 10. What is actually gained by isolating d=1

G539 does not prove an H4 deletion, but it replaces the generic Route226 target (a weighted divisor family) by one much sharper single-target theorem interface.

For d=1 the determinant is exactly `C`, and complete coprime divisor reassembly is the explicit prime projector (4.3). Therefore a sufficient d=1 theorem can be stated without any target-divisor averaging:

> For every populated exact H4 d=1 tensor, fixed adversarial `C`, `B,X=N^{o(1)}`, `KQ~C`, prove
> \[
> \sum_{\substack{u\asymp X,k\asymp K\\(Bu,k)=1}}
> \mu(u)\log k
> \sum_{\substack{E\asymp Q,n\asymp Y\\kE+Bun=C}}
> \mu(E)\mu(n)W
> \ll_A XYL^{-A}.
> \tag{10.1}
> \]

A stronger but cleaner completed version is the divisor-corrected Möbius–prime theorem obtained from (4.5):

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\!\left(\frac C r-\frac{Bu}{r}n\right)W_{u,n,r}
\ll_A XYL^{-A},
}
\tag{10.2}
\]

with the explicit boundary atom retained when supported.

The completed theorem is not automatically equivalent to a single dyadic Q component: a legal proof must either establish (10.1) directly or show how cancellation in (10.2) can be localized/reassembled without assigning cross-Q cancellation to one cell.

## 11. Hostile classification

- d=1 determinant `Delta=C`: **proved exact algebra**.
- d=1 natural mass `~delta_B XY`: **proved/inherited Euler-density count; signed size not asserted**.
- exact reflected Liouville identity (3.2): **proved exact algebra**.
- coprime prime projector (4.3): **proved exact algebra and finite-checked**.
- H4 reduction (4.5) using `(Bu,C-Bun)=(Bu,C)`: **proved exact algebra**.
- coprime completed face becomes `Lambda(C-Bun)`: **proved exact algebra, subject to the explicit endpoint atom**.
- one dyadic `(K,Q)` component equals the full prime projector: **false**.
- ABL Titchmarsh theorem directly estimates the d=1 coefficient: **no, wrong second coefficient class**.
- Lichtman fixed-shift result closes (6.1): **no; source is shift-averaged and G539 has a growing fixed intercept/slope family**.
- ordinary circle/Parseval produces arbitrary-log saving: **no; diagonal/energy is critical**.
- current dispersion/Kloosterman theorem preserves both signs before the first critical Cauchy: **none found**.
- Mangerel reflected theorem deletes the component: **no; whole-sum strict non-extremality only**.
- Guo v3 gives the fixed target: **no; strong reflection encoding spends a target/shift average**.
- new unconditional d=1 H4 deletion: **NOT PROVED**.
- sharp new component interface: **(10.1), or the completed prime-projector form (10.2) with localization fidelity**.
- Goldbach conjecture: **OPEN**.

## 12. Source URLs

- https://arxiv.org/html/2005.13915v1
- https://arxiv.org/html/2009.08969v2
- https://arxiv.org/html/2404.12117v2
- https://arxiv.org/html/2608.23500v3

No Lean/lake. No push. All writes are under `outputs/G539`.

## 13. Completion hash

RESULT.md SHA-256: `17b43ed63e971b035700aa5b0b53adf3e81b5bb7b9e4230319f242cfc473ac6d`

