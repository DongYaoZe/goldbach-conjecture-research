# G154 RESULT — adaptive subpower window survives, but Route084 is not near-optimal: the Rankin/Perron frontier gains a `log ell`

Date: 2026-08-29  
Durable child: `goldbach-g154-260829`  
Logical session: `s_f52aceee22a20572cf47d605`

## Executive verdict

Write
\[
L:=\log N,\qquad \ell:=\log\log(3N),\qquad
A_N:=\log\alpha,\qquad u:=\frac{L}{A_N}.
\]

The promoted cutoff `alpha=exp(ell^3)` is safe, but it is **far from maximal**. Route084 is correct that a much larger adaptive subpower cutoff is possible, and both of its concrete examples
\[
\alpha=N^{1/\ell^2},
\qquad
\alpha=N^{1/(\ell\log(3\ell))}
\]
pass the full hostile ledger. However, Route084's claimed all-orders Davenport frontier
\[
A_N=o(L/\ell)
\]
is only the frontier of its **fixed Rankin parameter**, not of the Rankin argument itself. Optimizing the same elementary smooth-divisor Rankin bound gives the wider sufficient all-orders condition
\[
\boxed{
\frac{u\log u}{\ell}\longrightarrow\infty,
\qquad u=L/A_N.
}
\tag{G154.1}
\]

The same optimization also repairs the apparent fixed-cutoff limitation in G150's rough-harmonic Perron argument: after choosing a shallower zero-free contour depending on the requested logarithmic saving, the removed-prime Euler product again leads to the scale `u log u`. Thus G150 does **not** force `A_N<<sqrt L`; that restriction came from using the unnecessarily deep classical `exp(-c sqrt L)` contour when only fixed logarithmic saving was needed.

The exact existing infrastructure requirements, before the rough-Mobius Fourier/rough-harmonic step, are summarized by
\[
\boxed{
\frac{A_N}{\ell^2}\to\infty
}
\tag{G154.2}
\]
from the G106/G116 zero-free coefficient families, together with the strongest physical upper condition
\[
\boxed{
\frac{L/2-2A_N}{\ell}\to\infty
}
\tag{G154.3}
\]
from G108's low-`k` moving-boundary support. The S1 Bombieri--Vinogradov condition, triangular mean, global nonprimitive packet, and repaired Route011 top blocks are weaker once (G154.2)--(G154.3) hold.

Because (G154.1) forces `u->infinity`, hence `A_N=o(L)`, it automatically gives enormous slack in (G154.3). Therefore a clean joint all-orders window is
\[
\boxed{
\frac{A_N}{\ell^2}\to\infty,
\qquad
\frac{(L/A_N)\log(L/A_N)}{\ell}\to\infty.
}
\tag{G154.4}
\]
Within the audited G106/G116 + elementary Rankin/Perron method, the second condition is the natural optimized upper scale. It is a **method frontier**, not a theorem that the actual rough-Mobius exponential sum must fail outside it.

A convenient near-frontier all-orders family is
\[
\boxed{
 u=\frac{\ell}{\log\ell}\,h(\ell),
\qquad
 A_N=\frac{L\log\ell}{\ell h(\ell)},
\qquad
 \alpha=N^{\log\ell/(\ell h(\ell))},
}
\tag{G154.5}
\]
where
\[
h(\ell)\to\infty,
\qquad
h(\ell)=o\!\left(\frac{L\log\ell}{\ell^3}\right),
\]
and, for the simple asymptotics below, one may take `log h=o(ell)`. Then (G154.1)--(G154.2) hold. No largest cutoff is attained because the all-orders quantifier forces an unbounded slack factor; (G154.5) is near-optimal up to that arbitrary slowly diverging factor for this method.

Route065's parity-tax law then changes. Its scale
\[
\mathcal P(\alpha)
\asymp \frac{L\log\log\alpha}{\log\alpha}
=u\log A_N
\]
gives, for (G154.5),
\[
\boxed{
\mathcal P(\alpha)
\asymp \frac{\ell^2 h(\ell)}{\log\ell},
\qquad
\mathcal D(\alpha)=\frac{L}{\log\alpha}
\asymp\frac{\ell h(\ell)}{\log\ell}.
}
\tag{G154.6}
\]
Route084's formula `P(alpha)~ell^2 h` is correct for its narrower parameterization `A_N=L/(ell h)`, but that family is **not** near-optimal after Rankin optimization.

If the architecture only needs one pre-budgeted fixed logarithmic saving `B_*`, the same calculation permits the borderline scale
\[
 u\asymp C_{B_*}\frac{\ell}{\log\ell},
\qquad
 A_N\asymp \frac{L\log\ell}{C_{B_*}\ell},
\tag{G154.7}
\]
with a sufficiently large fixed constant depending on the desired saving. The Route065 tax is then of order
\[
\boxed{C_{B_*}\ell^2/\log\ell}
\tag{G154.8}
\]
within its upper-sieve scale law. This corrects Route084's finite-accuracy candidate `C ell^2` by the same `log ell` factor.

The G148 mixed whole-packet transport from the adaptive cutoff to `N^(1/3)` also survives throughout (G154.4): the low-`k` annulus uses only the fixed upper cutoff `N^(1/3)`, and the high-`k` proof uses whole physical blocks whose only lower-cutoff dependence is through the already-controlled G106/G116 coefficient endpoints. The corresponding centered transport survives after restoring the separately controlled mean/nonprimitive terms. This remains **whole-packet transport only**.

Finally, none of this changes the Route070 fixed-target obstruction. G151/G152 already identify the remaining object as a coupled minor/pre-Cauchy fixed-`N` correlation; at theorem-facing level the hard geometry still contains
\[
\boxed{ab+pcd=N,}
\]
and even the fixed slice `p=3,c=1` retains a pointwise two-prime correlation. Enlarging `alpha` reduces the rough-density tax and improves one-variable Fourier information, but it does not supply the missing simultaneous-prime theorem. **Goldbach remains open.**

---

## 1. Quantifier convention

There are two distinct questions.

### All-orders cutoff

One single cutoff function `alpha(N)` is required to make every statement below valid with `O_A(N/L^A)` or `O_A(L^-A)` for **every fixed** `A>0`. Conditions such as
\[
A_N/\ell^2\to\infty
\]
are naturally forced by this quantifier.

### Pre-budgeted fixed accuracy

If a hypothetical final proof needs only one sufficiently large fixed saving exponent `B_*`, constants in the cutoff may depend on `B_*`. Borderline constant multiples then become legal. G154 records both regimes, but all claims labelled “joint window” use the stronger all-orders interpretation unless explicitly stated otherwise.

---

## 2. G106 coefficient families: exact lower scale

The independently reconstructed G106/G116 coefficient estimates have the common form
\[
\operatorname{poly}(\log R,\ell)
\exp(-c\sqrt{\log R}),
\qquad R\ge\alpha.
\tag{2.1}
\]
The worst endpoint is `R=alpha`, so the exponential is
\[
\exp(-c\sqrt{A_N}).
\]
To dominate `L^{-M}=exp(-M ell)` for every fixed `M`, with one cutoff function, it is sufficient that
\[
\frac{\sqrt{A_N}}\ell\to\infty.
\]
Conversely, for the displayed bound itself, if `sqrt(A_N)/ell` stays bounded, one can choose a fixed requested logarithmic exponent larger than the available exponential constant, so this estimate cannot furnish all orders. Thus the method-level all-orders threshold is
\[
\boxed{A_N/\ell^2\to\infty.}
\tag{2.2}
\]

For one requested exponent `M`, a cutoff
\[
\log R\ge C_M\ell^2
\tag{2.3}
\]
with a sufficiently large fixed `C_M` is enough. This quantitative observation is important for the triangular mean below: G116's old auxiliary threshold `exp(C_M ell^3)` is safe but needlessly large.

The primary-source distinction matters. Goldston--Yildirim's original Lemma 2.1 gives an `exp(-c sqrt(log R))` error under `log |k| << log R`; Huang--Li quote this in their coefficient setup. For the present growing target `k=N`, that literal hypothesis fails at a subpower `R`. G106's independent contour reconstruction and finite-`N` Euler-factor audit are therefore essential; G154 does not infer (2.2) by mechanically applying the original fixed-power statement.

---

## 3. Re-running every G116 cutoff occurrence

### 3.1 Crude `alpha L^C` terms

A term
\[
\alpha L^C
=\exp(A_N+C\ell)
\]
is `O_M(N/L^M)` for every fixed `M,C` precisely when the available gap satisfies
\[
\boxed{(L-A_N)/\ell\to\infty}
\tag{3.1}
\]
at the level of this crude comparison.

### 3.2 Global `K=N/alpha` nonprimitive packet

G116's crude global nonprimitive estimate is
\[
E_{\rm np}\ll (N/\alpha)L^C
=N\exp(-A_N+C\ell).
\]
For all fixed logarithmic orders this requires
\[
\boxed{A_N/\ell\to\infty.}
\tag{3.2}
\]
This is strictly weaker than the coefficient condition (2.2). G119/G120 later give more cutoff-robust global reorganizations, but G154 records the literal G116 requirement because the task explicitly asks for it.

### 3.3 Low-divisor S1: nonprimitive pairs

After truncating the squarefree variable at `b<=B=L^{b_M}`, G116 has
\[
E_{\rm np,S1}\ll \alpha B L^2.
\]
For a single cutoff to pay arbitrarily large fixed choices of `b_M` and the final saving exponent, this again asks for
\[
(L-A_N)/\ell\to\infty.
\tag{3.3}
\]

### 3.4 Low-divisor S1: the Bombieri--Vinogradov modulus

The progression modulus is
\[
q=[b^2,d]\le\alpha B^2.
\]
Classical maximal Bombieri--Vinogradov gives, for every requested fixed discrepancy saving, a fixed logarithmic loss `beta_M` and is applicable when
\[
\alpha B^2\le \frac{\sqrt N}{L^{\beta_M}}.
\]
Since `B=L^{b_M}`, the all-orders condition for the **existing S1 proof** is
\[
\boxed{
\frac{L/2-A_N}{\ell}\to\infty.
}
\tag{3.4}
\]
This also makes the condition `[b^2,d]<N` automatic and dominates (3.3).

The coefficient completion at the lower endpoint `R=alpha` simultaneously imposes (2.2). Hence the direct G116 S1 ledger is
\[
A_N/\ell^2\to\infty,
\qquad
(L/2-A_N)/\ell\to\infty.
\tag{3.5}
\]

### 3.5 Triangular mean: the factor `log(m/x_m)`

Exactly
\[
x_m=\left\lceil\frac m\alpha\right\rceil-1,
\]
and for `x_m>=1`,
\[
\log(m/x_m)\le A_N+O(1).
\tag{3.6}
\]
G116 specialized this to `ell^3+O(1)`. For a general admissible cutoff `A_N<=L`, this costs at most one fixed power of `L`; asking for one or two spare logarithmic powers in the coefficient estimate absorbs it. It creates no new asymptotic cutoff restriction.

### 3.6 Triangular mean: small `x_m`

G116 mechanically chose
\[
R_0=\exp(C_M\ell^3)
\]
because its fixed cutoff also had logarithm `ell^3`. If that auxiliary threshold is retained literally, the exceptional support
\[
x_m<R_0\Longrightarrow m<\alpha(R_0+1)
\]
would require
\[
\boxed{(L-A_N)/\ell^3\to\infty}
\tag{3.7}
\]
for one cutoff to pay every fixed `C_M` used in that proof.

This is a proof artifact, not a genuine coefficient threshold. By (2.3), for a requested saving `M` one may take instead
\[
R_M=\exp(C_M\ell^2).
\]
Then the same exact support argument only asks for
\[
\boxed{(L-A_N)/\ell^2\to\infty.}
\tag{3.8}
\]
The bulk coefficient estimate is unchanged. In the final joint regime below, even the wasteful (3.7) has enormous slack, so no theorem depends on this sharpening; it is recorded to answer the task's “first hidden upper bound” question honestly.

### 3.7 Repaired Route011 high-k/top blocks

For a block `H>=sqrt N L^{R(M)}`, put `D=N/H`. The physical interval is
\[
\alpha<d<D.
\]
If it is empty there is nothing to estimate. After the G44 repair the AP moduli are
\[
q=dgc^2\le DGC^2,
\]
so the BV range is controlled by `D<=sqrt N/L^R`, not by the size of the lower cutoff `alpha`.

The corrected top block `alpha<D<2alpha` contains
\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\}.
\]
Every coefficient cutoff is at least `alpha`. The `V_N` singular-series constants cancel before estimation, and `HR<=N` for `R=D` while `H alpha<N` in a nonempty top block. Thus the only new condition from the lower endpoint is again the coefficient condition (2.2). No hidden factor `H alpha` appears.

### 3.8 G116 ledger summary

For the existing proof components alone, the important conditions are:

| component | all-orders condition exposed by the proof |
|---|---|
| G106/G116 coefficient completion | `A_N/ell^2 -> infinity` |
| crude `alpha polylog` | `(L-A_N)/ell -> infinity` |
| global `K=N/alpha` nonprimitive | `A_N/ell -> infinity` |
| S1 nonprimitive pairs | `(L-A_N)/ell -> infinity` |
| S1 classical BV modulus | `(L/2-A_N)/ell -> infinity` |
| triangular `log(m/x_m)` | no new condition once `A_N<=L` |
| triangular small-x, literal old `R0=e^{C ell^3}` | `(L-A_N)/ell^3 -> infinity` |
| triangular small-x, optimized true coefficient threshold | `(L-A_N)/ell^2 -> infinity` |
| repaired Route011 top block | coefficient lower condition only; otherwise empty if `alpha>=D` |

In the intended subpower window the genuine lower constraint is (2.2), while S1 supplies the first important upper constraint (3.4).

---

## 4. G108 moving-boundary support gives the strongest infrastructure upper bound

For a selected small prime `p<=alpha`, G108's exact boundary incidence has
\[
\alpha/p<e\le\alpha,
\qquad d=pe\le\alpha^2.
\]
Below the Route011 high-`k` threshold
\[
K_{\rm BV}=\sqrt N L^R,
\]
the entire physical boundary is supported on
\[
m=dk\le\alpha^2\sqrt N L^R.
\]
For the physical packet one can count the original `(d,k)` incidences directly, enlarging the boundary set to `d<=alpha^2`, `k<K_BV`. Thus there is no divisor-function loss: after the explicit logarithmic weights the bound remains of the form
\[
N^{1/2}\alpha^2L^C.
\]
For one cutoff to make this `O_M(N/L^M)` for every fixed `M`, the exact scale condition from this argument is
\[
\boxed{
\frac{L/2-2A_N}{\ell}\to\infty,
}
\tag{4.1}
\]
or equivalently
\[
(L/4-A_N)/\ell\to\infty.
\]

This is stronger than the S1 upper condition (3.4). Therefore, including the full physical boundary bookkeeping requested by G154, the existing pre-Davenport infrastructure can be compressed to
\[
\boxed{
A_N/\ell^2\to\infty,
\qquad
(L/2-2A_N)/\ell\to\infty.
}
\tag{4.2}
\]
Every other G116 condition above follows with enormous slack from (4.2).

---

## 5. Independent Route082 audit: exact rough-Mobius convolution

Put
\[
a_y(n):=\mu(n)\mathbf1_{P^-(n)>y},
\qquad
h_y(d):=\mathbf1_{P^+(d)\le y}.
\]
The identity
\[
\boxed{a_y=h_y*\mu}
\tag{5.1}
\]
is exact coefficientwise. At a prime power `p^k`:

- if `p<=y`, the two nonzero Mobius exponents give `1-1=0`;
- if `p>y`, the only smooth divisor power is `1`, so the convolution equals `mu(p^k)`.

Hence
\[
A_y(X;\theta)
:=\sum_{n\le X}a_y(n)e(n\theta)
=
\sum_{\substack{d\le X\\P^+(d)\le y}}
\sum_{m\le X/d}\mu(m)e(dm\theta).
\tag{5.2}
\]

The imported theorem is the classical Davenport estimate, checked directly in Green--Tao's primary modern formulation:
\[
\sup_{\beta\in\mathbb R}
\left|\sum_{m\le M}\mu(m)e(m\beta)\right|
\ll_B M(\log M)^{-B}
\tag{5.3}
\]
for every fixed `B`.

---

## 6. Small smooth divisors never determine the upper cutoff

Split (5.2) at `d<=sqrt X`. On this range `M=X/d>=sqrt X`, so for `log X asymp L`, Davenport gives
\[
\ll_B \frac{X/d}{L^B}.
\]
Also
\[
\sum_{P^+(d)\le y}\frac1d
=\prod_{p\le y}(1-p^{-1})^{-1}
\ll\log(2y).
\]
For `y<=alpha` and every subpower cutoff under consideration, `log(2y)<=A_N+O(1)<=L+O(1)`. Therefore
\[
\text{small-}d\ll_B XL^{-B+1},
\]
and one simply asks Davenport for one extra fixed logarithmic power. No upper restriction on `A_N` below `L` comes from this part.

---

## 7. Optimizing the large-smooth-divisor Rankin tail

For `d>sqrt X`, use the trivial inner bound `X/d`. Let
\[
D:=\sqrt X,
\qquad
U:=\frac{\log D}{\log(2y)}.
\]
For a Rankin displacement
\[
\delta=\frac{\eta}{\log(2y)},
\qquad 0<\delta\le1/4,
\]
one has
\[
\sum_{\substack{d>D\\P^+(d)\le y}}\frac1d
\le
D^{-\delta}
\prod_{p\le y}(1-p^{-1+\delta})^{-1}.
\tag{7.1}
\]

The finite Euler product obeys the same elementary estimate used in G150/G153:
\[
\prod_{p\le y}(1-p^{-1+\delta})^{-1}
\ll
\log(2y)\exp\{C e^\eta\eta\}
\tag{7.2}
\]
for an absolute `C` in the needed range. Therefore the logarithm of the Rankin majorant is
\[
-U\eta+O(e^\eta\eta)+O(\log\log y).
\tag{7.3}
\]

### The literal Route082 parameter

Route082 takes `eta` to be an absolute constant. Then (7.3) gives saving `exp(-cU)`. Since `U asymp L/A_N=u` on macroscopic `X`, arbitrary fixed logarithmic saving follows from
\[
\frac u\ell\to\infty,
\]
which is Route084's condition `A_N=o(L/ell)`. This is **sufficient**.

### Optimized parameter

Take instead
\[
\eta=\tfrac12\log U
\]
for large `U`. Then
\[
e^\eta\eta\ll \sqrt U\log U,
\]
while
\[
U\eta=\tfrac12 U\log U.
\]
Thus the large-smooth tail is
\[
\boxed{
\ll
X\log(2y)
\exp\{-cU\log U\}
}
\tag{7.4}
\]
for some absolute `c>0` once `U` is large. Since `U asymp u`, (7.4) beats every fixed power `L^{-M}` whenever
\[
\boxed{u\log u/\ell\to\infty.}
\tag{7.5}
\]
This independently reproduces the optimization that appeared in the late G153 RESULT.

### What is and is not “necessary”

For the **specific fixed-eta Route082 proof**, `u/ell->infinity` is the natural all-orders condition, but it is not necessary once the Rankin parameter may depend on the requested fixed saving.

For the more general elementary majorant (7.3), optimizing `U eta-Ce^eta eta` gives at most a saving exponent of order `U log(2+U)`. Hence if
\[
U\log U=O(\ell),
\]
this Rankin-majorant family cannot certify `L^{-M}` simultaneously for arbitrarily large fixed `M`. In that method-level sense, (7.5) is the natural sharp scale up to constants/slack.

G154 does **not** claim that the actual rough-Mobius exponential sum must fail when (7.5) fails; a stronger smooth-number or cancellation theorem could in principle go farther.

---

## 8. G150 rough-harmonic major also extends to the optimized window

G150 studied
\[
H_p(X)=\sum_{\substack{c\le X\\P^-(c)>p}}\frac{\mu(c)}c
\]
through
\[
F_p(s)=\zeta(s)^{-1}\prod_{q\le p}(1-q^{-s})^{-1}.
\]
Its published audit used the classical deep displacement `delta asymp1/sqrt L`, which makes the finite removed-prime product harmless only when `log p<<sqrt L`. That is **not** an intrinsic cutoff restriction if the target is only a fixed logarithmic saving.

Let `p<=alpha`, `log X asymp L`, and put
\[
\delta=\frac\eta{A_N}.
\]
Then `delta log p<=eta`, and the same finite-product estimate gives
\[
\prod_{q\le p}(1-q^{-1+\delta})^{-1}
\ll
\log(2p)\exp\{C e^\eta\eta\}.
\tag{8.1}
\]
The left Perron contour contributes
\[
X^{-\delta}=\exp(-u\eta+o(u\eta)).
\]
Choose a truncation height
\[
T=L^{B_M}
\]
large enough for the requested fixed saving `M`. The classical zero-free region permits the shift provided
\[
\delta\ll 1/\log T\asymp1/\ell.
\tag{8.2}
\]
With `eta=(1/2)log u`, condition (8.2) is
\[
\frac{u\log u}{L}\ll\frac1\ell.
\tag{8.3}
\]
The coefficient lower bound (G154.2) implies this: indeed
\[
\frac{u\ell^2}{L}=\frac{\ell^2}{A_N}\to0,
\]
and `log u<=ell+O(1)`.

After the standard zeta/polylog and Perron-truncation losses, the logarithm of the bound again has the form
\[
-c u\log u+O(\sqrt u\log u)+O_M(\ell).
\]
Therefore
\[
\boxed{
H_p(X)=O_M(L^{-M})
}
\tag{8.4}
\]
uniformly for `p<=alpha`, `log X asymp L`, throughout the joint regime (G154.4).

This matters for architecture consistency: the enlarged cutoff does not destroy G150's fully recombined rough-harmonic major cancellation. As in G150, the statement is only for the **large cumulative hyperbolic endpoint**, includes `c=1`, and does not apply to shallow/fixed-depth `c` cutoffs.

---

## 9. Intersecting all regimes

The full infrastructure conditions from Sections 2--4 are
\[
A_N/\ell^2\to\infty,
\qquad
(L/2-2A_N)/\ell\to\infty.
\tag{9.1}
\]
The optimized rough-selector condition is
\[
u\log u/\ell\to\infty.
\tag{9.2}
\]
But (9.2) implies `u->infinity`, hence
\[
A_N/L=1/u\to0.
\]
Consequently the upper infrastructure condition in (9.1), and all weaker G116 upper conditions, become automatic. The clean joint all-orders sufficient window is therefore exactly the two-sided scale statement
\[
\boxed{
A_N/\ell^2\to\infty,
\qquad
u\log u/\ell\to\infty,
\qquad u=L/A_N.
}
\tag{9.3}
\]

This is broader than Route084's candidate window
\[
ell^2\omega(1)<<A_N<<L/(\ell\omega(1)).
\]
That older window remains a perfectly safe subset.

---

## 10. The two explicit Route084 cutoffs both pass

### 10.1 `alpha=N^{1/ell^2}`

Here
\[
A_N=L/\ell^2,
\qquad
u=\ell^2.
\]
Then
\[
\frac{A_N}{\ell^2}=\frac{L}{\ell^4}\to\infty,
\]
while
\[
\frac{u\log u}{\ell}
=2\ell\log\ell\to\infty.
\]
Also `A_N=o(L)`, so S1 BV, G108 boundary support, triangular exceptions, global nonprimitive terms, and the top-block formulas all have huge slack.

### 10.2 `alpha=N^{1/(ell log(3ell))}`

Here
\[
A_N=\frac{L}{\ell\log(3\ell)},
\qquad
u=\ell\log(3\ell).
\]
Then
\[
\frac{A_N}{\ell^2}
=\frac{L}{\ell^3\log(3\ell)}\to\infty,
\]
and
\[
\frac{u\log u}{\ell}
=\log(3\ell)\,\log(\ell\log(3\ell))
\to\infty.
\]
Thus this larger concrete cutoff also passes comfortably.

Neither is close to the optimized frontier (G154.5).

---

## 11. Near-optimal all-orders cutoff inside this method

The condition
\[
u\log u/\ell\to\infty
\]
asks for `u` to be just larger, by an unbounded factor, than the implicit solution of
\[
u\log u\asymp\ell.
\]
That solution has scale
\[
u\asymp\frac\ell{\log\ell}.
\]
Hence take
\[
u=\frac\ell{\log\ell}h(\ell),
\qquad h(\ell)\to\infty.
\]
Then
\[
A_N=\frac{L\log\ell}{\ell h(\ell)}.
\]
The coefficient lower condition requires
\[
\frac{A_N}{\ell^2}
=\frac{L\log\ell}{\ell^3h(\ell)}\to\infty,
\]
so it is enough to impose
\[
h(\ell)=o\!\left(\frac{L\log\ell}{\ell^3}\right),
\]
which leaves enormous freedom for an arbitrarily slowly diverging `h`.

For ordinary slow choices with `log h=o(ell)`, one has
\[
\log A_N
=\ell-\log\ell+\log\log\ell-\log h+o(1)
\sim\ell.
\tag{11.1}
\]
Thus Route065's scale law becomes
\[
\mathcal P(\alpha)
\asymp u\log A_N
\asymp
\boxed{\ell^2h(\ell)/\log\ell},
\]
and the derivative-saving factor is
\[
\mathcal D(\alpha)=u
\asymp\boxed{\ell h(\ell)/\log\ell}.
\]

This is the correct near-frontier tradeoff for the optimized elementary Rankin/Perron method. Route084's `ell^2 h` and `ell h` are still correct for its own narrower family `u=ell h`; only its near-optimality claim changes.

---

## 12. Pre-budgeted fixed accuracy

Suppose only one fixed logarithmic saving `B_*` is required. The optimized large-smooth tail and the optimized rough-harmonic Perron estimate need only
\[
u\log u\ge C_{B_*}\ell
\tag{12.1}
\]
for a sufficiently large fixed constant.

The borderline solution is
\[
u\asymp C_{B_*}\frac\ell{\log\ell}
\]
(up to a harmless adjustment of the fixed constant), giving
\[
\boxed{
A_N\asymp\frac{L\log\ell}{C_{B_*}\ell},
\qquad
\alpha=N^{\log\ell/(C_{B_*}\ell)}.
}
\tag{12.2}
\]
The coefficient and infrastructure conditions remain overwhelmingly safe. Route065's scale is then
\[
\boxed{
\mathcal P(\alpha)\asymp C_{B_*}\ell^2/\log\ell
}
\tag{12.3}
\]
up to the theorem-dependent fixed constant and the route's stated local/iterated-log qualifications.

This improves Route084's finite-accuracy `alpha=N^{1/(Cell)}` design by a factor `log ell` in `log alpha` and the reciprocal factor in the parity tax.

---

## 13. Mixed transport to `N^(1/3)` survives

Let
\[
\alpha_0=e^{A_N}
\]
satisfy (G154.4), and put
\[
\alpha_1=N^{1/3}.
\]
Since `u->infinity`, `A_N=o(L)`, so `alpha0<alpha1` eventually.

The exact physical annulus is
\[
P(\alpha_1)-P(\alpha_0)
=
\sum_{\alpha_0<d\le\alpha_1}
\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
\tag{13.1}
\]

### Low `k`

For
\[
k<\sqrt N L^R,
\]
the direct incidence estimate uses only `d<=alpha1=N^(1/3)` and is
\[
\ll N^{5/6}L^{R+O(1)}
=O_M(N/L^M).
\]
It is independent of the lower cutoff size.

### High `k`

Use the same common dyadic partition as G148. For the `alpha1` endpoint, the fixed-power Route011 theorem applies. For the `alpha0` endpoint, Sections 2--4 above show that the G116 whole-physical block proof extends: its BV modulus is controlled by `D=N/H`, and its lower coefficient endpoints `alpha0,D,D/2` are legal under (G154.2), including the partial top block `alpha0<D<2alpha0`.

There are only `O(L)` dyadic blocks, so spare logarithmic powers absorb the block count. Hence
\[
\boxed{
P(N^{1/3})-P(\alpha_0)
=O_M(N/L^M)
}
\tag{13.2}
\]
for every fixed `M` throughout the joint window.

The triangular mean and globally negligible nonprimitive packet are also valid at the adaptive lower cutoff, so the global centered transport likewise survives:
\[
\boxed{
\mathcal E_\triangle(N;N^{1/3})
-
\mathcal E_\triangle(N;\alpha_0)
=O_M(N/L^M).
}
\tag{13.3}
\]

These are **whole physical / whole centered scalar relations only**. They give no semiprime-, Omega-, least-prime-, boundary-, or `c`-band invariance.

---

## 14. What changes for Route070 — and what does not

The enlarged cutoff genuinely improves three pieces of theorem design:

1. the alpha-rough Mobius selector remains uniformly Davenport-pseudorandom on macroscopic one-variable Fourier ranges;
2. the rough-density/absolute parity tax is reduced by roughly `log ell` relative to Route084's claimed near-optimal family;
3. the same obstruction can still be transported globally to the `N^(1/3)` coordinate.

But the fixed-target analytic barrier is unchanged.

G151 gives the fully recombined local-major reduction
\[
\mathcal E_\triangle(N;\alpha)
=
 r_{\mathfrak m}(N)
+\mathfrak S(N)C_{\mu,\mathfrak m}(N)
+O_M(N/L^M)
\]
whenever the low-side/mean infrastructure is available. G152 then shows why one-variable Davenport cancellation cannot be multiplied by an independent prime saving: natural norm placements lose a power of `N`, and full prime-divisor recombination simply returns the original Mobius sign.

At pre-Cauchy level Route070 still contains
\[
ab+pcd=N.
\]
The obstruction already survives in the diagnostic fixed slice `c=1`, fixed odd `p` (beginning with `p=3`), where a macroscopic piece contains a pointwise two-prime linear correlation of the form
\[
\sum_d\frac{\Lambda(d)\Lambda(N-pd)}{\log d}.
\]
No change in an upper cutoff `p<=alpha=N^{o(1)}` removes a difficulty already present at fixed `p=3`.

Therefore:

- do not apply outer Cauchy before the signed least-prime/rough coefficient has interacted with the reflected-prime structure;
- do not infer sectorwise smallness from the whole-packet transport;
- do not split the remaining coupled minor into two absolute estimates unless a genuinely stronger theorem proves them;
- do not describe the adaptive cutoff as a Goldbach closure.

The remaining theorem is still a fixed-even-`N`, selector-preserving, pre-Cauchy simultaneous-prime correlation (or the equivalent coupled minor one-sided lower bound of Route006/G151).

---

## 15. Hostile classification

| claim | G154 verdict |
|---|---|
| fixed `alpha=e^{ell^3}` infrastructure | **safe, with enormous slack** |
| G106 coefficient all-orders lower scale | **`A_N/ell^2 -> infinity` for the audited exponential error** |
| S1 nonprimitive pairs | **need `(L-A_N)/ell -> infinity` in literal proof** |
| S1 BV modulus `alpha B^2` | **need `(L/2-A_N)/ell -> infinity` in literal proof** |
| triangular `log(m/x_m)=A_N+O(1)` | **harmless with spare logarithmic saving** |
| G116 old `R0=e^{C_A ell^3}` is intrinsic | **no; `e^{C_A ell^2}` suffices for each fixed requested order** |
| literal old small-x threshold generalized blindly | **would require `(L-A_N)/ell^3 -> infinity`, but this is nonbinding and artificial** |
| optimized small-x threshold | **requires `(L-A_N)/ell^2 -> infinity`; automatic in joint regime** |
| global `K=N/alpha` crude nonprimitive | **requires `A_N/ell -> infinity`; weaker than coefficient lower** |
| G108 low-k boundary support | **requires `(L/2-2A_N)/ell -> infinity`; strongest infrastructure upper condition** |
| repaired Route011 AP modulus depends adversely on alpha | **no; controlled by `D=N/H`; alpha only sets a lower endpoint / emptiness** |
| repaired Route011 top `D~alpha` | **safe under coefficient lower; no `H alpha` blowup** |
| Route082 fixed-parameter condition `u/ell->infinity` | **sufficient** |
| Route082 fixed-parameter condition is necessary for Rankin method | **false** |
| optimized elementary Rankin sufficient scale | **`u log u/ell->infinity`** |
| `u log u/ell->infinity` is a necessity theorem for actual rough-Mobius sums | **no; only the natural frontier of this majorant family** |
| G150 forces `log alpha<<sqrt L` | **false; shallow optimized Perron extends it to the same joint window** |
| joint all-orders window | **(G154.4)** |
| `alpha=N^{1/ell^2}` | **passes** |
| `alpha=N^{1/(ell log(3ell))}` | **passes** |
| Route084 family `A_N=L/(ell h)` | **safe but not near-optimal** |
| Route084 parity tax `ell^2 h` within that family | **correct** |
| near-optimal all-orders tax inside optimized method | **`ell^2 h/log ell`** |
| pre-budgeted fixed-accuracy tax inside optimized method | **`C ell^2/log ell`** |
| mixed whole physical transport to `N^(1/3)` | **survives** |
| mixed whole centered transport | **survives after mean/nonprimitive restoration** |
| transport is sectorwise | **false** |
| Route070 fixed-N simultaneous-prime obstruction | **unchanged** |
| Goldbach conjecture | **open** |

---

## 16. Provenance and source-integrity note

Mandatory project materials read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G154.md`;
- Routes 006, 011, 061, both Route064 notes, 065, 066, 070, 080, 082, 084;
- G106, G108, G116, G119, G120, G148, G150 and G153, including traces where present;
- additionally G151/G152 because they materially sharpen the post-major Route070 conclusion.

Primary/classical inputs checked directly:

- Huang--Li source TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, including the quoted Goldston--Yildirim coefficient lemmas, Perron/zero-free proof, and S1 expansion;
- Goldston--Yildirim, *Higher Correlations of Divisor Sums Related to Primes I: Triple Correlations*, Integers 3 (2003), original journal PDF read in memory; Lemma 2.1 explicitly has `exp(-c sqrt(log R))` error and the original `log|k|<<log R` hypothesis;
- classical Bombieri--Vinogradov square-root/log-loss range cross-checked in current primary mathematical source TeX used by the project;
- Green--Tao, *The Möbius function is strongly orthogonal to nilsequences*, arXiv/Annals primary PDF read directly in memory; equation (1.1) records Davenport's uniform Mobius linear-phase `log^{-A}` estimate and attributes it to Davenport.

A provenance irregularity in late G153 was detected and **not** silently inherited. Its TRACE states that RESULT was frozen at SHA-256
`3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD`, whereas the current RESULT read by G154 has SHA-256
`B5F1CC8571278A58D475ADBA312E2C5EF4C681EDC58965DAF06AF51AFD3C91BC`.
The current RESULT contains the later `U log U` optimization not proved in the earlier TRACE section that stopped at the fixed-eta borderline. G154 therefore rederived Sections 7--8 independently rather than treating the late G153 wording as an audited dependency.

Route084 also changed during the run; G154 re-read and audited the current file before finalization. The mathematical verdict above is based on the displayed formulas, not on an assumed immutable parent candidate.

No Lean/lake command was used. No push was performed. All G154-owned writes are under `outputs/G154/`.
