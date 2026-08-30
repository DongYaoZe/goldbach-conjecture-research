# G173 RESULT — Route092 survives as a d>1 product-endpoint lemma, with mandatory endpoint-geometry and centered-atom amendments

Date: 2026-08-29  
Durable child: `goldbach-g173-260829`  
Logical session: `s_4372045ba98cc10d0f354638`

## Executive verdict

**PASS WITH MANDATORY AMENDMENTS / NO GOLDBACH CLOSURE.**

I independently stress-tested Route092 against Routes083/085/086/088, G161/G162/G165/G166, and the exact Bettin–Chandee theorem statement, perturbation remark, and determinant corollary in the local primary source.

The main positive conclusion is real:

> After exact full-side recombination on the `d>1` part, additive product collars as large as
> \[
> x=ab\le N/\log^K N
> \quad\text{or}\quad
> y=cd\le N/\log^K N
> \]
> are negligible by a trivial support bound, and extending the already-certified Route088 Poisson/Bettin–Chandee estimate down to the complementary polylogarithmic share boundary introduces only fixed polylogarithmic losses, not an `N^\delta` loss.

However Route092 needs two technical amendments and one scope warning.

1. **Endpoint geometry amendment.** Once one additive share is only `log^{-K}N`, the fixed-share Route088 formulas `L_eff\asymp D`, `H\asymp A/(gD)`, conductor `O(1)` are no longer literally true. If
   \[
   \lambda_x=AB/N,\qquad \lambda_y=CD/N,
   \]
   then Poisson in `d` has
   \[
   L_{\rm eff}\asymp D\lambda_x,
   \qquad
   H\asymp \frac{A}{gD\lambda_x},
   \]
   and the Bettin–Chandee conductor is
   \[
   \boxed{
   1+\frac{|\vartheta|H}{(C/g)(A/g)}
   \asymp
   1+\frac1{\lambda_x\lambda_y}.
   }
   \]
   If `lambda_x,lambda_y>=log^{-K}N`, this is still only `log^{O(K)}N`, so the Route092 conclusion survives.
2. **Centered-atom amendment.** The complete Route086 side is not `Lambda`; it is
   \[
   \mu*G_N=\Lambda+\mathfrak S(N)\mu.
   \]
   Thus `Lambda*Lambda` is exactly the **`d>1` packet**, not literally the full Route086 endpoint packet. The `d=1` centered atom must be explicitly split and retained. The split is algebraically exact and legal, so this is a wording/bookkeeping repair rather than a fatal flaw.
3. **Fixed-factor warning.** Small product `y=cd` and small factor `d` are different. Route092 does not remove G162's fixed odd `d=3` survivor, because `d=3,c\asymp N/3` has `cd\asymp N`. The same distinction applies to the global `d=1` centered atom.

No hidden polynomial loss was found in the effective support length, Fourier/Mellin separation, BC conductor, derivative norms, gcd aggregation, or smooth/dyadic partitioning on the retained polylog-share region. The remaining restrictions already stated by Route092 are genuine: exponent-transition collars where the BC power margin tends to zero, global zero-mode recombination, strict high-high regions outside Route088, and the macroscopic `d=1` centered atom remain open.

Goldbach remains open.

---

## 1. Exact product-endpoint reduction

Route086 gives

\[
T_N
=
\sum_{ab+cd=N}
\mu(a)\mu(c)\log b\,G_N(d),
\]
with

\[
G_N(1)=\mathfrak S(N),
\qquad
G_N(d)=\log d\quad(d>1).
\]

Write

\[
G_N=\log+\mathfrak S(N)1_{\{1\}}.
\]

Then coefficientwise

\[
\mu*\log=\Lambda,
\qquad
\mu*G_N=\Lambda+\mathfrak S(N)\mu.
\]

Therefore, in product variables `x=ab`, `y=cd=N-x`,

\[
\boxed{
T_N
=
\sum_{x+y=N}
\Lambda(x)\bigl(\Lambda(y)+\mathfrak S(N)\mu(y)\bigr).
}
\tag{1.1}
\]

The complete `d>1` portion is exactly

\[
\boxed{
T_N^{(d>1)}
=
\sum_{x+y=N}\Lambda(x)\Lambda(y).
}
\tag{1.2}
\]

Thus the `x<=X` collar on the `d>1` piece is

\[
E_X(N)=\sum_{x\le X}\Lambda(x)\Lambda(N-x).
\tag{1.3}
\]

Since `Lambda(N-x)<=log N` and `psi(X)<<X`,

\[
|E_X(N)|
\le
(\log N)\psi(X)
\ll X\log N.
\tag{1.4}
\]

With

\[
X=N/\log^K N,
\]

\[
\boxed{
E_X(N)\ll N/\log^{K-1}N.
}
\tag{1.5}
\]

The symmetric `y<=X` collar has the same bound.

This is stronger than any parity-sensitive estimate because it uses only exact convolutional recombination and support size. Route083's order-of-operations rule is respected: recombination occurs before factor localization.

A sharp cutoff is not required. One may replace `1_{x<=X}` by a smooth cutoff supported on `x<=2X`; the same absolute bound is `O(X log N)`, and the complement is smooth. Hence Route092 does not force a sharp boundary into Route088.

---

## 2. The correct polylog-share Poisson geometry

The most important hostile check is whether Route088's fixed-share normalization silently develops a power loss when one permits an additive share as small as `N/log^K N`.

Put

\[
\lambda_x:=\frac{AB}{N},
\qquad
\lambda_y:=\frac{CD}{N}.
\tag{2.1}
\]

On the additive relation `ab+cd=N`, the intended dyadic boxes have `lambda_x+lambda_y\asymp1`. Route092 retains

\[
\lambda_x,\lambda_y\ge \log^{-K}N.
\tag{2.2}
\]

As in G165/G166, fix

\[
g=(a,c),\quad a=ga_0,\quad c=gc_0,
\]

and Poisson-sum in `d`. The exact smooth `d`-weight contains both the native `d\asymp D` cutoff and the induced condition

\[
b=\frac{N/g-c_0d}{a_0}\asymp B.
\]

Its derivative scale is

\[
L_{\rm eff}^{-1}
\asymp
D^{-1}+\frac{c_0}{a_0B}.
\tag{2.3}
\]

Now

\[
D\frac{c_0}{a_0B}
\asymp
\frac{CD}{AB}
=
\frac{\lambda_y}{\lambda_x}.
\]

Hence

\[
\boxed{
L_{\rm eff}
\asymp
\frac{D}{1+\lambda_y/\lambda_x}
\asymp
D\lambda_x.
}
\tag{2.4}
\]

The natural frequency length is therefore

\[
\boxed{
H
\asymp
\frac{a_0}{L_{\rm eff}}
\asymp
\frac{A}{gD\lambda_x}.
}
\tag{2.5}
\]

This is the formula Route092 should use near a polylogarithmic additive endpoint. The simpler Route088 relation `H\asymp A/(gD)` is only a fixed-share shorthand.

---

## 3. Bettin–Chandee conductor: polylogarithmic, not constant

The exact primary Bettin–Chandee Theorem `thm:boundTri` contains

\[
\left(1+\frac{|\vartheta|H}{MN}\right)^{1/2}
\]

with its three sequence lengths denoted there by `A,M,N`. In the Route088 assignment,

\[
\vartheta=N/g,
\qquad
M\asymp C/g,
\qquad
N_1\asymp A/g.
\]

Using (2.5),

\[
\frac{|\vartheta|H}{(C/g)(A/g)}
\asymp
\frac{N}{CD\lambda_x}
=
\frac1{\lambda_x\lambda_y}.
\tag{3.1}
\]

Thus

\[
\boxed{
\mathcal C_{BC}
\asymp
1+\frac1{\lambda_x\lambda_y}.
}
\tag{3.2}
\]

If

\[
\lambda_x,\lambda_y\ge \log^{-K}N,
\]

then

\[
\mathcal C_{BC}\ll 1+\log^{2K}N,
\]

and the theorem's square-root conductor factor is at most `log^{O(K)}N`.

So Route092's qualitative claim is correct: no hidden `N^\delta` conductor appears. But the route should not say the conductor remains `O(1)` in this enlarged geometry; it remains **polylogarithmic**.

The same calculation also explains G166's one-sided observation: if only `AB/N=lambda_x` shrinks while `CD/N\asymp1`, the conductor is `\asymp1+lambda_x^{-1}`.

---

## 4. Smoothness and Fourier/Mellin separation do not create a power loss

Normalize

\[
a_0=(A/g)u,
\qquad
c_0=(C/g)v,
\qquad
d=Dy.
\]

Then the induced dense-variable coordinate is

\[
\frac bB
=
\frac{N/(AB)-(CD/AB)vy}{u}.
\tag{4.1}
\]

The coefficients in this smooth function are

\[
\frac1{\lambda_x},
\qquad
\frac{\lambda_y}{\lambda_x}.
\]

Under (2.2), every fixed-order normalized derivative is bounded by

\[
\log^{O_K(1)}N.
\tag{4.2}
\]

G165/G166's compact-smooth three-variable Fourier/Mellin separation only requires a fixed finite number of derivatives to obtain an absolutely summable separated expansion. Hence the total separated coefficient mass incurs at worst

\[
\log^{O_K(1)}N.
\tag{4.3}
\]

There is no polynomial loss.

The same is true for Bettin–Chandee Remark `ptrmk`. Its phase-perturbation parameter `X` enters only through

\[
\left(1+\frac{|\vartheta|H+X}{MN_1}\right)^{1/2}.
\]

On the natural frequency blocks, the derivative scale of the extra Fourier phase is enlarged by at most the same reciprocal additive-share factors, so

\[
X/(MN_1)\ll\log^{O(K)}N.
\]

Again this is harmless in every fixed power-saving Route088 region.

---

## 5. Determinant-corollary cross-check

Bettin–Chandee Corollary `c1` is printed for

\[
m_1n_2-m_2n_1=\Delta
\]

with positive dyadic variables. Therefore the plus-sign `ab+cd=N` use remains a reflected proof variant, not a verbatim application; G165/G166 were correct to retain that caveat.

If the plus-sign variant is supplied, its ratio parameter under the Route088 assignment is

\[
R
=
\frac{AB}{CD}+\frac{CD}{AB}
=
\frac{\lambda_x}{\lambda_y}+\frac{\lambda_y}{\lambda_x}.
\tag{5.1}
\]

In the Route092 retained region,

\[
R\ll\log^K N.
\tag{5.2}
\]

The printed error multiplies by `(eta R)^{3/2}`. The smoothness parameter `eta` can be kept `O(1)` on matched dyadic shells, or at worst polylogarithmic if a product-share transition is incorporated into the smooth weights. Hence `c1` also receives only a polylogarithmic endpoint loss.

This is only a corroboration. The direct Poisson/trilinear theorem audited by G165/G166 already supplies Route088 without needing the unprinted plus-sign form of `c1`.

---

## 6. Power-saving margin absorbs every fixed polylogarithmic endpoint loss

At the central root, Route088's direct theorem gives

\[
N^{39/40+\varepsilon}\log^{O(1)}N.
\]

Multiplying by `log^{C(K)}N` still gives

\[
N^{39/40+\varepsilon}\log^{C(K)}N
=o(N/\log^A N)
\]

for every fixed `A`, provided `\varepsilon<1/40` is fixed with room.

More generally, suppose a compact exponent subregion has

\[
\max(E_1,E_2)\le1-\delta
\]

for fixed `\delta>0`. Then any fixed factor

\[
\log^{C(K,A)}N
\]

is absorbed by `N^{-\delta}`.

This proves the intended Route092 extension for:

- the central `39/40` box;
- every compact subsegment of the Route088 root interval
  \[
  2/5<\alpha,\gamma<3/5;
  \]
- every other compact Route088 exponent region with a fixed positive power margin.

It does **not** prove uniformity in transition collars where the exponent margin tends to zero. Route092 correctly excludes those.

Quantifiers matter: `K` is fixed before `N` and may depend on the desired logarithmic error. The argument does not license `K=K(N)\to\infty`.

---

## 7. The d=1 centered atom: exact split is legal, silent deletion is not

This is the main bookkeeping issue in Route092.

Equation (1.1) shows that the full Route086 endpoint with `x<=X` is

\[
\sum_{x\le X}\Lambda(x)\Lambda(N-x)
+
\mathfrak S(N)
\sum_{x\le X}\Lambda(x)\mu(N-x).
\tag{7.1}
\]

Therefore the statement

> “the complete product-endpoint packet is exactly `E_X`”

is false if “complete” means the entire Route086 coordinate. It is true only for the `d>1` packet.

The correct statement is:

> Split Route086 coefficientwise into the `d>1` ordinary von-Mangoldt side and the exceptional `d=1` centered atom. Recombine the entire `d>1` product side before factor localization. Apply the `E_X` support estimate there. Retain the centered atom in the Route085 global ledger.

This split is exact and does not violate Route083. One is not estimating the centered atom separately as a global object; one is only keeping track of the exceptional coefficient that was never part of `mu*log=Lambda`.

### Optional strengthening: even the centered atom's product collars are small

If desired, Route092 can be strengthened slightly. The standard Goldbach singular series satisfies a crude elementary polylogarithmic bound, for instance

\[
\mathfrak S(N)\ll\log^2 N.
\tag{7.2}
\]

Then the centered atom restricted to `x<=X` obeys

\[
\left|
\mathfrak S(N)
\sum_{x\le X}\Lambda(x)\mu(N-x)
\right|
\ll
\mathfrak S(N)\psi(X)
\ll X\log^2N,
\tag{7.3}
\]

while on `y=N-x<=X`,

\[
\left|
\mathfrak S(N)
\sum_{y\le X}\mu(y)\Lambda(N-y)
\right|
\ll
\mathfrak S(N)X\log N
\ll X\log^3N.
\tag{7.4}
\]

Thus, after increasing `K` by a few fixed powers, even the portions of the centered atom lying inside the **product collars** are arbitrarily-log negligible by support alone.

This does not solve the centered atom. It only shows that its hard part can also be restricted to product-macroscopic geometry.

---

## 8. Small product is not small d

Route092 must remain explicit about this distinction.

A product endpoint is

\[
y=cd\le N/\log^K N.
\]

A fixed-factor endpoint is, for example,

\[
d=3,
\]

with no smallness assumption on `c`.

If

\[
d=3,\qquad c\asymp N/3,
\]

then

\[
y=cd\asymp N,
\]

so Route092 does nothing to the G162 survivor

\[
(\log3)\sum_c\mu(c)\Lambda(N-3c)w(c/N).
\]

Likewise, `d=1` with `c\asymp N` is a product-macroscopic centered atom.

Therefore these implications are invalid:

- “product endpoints removed” `=>` “all small d removed”;
- “polylog share extension of Route088” `=>` “fixed d=3 is covered by Bettin–Chandee”.

The correct consequence is only that **small additive product shares** no longer need to remain on the Route088 obstruction list.

---

## 9. Smooth/dyadic partition and gcd aggregation

No hidden polynomial loss appears here.

1. A smooth product-share collar can be removed before factor localization with the same support bound as the sharp collar.
2. The remaining region can be decomposed into dyadic factor boxes with only `log^{O(1)}N` multiplicity.
3. The endpoint-share-dependent smoothness constants are `log^{O_K(1)}N`.
4. G165/G166's exact `g|N` decomposition remains valid. The only change is the polylog enlargement of `H` and conductor. In any fixed power-saving exponent region, standard divisor/gcd aggregation is still `N^{o(1)}` or better and is absorbed.
5. When a fixed `g` forces `H<1`, G165's short-frequency repair still applies; one uses Fourier decay or the first actual block `H_*=1`, not a fictitious sub-unit BC sequence.

No endpoint-specific `N^\delta` loss was found.

---

## 10. What Route092 is allowed to promote

A defensible promoted statement is:

> **Polylog additive-product collar lemma.** Fix `K>0`. On the `d>1` part of Route086, the collars `ab<=N/log^K N` and `cd<=N/log^K N` are bounded by `O(N/log^{K-1}N)` after full-side convolutional recombination. On the complementary smooth region where both additive shares are at least `log^{-K}N`, the Route088 direct Poisson/Bettin–Chandee off-zero estimate extends throughout every compact exponent subregion with a fixed power-saving margin, with only `log^{O_K(1)}N` additional loss. The correct endpoint conductor is `1+1/(lambda_x lambda_y)`. The `d=1` centered atom is split exactly and retained separately; only its product-collar portions may additionally be discarded by a trivial support bound.

This is enough to remove “small additive product share” from the list of serious Route088 obstructions.

It is not enough to remove:

- exponent transition collars where `E_1` or `E_2` approaches `1`;
- strict high-high boxes outside the certified BC region;
- fixed odd `d` strips, already `d=3`;
- the product-macroscopic `d=1` centered atom;
- the exact global recombination of all retained Poisson zero modes into the Route085 major.

---

## Final classification

- **Route092 d>1 endpoint size bound:** `proved_lemma`.
- **Extension of Route088 from fixed additive shares to shares >= log^{-K}N on compact power-saving exponent regions:** `proved_lemma` from the audited Route088 Poisson reduction plus Bettin–Chandee, with corrected `L_eff`, `H`, conductor, and polylog smoothness bookkeeping.
- **Claim that `Lambda*Lambda` is the entire Route086 endpoint packet:** must be amended; it omits the exact `d=1` centered atom.
- **Legality of splitting off `d=1`:** exact and valid, provided the atom is retained in the Route085 ledger and not globally declared negligible.
- **Fixed-d endpoints such as d=3:** still open; Route092 does not address them.
- **Goldbach closure:** `open`.

The hostile audit therefore **does not refute Route092**, but it narrows and repairs its theorem statement. The core product-endpoint removal is sound; the remaining hard boundary is a factor endpoint/coupled-minor problem, not an additive product endpoint problem.