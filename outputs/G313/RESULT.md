# G313 RESULT — selected-residue fixed-fiber theorem from KKL/MTW machinery

Date: 2026-08-30  
Durable child: `goldbach-g313-260830`  
Logical session: `s_b14ae0e317b033628ac1aec4`

## Verdict

**No new post-Bombieri–Vinogradov anisotropic dyadic region is proved by the published KKL 2026 + MTW/MRTTZ machinery for the fixed-target Route111 core. The first exact missing ingredient is a selected-residue / pointed-basepoint transference theorem. Goldbach remains OPEN.**

The audit sharpens G258 in two directions.

1. **KKL's growing-coefficient scale is not the obstruction.** For the bilinear direction `a h`, coefficient size `A`, parameter length `B`, and ambient scale `AB~N`, KKL Theorem 1.6 permits exactly the natural upper scale `B ~ N/A`.
2. **The missing quantifier is the basepoint/residue.** KKL concatenates box norms after averaging the ambient basepoint; MTW/MRTTZ retain a dense common translate (or an almost-all basepoint). Route111 instead fixes one adversarial even `N` and, for each varying `a`, selects the residue `N mod a`. Published global Gowers uniformity of Möbius does not supply this selected-fiber estimate.

There is also a full-route guardrail missed by a naive reading of G258: the one-Cauchy hyperbolic second moment has a genuine diagonal `~1/B`. It is therefore only a **long-`B`** interface and cannot cover the fixed `b=2` atom highlighted by Route121/126. Any theorem sufficient for all of Route111 must preserve the outer Möbius sign and cannot promise ordinary `b`-localization stability unless it is strong enough to solve that atom.

---

## 1. Route111 scale and full family-count ledger

Route111 leaves

\[
\mathcal R(N)=
\sum_{2\le b\le N^{1/2}L^{B_0}}(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}
\mu(a)\mu(N-ab),
\qquad
Q_{\rm BV}=N^{1/2}L^{-B_0},
\tag{1}
\]

with `L=log N`. Route117 allows central endpoint collars with arbitrary logarithmic precision.

A deterministic smooth dyadic block is

\[
S_{A,B}(N;W)=
\sum_{a\asymp A}\sum_{b\asymp B}
\mu(a)\mu(N-ab)W(a,b),
\tag{2}
\]

where `W` is fixed independently of the signs,

\[
A\gtrsim N^{1/2}L^{-B_0},
\qquad AB\lesssim N.
\tag{3}
\]

There are `O(L^2)` `(A,B)` boxes and the physical `log b` costs at most one power of `L`. Hence a normalized bound `O(L^{-J})` on each box gives total

\[
O(NL^{3-J}).
\tag{4}
\]

Thus `J>4` is enough for `o(N/L)`; any fixed extra polylog loss is absorbed by requesting the corresponding spare powers. All gcd/nonprimitive fibers remain included.

---

## 2. The one-CS hyperbolic norm is only a long-fiber theorem

G258's exact one-Cauchy inequality is

\[
\left|
\mathbb E_{a,b}\mu(a)g(N-ab)W(a,b)
\right|
\le
\left(
\mathbb E_a
\left|\mathbb E_b g(N-ab)W(a,b)\right|^2
\right)^{1/2}.
\tag{5}
\]

For `g=mu`, expanding the square produces

\[
\mu(N-ab_0)\mu(N-ab_1),
\qquad
(N-ab_1)-(N-ab_0)=-a(b_1-b_0).
\tag{6}
\]

The diagonal `b_0=b_1` has normalized size `asymp 1/B`. Therefore the direct long-fiber target

\[
\boxed{
\sum_{a\asymp A}
\left|\sum_{b\asymp B}\mu(N-ab)W(a,b)\right|^2
\ll_J AB+A B^2L^{-2J}
}
\tag{7}
\]

would imply

\[
|S_{A,B}|\ll N(B^{-1/2}+L^{-J})
\tag{8}
\]

when `AB~N`.

If the total reconstruction loss is `L^F`, the diagonal is harmless only for

\[
B\gg L^{2(F+1)+\varepsilon}.
\tag{9}
\]

With the simple `F=3` ledger from two dyadic counts plus `log b`, `B>>L^{8+epsilon}` is safe.

**Consequently (7) cannot be the full Route111 theorem.** At bounded `B`, especially `b=2`, its diagonal is order one. This is the positive-norm manifestation of Route126's localization no-go.

---

## 3. Weakest full-route fixed-fiber bridge

To respect Route126, the weakest useful full-route statement should apply only to the **one canonical signed Route111 aggregate**, not uniformly after arbitrary `b` localizers.

Let `w_N(a,b)` be the exact deterministic post-BV weight, including the inequalities in (1), already-certified endpoint collars, and the normalized factor `(log b)/L`. Define

\[
\mathcal T_N(g)
=
\frac1N\sum_{a,b}\mu(a)g(N-ab)w_N(a,b).
\tag{10}
\]

The minimal Gowers-transference statement sufficient for the route is the Möbius-specialized fixed-fiber inequality

\[
\boxed{
|\mathcal T_N(\mu)|
\ll
L^C\|\mu\|_{U^s([1,N])}^{c}+L^{-J}
}
\tag{11}
\]

for fixed `s,c,C` and arbitrary fixed `J`, uniformly for **every prescribed even `N`**.

MTW Proposition 4.1 gives, for all fixed `s,M`,

\[
\|\mu\|_{U^s([1,N])}\ll_M L^{-M}.
\tag{12}
\]

Choosing `M` large makes (11) `o(L^{-2})`; because `(log b)/L` is already inside `w_N`, this yields `R(N)=o(N/L)`.

Equation (11) is intentionally **not** promised uniformly after inserting arbitrary smooth/dyadic `b` localizers. Such stability would isolate `b=2` and strengthen the theorem to the every-target fixed-slope two-Möbius problem.

For the long-`B` sector alone, (7) is the more concrete selected-residue box theorem.

---

## 4. What “selected residue / pointed fiber” means

For fixed `a`,

\[
x=N-ab
\quad\Longrightarrow\quad
x\equiv N\pmod a.
\tag{13}
\]

Thus the reflected values occupy one residue class modulo the same `a` being averaged.

After one Cauchy, the local quantity

\[
\left|\mathbb E_b g(N-ab)W(a,b)\right|^2
\tag{14}
\]

is a **pointed** degree-one box based at the fixed target `N` and direction `a`. A standard KKL box norm instead averages the ambient basepoint `x` as well. Equivalently, in argument coordinates, (14) uses a residue-class measure of relative density about `1/A`, and that residue indicator depends on the varying parameter `a`.

This is the exact measure mismatch.

---

## 5. KKL 2026: anisotropic coefficient scale passes, selected-basepoint scale fails

Primary source: N. Kravitz, B. Kuca, J. Leng, *Quantitative concatenation for polynomial box norms*, Adv. Math. 489 (2026), 110820; arXiv:2407.08636.  
Source archive SHA-256: `1ac0b040d42e3067e6e0a147cc44e7bb5306841f1f4e229fec9e12fb4a7295fc`.

### Theorem 1.1, pp. 4–5

KKL control dense ambient polynomial counting operators

\[
\sum_{\mathbf x\in\mathbb Z^D}
\mathbb E_z f_0(\mathbf x)\prod_j f_j(\mathbf x+\mathbf p_j(z))
\tag{15}
\]

by one global box norm with polynomial losses in the density parameter.

### Theorem 1.6, p. 6

For coefficients bounded by `V`, parameter length `K`, degree `d`, and ambient side `X`, the theorem permits

\[
C\delta^{-C}\le K\le T(X/V)^{1/d}.
\tag{16}
\]

For the frozen direction `P(b)=-ab`, set

\[
V\asymp A,\qquad K\asymp B,\qquad X\asymp AB,\qquad d=1.
\tag{17}
\]

Then the upper condition is exactly

\[
B\lesssim X/A\asymp B.
\tag{18}
\]

So **the large coefficient `a` and the anisotropy `A*B~N` are not the fatal KKL issue.**

### Theorem 1.10, p. 7

KKL's quantitative concatenation theorem converts an average over variable polynomial directions of **global basepoint-averaged box norms** into a global box norm, under

\[
C\delta^{-C}\le H\le M,
\qquad H^dMV\le X.
\tag{19}
\]

Its proof repeatedly Cauchy-Schwarz/vdC-differences and shifts the ambient basepoint.

Route111 supplies pointed boxes (14), not global boxes. Two natural attempted embeddings fail:

- selecting the box basepoint `x=N` is a sparse/pointed restriction absent from KKL;
- rewriting the arguments as one progression `x congruent N (mod a)` makes the ambient residue indicator depend on `a`, whereas KKL concatenation averages directions for one fixed ambient function.

Freezing `a` removes the very cross-`a` concatenation being sought. If one nevertheless pays the residue density `~1/A`, KKL's polynomial `delta^{-C}` loss gives only a condition of schematic size `B >= A^C`, with no published constant allowing a certified near-square-root post-BV range.

**KKL therefore provides the right direction-concatenation technology, but not selected-residue transference.**

There are no primitive/nonprimitive character hypotheses in KKL; that issue is simply outside its theorem language.

---

## 6. MTW 2026: the Möbius U-norm input exists, but the GVN has the wrong geometry

Primary source: L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103; arXiv:2405.12190.  
Source archive SHA-256: `49ee006a06881898376e03f111ed1bc708bb25448087a5369cf04f93e25b39e9`.

### Theorem 1.2, pp. 2–3

For fixed **univariate** polynomials `P_i`, MTW obtain arbitrary-log cancellation for

\[
M^{-(d+1)}
\sum_{n\le M^d}\sum_{m\le M}
\prod_i\mu(n+P_i(m)).
\tag{20}
\]

The common translate `n` is macroscopically averaged.

The paper explicitly remarks on p. 2 that the Tao–Ziegler result is multivariate, but that extending **Proposition 3.1** to multivariate polynomials would be needed for the analogous quantitative extension.

### Proposition 3.1, pp. 6–9

The quantitative GVN permits an arbitrary 1-bounded parameter weight, but requires a dense common `n` average and, for the leading coefficient,

\[
|c_k|\le M^{\eta}
\tag{21}
\]

with fixed small `eta`.

Freezing `a` and trying `P(b)=-ab` gives coefficient `A` and parameter length `B`, hence would require

\[
A\le B^{\eta}.
\tag{22}
\]

This fails throughout the post-BV square-root corridor, where `A` is at least square-root up to logarithms while `B` is at most square-root up to logarithms. Thus MTW Proposition 3.1 already fails the coefficient ledger for this direct embedding.

### Proposition 4.1, p. 9

The needed number-theoretic input is available:

\[
\boxed{\|\mu\|_{U^k[M]}\ll_A(\log M)^{-A}.}
\tag{23}
\]

### Theorem 1.3 / Corollary 1.4

MTW's one-dimensional versions are averaged in absolute value over the other variable and give **almost all** basepoints; Corollary 1.4 explicitly contrasts this with the conjectural all-`n` statement. A fixed Goldbach target cannot be selected from an almost-all conclusion.

The proof of Theorem 1.2 is exactly Proposition 3.1 + Proposition 4.1. There is no hidden fixed-fiber upgrade.

---

## 7. MRTTZ: multivariate polynomial parameters still retain the common-shift average

Primary source: K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Annals of Mathematics (2023); arXiv:2007.15644.  
Source archive SHA-256: `f906c17cfefba942a46df1e7f6ae76a5a21ce09cae63eccce088fc9d3a2bf677`.

### Theorem 1.10, p. 10

For multivariate polynomial parameters `m in [X^epsilon]^r`, the theorem states for Liouville

\[
\mathbb E_{\mathbf m}
\left|\mathbb E_{n\le X}
\prod_i\lambda(n+P_i(\mathbf m))\right|=o(1).
\tag{24}
\]

This is genuinely multivariate in the polynomial parameter, but it **still averages the common translate `n`**. Page 11 notes that taking the short Chowla shift bounded would amount to solving Chowla.

### Proof architecture, Section 7

The proof allows an arbitrary unimodular parameter coefficient but retains `E_n`; Tao–Ziegler box norms are concatenated to Gowers norms and ultimately reduced to

\[
\sup_M\mathbb E_{n\le X-M}
\|f\|_{U^s[n,n+M]}=o(1),
\tag{25}
\]

i.e. short-interval Gowers uniformity **on average over the basepoint**.

Therefore the qualitative multivariate proof does not furnish a uniform estimate at the prescribed Goldbach target either. For G313 it is proof architecture; MTW supplies the explicit quantitative Möbius Gowers theorem.

---

## 8. Exact missing proposition and absence of a new region

The long-fiber missing arithmetic theorem can be stated directly as

\[
\boxed{
\sum_{a\asymp A}
\left|\sum_{b\asymp B}\mu(N-ab)W(a,b)\right|^2
\ll_J AB+A B^2L^{-2J}
}
\tag{26}
\]

uniformly for every fixed even `N`, every post-BV dyadic `A,B`, and predetermined smooth `W`. A more structural route would prove a **selected-residue/pointed box transference** that derives (26) from a Möbius-compatible relative Gowers norm.

For bounded/short `B`, (26) is intrinsically insufficient because of its diagonal. The exact full-route missing bridge is therefore the sign-preserving canonical fixed-fiber GVN (11), or an equivalent theorem for the one fixed signed aggregate that is not stable under isolating `b=2`.

The published KKL/MTW/MRTTZ machinery does not prove either theorem in any new post-BV dyadic region. The application fails at the basepoint/residue measure before an exponent optimization can produce a polygon.

This is a **theorem-interface negative result**, not an impossibility theorem for future selected-fiber concatenation.

---

## 9. Primary-source ledger

| Source | Exact input audited | Averaging variable / uniformity | Relevance / failure |
|---|---|---|---|
| KKL 2026, Thm. 1.1, pp. 4–5 | multidimensional polynomial count -> global box norm | dense ambient `x`, scalar polynomial parameter | right polynomial directions; wrong basepoint measure |
| KKL 2026, Thm. 1.6, p. 6 | growing coefficients, `C delta^{-C} <= K <= T(X/V)^{1/d}` | dense ambient `x` | `V=A,K=B,X=AB` scale is compatible |
| KKL 2026, Thm. 1.10, p. 7 | quantitative concatenation of variable-direction box norms | global box norms averaged over `h` | no pointed/selected-residue box theorem |
| MTW 2026, Thm. 1.2, pp. 2–3 | arbitrary-log Möbius polynomial patterns | dense common shift `n`, univariate parameter | fixed `N` cannot be substituted |
| MTW 2026, Prop. 3.1, pp. 6–9 | quantitative GVN, arbitrary parameter weight | dense `n`; `|c_k|<=M^eta` | direct `P(b)=-ab` needs `A<=B^eta`, fails post-BV |
| MTW 2026, Prop. 4.1, p. 9 | `||mu||_{U^k[M]} << log^{-A} M` | global additive Gowers norm | desired arithmetic input exists |
| MTW 2026, Thm. 1.3 / Cor. 1.4 | single-average variants | almost all other variable | wrong quantifier for adversarial fixed `N` |
| MRTTZ, Thm. 1.10, p. 10 | multivariate polynomial parameters | still dense common shift `n` | multivariate parameter alone does not solve fixed fiber |
| MRTTZ Section 7 | box norms -> concatenation -> short-interval Gowers | average over short-interval basepoint | fixed target may be exceptional |

None of these theorems has a Dirichlet-character primitive/nonprimitive hypothesis; a successful Route111 theorem must simply retain all gcd/residue fibers.

---

## Goldbach OPEN

Classification:

- coefficient/anisotropy mismatch with KKL Theorem 1.6: **NO — scale is compatible**;
- selected-residue/pointed-basepoint transference in KKL: **MISSING**;
- MTW global Möbius Gowers input: **AVAILABLE**;
- MTW direct GVN in post-BV `P(b)=-ab` geometry: **NOT APPLICABLE**;
- MRTTZ multivariate theorem gives every fixed common shift: **NO**;
- one-CS hyperbolic norm suffices for bounded `B`: **NO, exact diagonal obstruction**;
- new unconditional post-BV anisotropic region from KKL + MTW/MRTTZ: **NONE CERTIFIED**;
- exact long-fiber missing proposition: **(26)**;
- exact weakest full-route bridge consistent with Route126: **canonical nonlocalizable fixed-fiber GVN (11)**;
- Goldbach conjecture: **OPEN**.
