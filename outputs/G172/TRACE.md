# G172 TRACE — hostile audit of Route092 product-endpoint removal

Date: 2026-08-29
Durable child: `goldbach-g172-260829`
Logical session: `s_8dddc0c97fa13d0568ddd9b0`

## Scope and constraints

Read `00_RESEARCH_PROTOCOL.md`, task `G172.md`, Routes 083, 085, 086, 088, 089, 091, 092, and results G162/G165/G166. I also independently inspected the local primary Bettin–Chandee source `literature/bettin_chandee_1502.00769_source`, specifically Theorem `thm:boundTri`, Remark `ptrmk`, and Corollary `c1`.

No Lean/lake. No push. Writes confined to `outputs/G172`.

## 1. Exact convolution bookkeeping

Route086 has

\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\ (d>1).
\]

For every positive integer `x`,

\[
\sum_{ab=x}\mu(a)\log b=\Lambda(x).
\]

For every positive integer `y`, the ordinary `d>1` part satisfies

\[
\sum_{cd=y\atop d>1}\mu(c)\log d=\Lambda(y),
\]

because the omitted `d=1` logarithmic term is zero. The full second factor is instead

\[
\sum_{cd=y}\mu(c)G_N(d)=\Lambda(y)+\mathfrak S(N)\mu(y).
\]

Therefore the exact product-coordinate identity is

\[
T_N=\sum_{1\le x<N}\Lambda(x)\{\Lambda(N-x)+\mathfrak S(N)\mu(N-x)\}.
\]

Hostile conclusion: Route092's displayed `Lambda*Lambda` endpoint formula is exact only for the ordinary `d>1` part. It is not literally the complete Route086 endpoint unless the centered atom is separately carried.

I brute-force checked the global identity and an `x<=7` collar for `N=20,30,42`, using an arbitrary numerical stand-in for `mathfrak S`; differences were floating-point roundoff only. This is a diagnostic, not proof.

## 2. Ordinary endpoint bound

Let `L=log N`, `X=N/L^K`. For the `d>1` part,

\[
E_x(X)=\sum_{x\le X}\Lambda(x)\Lambda(N-x).
\]

Since `Lambda>=0`, `Lambda(n)<=L`, and `psi(X)<<X`,

\[
|E_x(X)|\le L\psi(X)\ll XL.
\]

The `y=N-x<=X` collar is identical. Prime powers are already included in `Lambda`; `b=1` vanishes exactly because `log 1=0`; floors are handled by replacing `X` with `floor X`.

Thus the ordinary union of both product collars is

\[
O(XL)=O(N/L^{K-1}).
\]

For a target `O(N/L^A)`, `K>=A+1` suffices for this ordinary part.

## 3. Repair: the centered d=1 atom is also endpoint-small

The `d=1` atom contributes in product coordinates

\[
\mathfrak S(N)\Lambda(x)\mu(N-x).
\]

A crude uniform polylog bound for the singular series is enough. From

\[
\mathfrak S(N)=2C_2\prod_{p\mid N,\ p>2}\frac{p-1}{p-2},
\]

for `p>=5`, `(p-1)/(p-2)<=exp(2/p)`. Split prime divisors at `p<=L` and `p>L`. Then

\[
\sum_{p\mid N,p\le L}1/p\le \sum_{2\le n\le L}1/n\le \log L+O(1),
\]

while the number of prime divisors `p>L` is at most `L/log L`, hence their reciprocal sum is at most `1/log L`. Therefore

\[
\mathfrak S(N)\ll L^2
\]

uniformly (finite small `N` absorbed into the constant).

Now the centered `x<=X` collar is bounded by

\[
\mathfrak S(N)\sum_{x\le X}\Lambda(x)\ll \mathfrak S(N)X\ll XL^2,
\]

and the centered `y<=X` collar by

\[
\mathfrak S(N)\sum_{y\le X}\Lambda(N-y)\ll \mathfrak S(N)XL\ll XL^3.
\]

Hence the complete Route086 product-endpoint union, including the `d=1` atom, is

\[
O(XL^3)=O(N/L^{K-3}).
\]

Thus for any fixed target exponent `A`, choosing `K>=A+3` removes the complete product collars with `O(N/L^A)` error. This repairs, rather than refutes, Route092.

Important: this removes only the portion of the centered atom lying in a small product collar. The macroscopic/interior `d=1` centered contribution remains the Route085 coupled obstruction.

## 4. Overlap, double counting, sharp and smooth endpoints

Define the removed physical set as the union

\[
\{x\le X\}\cup\{N-x\le X\}.
\]

If the two collars overlap, the exact union uses inclusion-exclusion. For upper bounds no problem arises because the union indicator is at most the sum of the two collar indicators. For fixed `K>0`, `X<N/2` once `N` is sufficiently large, so the collars are then disjoint anyway.

A hard product cutoff may be removed before factor localization. If a later smooth product-share partition replaces the hard boundary by a transition supported on `x\asymp X` or `y\asymp X`, that transition has the same support size and satisfies the same endpoint bound, up to a constant. Thus no floor or smooth-partition boundary creates a new power loss.

This step must occur before Cauchy/Poisson/factorwise localization, in agreement with Route083/G162.

## 5. General additive-share Poisson scale

For a smooth Route088 box write

\[
AB\asymp \lambda N,\qquad CD\asymp \rho N,
\qquad \lambda,\rho>0,\quad \lambda+\rho\asymp1,
\]

and put `P=lambda*rho`. After `g=(a,c)`, `a=ga0`, `c=gc0`, the exact Route088 `d`-weight has inverse variation scale

\[
L_{\rm eff}^{-1}\asymp D^{-1}+\frac{c_0}{a_0B}.
\]

Using `D\asymp rho N/C`, `AB\asymp lambda N`,

\[
L_{\rm eff}\asymp \frac{PN}{C}.
\]

Hence the natural nonzero Poisson frequency length is

\[
H_0\asymp \frac{a_0}{L_{\rm eff}}
\asymp \frac{AC}{gPN}.
\]

With BC variables `M\asymp C/g`, `N_1\asymp A/g`, `vartheta=N/g`, the theorem conductor becomes

\[
1+\frac{|\vartheta|H_0}{MN_1}\asymp 1+\frac1P.
\]

Therefore if both shares satisfy

\[
\lambda,\rho\ge L^{-K},
\]

then `P^{-1}<=L^{O(K)}`. The conductor deterioration is only polylogarithmic.

## 6. Exact share losses in the direct BC bound

For the long-frequency regime `H_0>=1`, using the true Poisson prefactor

\[
\frac{L_{\rm eff}}{a_0}\asymp \frac{gPN}{AC}
\]

and the three `L^2` norms, substitution into Bettin–Chandee Theorem `thm:boundTri` gives, apart from logarithmic/smooth-separation factors,

\[
\mathcal E_{g,1}
\ll N^\varepsilon P^{-7/20}N^{3/20}
(AC)^{7/10}(A+C)^{1/4}g^{-9/5},
\]

\[
\mathcal E_{g,2}
\ll N^\varepsilon P^{-1/2}
(AC)^{7/8}(A+C)^{1/8}g^{-15/8}.
\]

I checked the rational exponents independently:

- first share exponent: `-7/20`;
- second share exponent: `-1/2`;
- gcd exponents: `-9/5`, `-15/8`;
- root-center `N` exponents remain `39/40`, `15/16`.

Thus polylog-thin additive shares do not change any power of `N` in the certified Route088 region.

## 7. Short H and smooth separation

When `H_0<1`, the G165 short-frequency repair remains valid. Using the actual first frequency block `H_*=1` and the transform-size bound `|hat F|<<L_eff L^{O(1)}` gives bounds of the shape

\[
\mathcal E^{<1}_{g,1}
\ll L^{O_K(1)}N^\varepsilon
PN(AC)^{-3/20}(A+C)^{1/4}g^{-19/20}
\left(1+\frac{gN}{AC}\right)^{1/2},
\]

\[
\mathcal E^{<1}_{g,2}
\ll L^{O_K(1)}N^\varepsilon
PN(AC)^{-1/8}(A+C)^{1/8}g^{-7/8}
\left(1+\frac{gN}{AC}\right)^{1/2}.
\]

At the root these have the same `N` exponents as before; the factor `P` is favorable. Repeated integration by parts gives still stronger decay once the first nonzero mode lies far beyond the natural frequency scale.

The normalized coupled amplitude is no longer fixed-complexity when `lambda` or `rho` tends to zero, but its derivatives grow only by powers of `lambda^{-1}` and `rho^{-1}`. Under `lambda,rho>=L^{-K}`, the Fourier/Mellin/partial-summation separation therefore costs only `L^{O_K(1)}`. Bettin–Chandee Remark `ptrmk` likewise only changes the conductor by a polynomial expression in these derivative scales.

## 8. K versus BC epsilon / power margin

Suppose a compact Route088 exponent region has

\[
\max(E_1,E_2)\le1-\delta
\]

for fixed `delta>0`. For fixed `K`, every new share, smoothness, partition, and divisor-aggregation factor is `L^{C(K,delta)}` or `N^{c\varepsilon}`.

Choose the BC theorem's epsilon sufficiently small compared with `delta` (for example `c epsilon<delta/4`). Then for sufficiently large `N`,

\[
L^{C(K,delta)}\le N^{\delta/4},
\]

so a fixed power saving remains. There is no condition of the form `K<c delta`; any fixed `K` is allowed. What is not certified is `K=K(N)` growing with `N`, or exponent boxes whose power margin `delta` tends to zero.

Hence the root center, every compact subsegment of `2/5<alpha,gamma<3/5`, and every compact symmetric range `t<17/33` extend to additive shares down to `L^{-K}` without losing their fixed power saving.

## 9. Zero modes

No local Poisson zero mode was declared small. The endpoint collar is removed at the exact physical/convolution level, so its zero and nonzero pieces are removed together. A local zero mode inside that collar could individually be large and cancel against other pieces; Route092 does not need to estimate it separately.

After removing the collars, the zero modes of the remaining boxes still require the Route091/global-major recombination. G172 does not certify Route091.

## 10. Uniformity in N

The endpoint identities and support bounds are exact/uniform for every even `N>=4` after harmless adjustment of absolute constants for small `N`.

The BC extension is uniform in the target `N` for fixed `K`, fixed smooth partition scheme, and fixed exponent-margin `delta`; the theorem has no almost-all-`N` hypothesis and the `g|N` aggregation is absorbed exactly as in G165/G166. As usual, the asymptotic power-saving statement is asserted for sufficiently large `N`; finitely many smaller `N` can be absorbed into its implied constant.

## Final hostile classification

- **Ordinary d>1 product-endpoint deletion:** proved.
- **Route092 as literally written for the complete Route086 endpoint:** needs repair because of the centered `d=1` atom.
- **Complete endpoint deletion after repair:** proved with a slightly larger logarithmic budget, e.g. `K>=A+3` for target `N/L^A` under the crude `S(N)<<L^2` bound above.
- **Polylog-thin additive-share extension of the Route088 off-zero lemma:** survives on every fixed-margin compact BC exponent region; proved as a corollary of the audited Route088/BC mechanism with explicit share factors `P^{-7/20}` and `P^{-1/2}`.
- **Transition exponents, global d=1 interior atom, and zero-mode recombination:** still open / outside this task.

## Finalization

`RESULT.md` SHA-256: `a056cee1bdf572677a03b6a085f9b80935b866badddbd11a99ddd0a46aecf4e8`.
