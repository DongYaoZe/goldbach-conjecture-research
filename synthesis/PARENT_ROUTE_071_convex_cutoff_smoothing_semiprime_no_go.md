# Parent Route 071 — convex cutoff smoothing: exact coefficient formula and a semiprime pointwise no-go

Date: 2026-08-29

Status: **promoted after G129 independent audit. Convex/smooth cutoff averaging is an exact representation theorem but does not improve the invariant semiprime or pure-parity Omega3 cells. No Goldbach closure.**

## 1. Convex averaging is legal

Let `nu` be a finite probability measure on admissible fixed-power cutoffs
\[
\alpha_\eta=N^\eta,\qquad 0<\eta<1/2,
\]
for which the G119/G120 low-side, mean, and nonprimitive estimates hold with arbitrary fixed logarithmic saving. Then alpha-invariance gives
\[
\mathcal E_\triangle(N)
=\int \mathcal E_\triangle(N;N^\eta)\,d\nu(\eta)
+O_A(N/\log^A N).
\]
Thus convex averaging changes the representation, not the global scalar.

Define the survival function
\[
F(t)=\nu\{\eta:\eta\ge t\}.
\]
It is monotone decreasing, takes values in `[0,1]`, and records the fraction of cutoffs which regard a divisor of exponent `t` as low.

## 2. Exact effective physical coefficient

For a squarefree composite `m`,
\[
\Lambda(m)=0,
\]
so
\[
W_{\rm high,N^\eta}(m)
=-W_{\rm low,N^\eta}(m)
=\sum_{d\mid m,\ d\le N^\eta}\mu(d)\log d.
\]
Averaging in eta gives the exact formula
\[
\boxed{
\overline W(m)
=\sum_{d\mid m}\mu(d)\log d\,
F\!\left(\frac{\log d}{\log N}\right).
}
\tag{2.1}
\]
Consequently the averaged full-centered bulk coefficient is
\[
\boxed{
\overline C_N(m)
=\overline W(m)+\mathfrak S(N)\mu(m)+o_A(\log^{-A}N).
}
\tag{2.2}
\]
The error is understood after the same globally negligible small/nonprimitive bookkeeping as G119/G120.

## 3. Main-scale semiprime formula

Let
\[
m=pq,\qquad p<q,
\]
with
\[
p=N^{\beta+o(1)},\qquad pq=N^{1+o(1)}.
\]
Assume the support of `nu` lies below `1/2` with fixed slack, so the large prime `q` lies above every cutoff in the main-scale cell. Then in (2.1) only the divisor `p` can contribute, and `mu(p)=-1`. Hence
\[
\boxed{
\overline W(pq)
=-F(\beta)\log p,
}
\tag{3.1}
\]
and since `mu(pq)=+1`,
\[
\boxed{
\overline C_N(pq)
=\mathfrak S(N)-\beta\log N\,F(\beta)+o(\log N).
}
\tag{3.2}
\]
This is the exact pointwise optimization law for the semiprime layer.

## 4. Fixed positive minimum cutoff cannot remove the semiprime survivor

Suppose the cutoff mixture is supported on
\[
\eta\ge\eta_{\min}>0.
\]
Then
\[
F(\beta)=1\qquad(0<\beta<\eta_{\min}).
\]
Taking any fixed `beta<eta_min` gives
\[
\overline C_N(pq)
=\mathfrak S(N)-\beta\log N+o(\log N)<0,
\]
because uniformly for even `N`
\[
\mathfrak S(N)\ll\log\log(3N).
\]
Thus every convex mixture of fixed-power cutoffs with a positive minimum exponent retains a macroscopic negative semiprime coefficient cell.

This does **not** prove that the aggregate contribution of that cell is large: simultaneous primality of `q` and `N-pq` remains an analytic question. It proves only that smoothing cannot create pointwise sign-definiteness.

## 5. Stronger no-go inside the currently certified admissible class

The smallest fully audited arbitrary-log cutoff from G106/G116 is
\[
\alpha_{\min}=\exp((\log\log N)^3),
\qquad
\eta_{\min}=\frac{(\log\log N)^3}{\log N}.
\]
Any convex mixture supported on cutoffs at least this large has
\[
F(\eta_{\min}/2)=1.
\]
Choose the semiprime small-factor exponent
\[
\beta=\frac{\eta_{\min}}2.
\]
Then
\[
\log p\sim\frac12(\log\log N)^3,
\]
whereas
\[
\mathfrak S(N)\ll\log\log N.
\]
Therefore
\[
\boxed{
\overline C_N(pq)
\le -\left(\frac12+o(1)\right)(\log\log N)^3<0.
}
\tag{5.1}
\]
So no convex combination **within the currently certified cutoff range** can pointwise erase all bad semiprime cells.

## 6. Necessary survival-function decay for pointwise semiprime positivity

Formula (3.2) shows that making every main-scale semiprime coefficient nonnegative would require
\[
\boxed{
F(\beta)
\le
\frac{\mathfrak S(N)+o(\log N)}{\beta\log N}
}
\tag{6.1}
\]
for every relevant `beta`.

Since `S(N)<<loglog N`, this forces substantial cutoff mass below exponents of order
\[
\frac{\log\log N}{\log N},
\]
i.e. at polylogarithmic rather than `exp((loglog N)^3)` scale. Such cutoffs lie outside the presently audited arbitrary-log coefficient infrastructure and, structurally, make the rough parity packet much denser.

Thus there is an exact tradeoff:

- keeping cutoffs in the proven G106/G116 range leaves derivative-sized semiprime cells;
- pushing enough cutoff mass lower to suppress those cells re-enters the dense rough-Mobius regime and requires new coefficient infrastructure as well as stronger parity cancellation.

## 7. Scope of the no-go

Route071 is deliberately pointwise. It does **not** rule out a convex mixture whose bad semiprime cells cancel in aggregate against Omega3/higher cells, nor does it rule out a mixture chosen specifically to fit a new signed theorem. Alpha-invariance in fact says such cross-cell compensation must exist at the identity level.

The correct use of smoothing is therefore theorem-interface optimization, not a claim that the convex combination itself breaks parity.

G129 is tasked with the stronger question: whether any finite mixture between the boundary-friendly `1/4^-` phase and the sign-friendly `1/3` phase improves the currently legal aggregate estimates, or whether an unavoidable cell persists after every available theorem is applied.

Goldbach remains open.

## 8. G129 stronger invariant-cell theorem

G129 independently proved the survival-kernel formula and found a second exact frozen family, stronger than the pointwise semiprime warning.

Let the cutoff distribution have support in `[eta_-,eta_+]` with `eta_->0`. Choose fixed `x,y>0` with
\[
x+y<\eta_- ,
\]
and a macroscopic squarefree cell
\[
p_1\asymp N^x,\qquad p_2\asymp N^y,
\qquad q\asymp N^{1-x-y},
\qquad p_1p_2q\asymp cN.
\]
Then every divisor of the smooth core `a=p_1p_2` lies below the minimum cutoff, while the large rough prime lies above the maximum cutoff. Consequently the averaged physical coefficient is exactly
\[
\overline W(p_1p_2q)=0,
\]
independently of the shape of `F`. Since `mu(p_1p_2q)=-1`,
\[
\boxed{
\overline C_N(p_1p_2q)=-\mathfrak S(N)+o(1).
}
\]
Thus convex averaging has **two algebraically invariant hostile families**:
\[
\overline C_N(pq)=\mathfrak S(N)-\log p+o(1)
\]
for a one-small-factor macroscopic semiprime below `eta_-`, and
\[
\overline C_N(p_1p_2q)=-\mathfrak S(N)+o(1)
\]
for a two-small-prime core times one large prime.

G129 also shows that putting positive mass at the endpoint `eta=1/3` is not convexly sign-safe: near-cubic Omega3 cells acquire an additional negative derivative proportional to that endpoint mass. Hence the sign advantage of the sharp `1/3` cutoff is tied to its own rough-support definition and does not interpolate monotonically.

Within the boundary-clean fixed-power regime `1/5<=eta_-<1/4`, minimizing only the invariant semiprime derivative floor pushes to `eta_-=1/5`, but the invariant pure-parity Omega3 family remains. Moving below `1/5` introduces further odd rough layers. This makes the cutoff choice a genuine Pareto tradeoff rather than an optimization problem with a hidden interior minimizer.

Therefore smoothing is best viewed as a convenient coordinate/gauge for future signed theorems. It does not provide any new distribution estimate by itself, and none of Route011/035/057, Chen/Wu, or the currently audited Maynard/Wright/ABL/Runbo interfaces closes both frozen families.
