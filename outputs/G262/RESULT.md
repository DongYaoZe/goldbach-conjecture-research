# G262 RESULT — Heath--Brown decomposition does not create a fixed-target averaging variable

Date: 2026-08-30  
Durable child: `goldbach-g262-260830`  
Logical session: `s_e3071b42cd3584dd6db420d1`

## Verdict

**NEGATIVE CERTIFICATE / THEOREM NEAR-MISS.**

The Heath--Brown identity is algebraically valid and gives very flexible divisor-bounded multilinear coefficients, but for the exact fixed-even-target problem it does **not** create a new averaging variable. Applied to the `q=1` selector atom, every multilinear block still contains the joint reflected factor

\[
\mu\!\left(N-\prod_i n_i\right),
\]

and after grouping product variables it becomes

\[
\sum_{u,v}\alpha_u\beta_v\,\mu(N-uv),
\]

not a separated bilinear form to which a standard Type-I/Type-II estimate automatically applies.

There is a sharp dichotomy.

1. If one estimates Heath--Brown dyadic cells separately, legitimate degenerate cells already require fixed-target bilinear/polynomial Möbius cancellation. A clean `k=3` cell is
   \[
   (\log2)\sum_{r\asymp U}\sum_{s\asymp V}\mu(N-2rs),
   \qquad U,V\asymp N^{1/2}.
   \tag{G262.1}
   \]
   Cauchy reduces its missing part to an averaged family of two-Möbius correlations in the affine forms `N-2s_1r` and `N-2s_2r`; no audited theorem supplies the required every-fixed-`N` uniformity.
2. If instead one preserves the exact cross-`j` cancellations that eliminate such artificial composite-support cells, the full recombination simply reconstructs `Lambda`. The method then returns to the `q=1` prime--Möbius atom; Parent Route121 can further localize its already-collared affine form to the fixed logarithmic divisor `k=2`, giving the parity-restricted two-Möbius correlation
   \[
   -(\log2)\sum_{N^{1/2}L^{-B}<d<N/2}
   \mu(d)\mu(N/2-d)1_{N/2-d\ {
m odd}}.
   \tag{G262.2}
   \]

Thus Heath--Brown is a useful coordinate decomposition, but **HB alone plus the already-audited one-variable BV inputs does not cross the fixed-target obstruction**. The first exact obstruction is frozen at (G262.1) for a blockwise attack, or at (G262.2)/the equivalent `q=1` affine two-Möbius core after exact recombination.

Goldbach remains open.

---

## Averaging source

**No new target averaging source exists.**

The variables averaged by the Heath--Brown identity are only factor variables of the **same** prime-side integer. The target `N` remains fixed throughout.

For a fixed selector-compression modulus `q`, write

\[
C_q(N)=\sum_m\mu(m)\Lambda(N-qm).
\]

Equivalently, on the prime-side variable `n`, use

\[
f_{N,q}(n)=1_{n\equiv N\pmod q}\,
\mu\!\left(\frac{N-n}{q}\right).
\]

Heath--Brown's Lemma 1 is valid for arbitrary `f`, so after coefficient extraction every block has the exact shape

\[
\sum_{n_i}
(\log n_1)\mu(n_{k+1})\cdots\mu(n_{2k})
1_{P\equiv N\pmod q}
\mu\!\left(\frac{N-P}{q}\right),
\qquad P=\prod_{i=1}^{2k}n_i.
\tag{G262.3}
\]

Nothing in (G262.3) averages `N`. Nor may one rely on an outer `q` average: Parent Route121 proves that ordinary smooth/dyadic localization of the actual selector support isolates the singleton `q=1` atom. Therefore any localization-stable theorem must handle the fixed-`q=1` case.

The only genuine averaging variables in (G262.3) are the internal factors `n_i`; using them effectively requires a theorem for the reflected coefficient itself.

---

## Fixed-N audit

### 1. Exact Heath--Brown identity with a fixed reflection

Let

\[
\mu_X(n)=\mu(n)1_{n\le X}.
\]

Heath--Brown's primary Lemma 1 implies, coefficientwise for `n<=x` when `X^k>=x`,

\[
\boxed{
\Lambda
=\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}
\bigl(\log * 1^{*(j-1)} * \mu_X^{*j}\bigr).
}
\tag{G262.4}
\]

Take `x=N-1` and multiply by `mu(N-n)`. Then the `j`th contribution is exactly

\[
\sum_{\substack{b r_1\cdots r_{j-1}d_1\cdots d_j<N}}
(\log b)\mu(d_1)\cdots\mu(d_j)
\mu\!\left(N-b r_1\cdots r_{j-1}d_1\cdots d_j\right),
\tag{G262.5}
\]

with every `d_i<=X`. This is the fixed-`N` audit in one line: the identity factors `Lambda`, but the reflection `mu(N-product)` survives unchanged.

### 2. A legitimate hidden balanced cell

Choose `k=3`, `X=(N-1)^{1/3}`, and the `j=3` term. Heath--Brown's source explicitly permits some dyadic intervals to contain only the integer `1`. Select

\[
n_1=2,\qquad n_4=n_5=n_6=1,
\]

and put `n_2=r`, `n_3=s` in dyadic intervals with

\[
U,V\asymp N^{1/2},\qquad 2rs<N
\]

throughout the box. The resulting individual block is exactly (G262.1). Its coefficients are `log 2`, so there is no coefficient-norm excuse for the difficulty.

The block has `asymp UV asymp N` terms. Termwise absolute values give `O(N)`, missing the required `o(N/log N)` by a full logarithm even before the global HB block count is paid.

### 3. Cauchy does not eliminate fixed N

For

\[
H=\sum_{r\sim U}\sum_{s\sim V}\mu(N-2rs),
\]

Cauchy in `r` gives

\[
|H|^2
\le U\sum_{s_1,s_2}
\sum_{r\sim U}
\mu(N-2s_1r)\mu(N-2s_2r).
\tag{G262.6}
\]

The diagonal `s_1=s_2` contributes at most `U^2V`, hence only

\[
|H|_{\rm diag}\ll U\sqrt V.
\]

For `U~V~sqrt(N)` this is `N^{3/4}`, comfortably below `N/log N`. So the diagonal is **not** the fatal loss in the balanced cell.

The first genuine missing estimate is the off-diagonal family

\[
\boxed{
\sum_{r\sim U}
\mu(N-2s_1r)\mu(N-2s_2r),
\qquad s_1\ne s_2.
}
\tag{G262.7}
\]

The two affine forms in `r` have determinant

\[
2N(s_2-s_1).
\tag{G262.8}
\]

Thus a theorem used here must be uniform for growing coefficients `s_i`, for a discriminant carrying the arbitrary fixed target `N`, and over the whole pair family `(s_1,s_2)`. The parent Route122 audit records that the current polynomial-Möbius inputs do not give this legal every-fixed-target bivariate theorem.

### 4. Common gcds do not generally save the cell

For a fixed factor `C`, set `g=(C,N)`. There is an exact dichotomy:

- if `g` is not squarefree, `mu(N-Cuv)=0` identically;
- if `g` is squarefree, then
  \[
  \boxed{
  \mu(N-Cuv)
  =\mu(g)\mu\!\left(\frac Ng-\frac Cg uv\right)
  1_{(g,\,N/g-(C/g)uv)=1}.
  }
  \tag{G262.9}
  \]

So a nonprimitive cell either vanishes for a square divisor or becomes the **same fixed-target form with a local coprimality selector**. It cannot in general be thrown away as a prime-power degeneration; that prime-AP argument applies to `Lambda` support, not to `mu` support.

For even `N` and `C=2`, (G262.9) is the elementary identity

\[
\mu(N-2d)
=-\mu(N/2-d)1_{N/2-d\ {
m odd}},
\tag{G262.10}
\]

which is precisely the parity restriction in the fixed-`k=2` Route121 slice (G262.2).

---

## Quantitative ledger

Put `L=log N` and retain the parent cutoff

\[
R=\exp((\log\log(3N))^3).
\]

The required scale for this child is

\[
\boxed{o(N/L).}
\tag{G262.11}
\]

### Parent residual geometry

Parent Route111/121 has already removed the actual-modulus Möbius-BV collar through

\[
Q_{\rm BV}=N^{1/2}L^{-B}
\]

(for a suitable fixed `B` depending on the requested log saving). The naked `q=1` survivor can be written as

\[
\sum_{2\le b\le N^{1/2}L^B}
(\log b)
\sum_{Q_{\rm BV}<a<(N-R)/b}
\mu(a)\mu(N-ba).
\tag{G262.12}
\]

The fixed `b=2` localization has length `asymp N` (starting only after `Q_BV`) and is exactly the two-Möbius slice (G262.2). Hence the surviving problem is not restricted to a balanced Type-II window; strongly unbalanced fixed-`b` cells remain.

### Heath--Brown lengths

For fixed identity order `k`, a natural choice is

\[
X=N^{1/k}.
\]

The `k` Möbius variables in the source satisfy `d_i<=X`, but the other product variables are unrestricted apart from the total product. After dyadic decomposition, the number of blocks is

\[
O_k(L^{2k}).
\tag{G262.13}
\]

Thus a strategy that takes a triangle inequality over all HB cells must pay a fixed power `L^{2k}`. For example, the uniform per-cell estimate

\[
O_k(N/L^{2k+2})
\]

would be safely sufficient for (G262.11), while an `O(N)` or even generic `o(N/L)` estimate with no control of the block count is not enough for a naive uniform summation.

### Coefficient norms

After grouping a dyadic block into two product variables `u~U`, `v~V`, before inserting the reflected factor, Heath--Brown coefficients satisfy

\[
|\alpha_u|\le L\,d_{2k}(u),
\qquad
|\beta_v|\le d_{2k}(v),
\tag{G262.14}
\]

(up to harmless fixed-`k` combinatorial constants and with the logarithm on one side). Heath--Brown's Lemma 2 gives fixed-order divisor bounds, so for fixed `k` and every fixed `eps>0`, schematically

\[
\begin{aligned}
\|\alpha\|_1&\ll_k U L^{O_k(1)},
&\|\alpha\|_2&\ll_{k,\varepsilon}U^{1/2+\varepsilon}L^{O_k(1)},\\
\|\beta\|_1&\ll_k V L^{O_k(1)},
&\|\beta\|_2&\ll_{k,\varepsilon}V^{1/2+\varepsilon}L^{O_k(1)}.
\end{aligned}
\tag{G262.15}
\]

These are benign divisor-type norms; they do not themselves lose a power of `N`. But they also do not separate

\[
\mu(N-uv),
\]

so they provide no fixed-target cancellation.

### Balanced Cauchy ledger

For the explicit hard cell `UV~N`, direct absolute values give

\[
|H|\le UV\asymp N.
\]

Cauchy's diagonal gives

\[
\ll U\sqrt V
\]

(or symmetrically `V sqrt U`). At `U~V~N^{1/2}` this is `N^{3/4}` and therefore harmless. To reach (G262.11), however, the aggregate off-diagonal in (G262.6) must save essentially a factor `L^2` relative to its trivial size after squaring. This is an actual two-point Möbius-correlation requirement, not a coefficient-norm estimate.

### Short variables and growing identity order

Taking `k` larger makes each individual Möbius variable shorter, but does not force every grouped factor below the square-root level. Products of short factors and unrestricted zeta factors can still be long, and the reflection remains joint.

Taking `k=k(N)` growing is not covered by the fixed-log ledger above: the family size `L^{2k}`, binomial coefficients, divisor orders, and implicit constants all depend on `k`. A proposal that lets `k` grow must prove a new uniform-in-`k` estimate and pay those costs explicitly. Merely saying “choose `k` large so every Möbius variable is tiny” is not a valid closure.

---

## What parts are genuinely Type I?

There **are** HB regions where the decomposition is useful. If, after grouping, one side is an actual modulus below the already-audited square-root collar and the other side leaves a plain or bounded-variation one-dimensional reflected Möbius progression, Parent Route111's maximal all-residue Möbius-BV mechanism applies after Abel summation. Those are genuine Type-I deletions.

The hostile point is that a generic HB grouped coefficient is itself a divisor convolution. Then the inner object is not an unweighted Möbius progression; expanding that coefficient restores multiple product variables and the fixed reflection. Thus the statement

> “every HB Möbius factor is short, therefore every block is Type I”

is false. Short individual factors do not imply a short **actual modulus** after regrouping, and they do not remove the joint coefficient `mu(N-product)`.

This matches the parent warning that highly unbalanced surviving sectors exist.

---

## Recombination audit: why the artificial hard cells do not prove a lower bound

Equation (G262.1) is an obstruction to a **blockwise theorem interface**, not a claim that an HB piece has large true main term. Heath--Brown's identity contains strong exact cancellation between different `j` contributions on composite integers.

A finite algebra check for `k=3`, `X=10` confirms the primary-source sign convention for every `n<=1000`. For example, at the composite integer `n=286`, the `j=1,2,3` pieces are approximately

\[
2.07944,\quad -8.31777,\quad 6.23832,
\]

and cancel to zero. This is only a sanity check; the exact cancellation is already guaranteed by (G262.4).

Therefore it would also be invalid to take absolute values of all HB cells and infer that their large trivial bounds represent the original prime correlation. The proper conclusion is the dichotomy:

- **separate the cells:** one needs new fixed-target polynomial/two-Möbius cancellation such as (G262.7);
- **preserve the exact cross-cell cancellation:** one is using additional algebra beyond independent Type I/II estimates, and the full recombination returns the original `Lambda` correlation, whose `q=1` fixed-`k=2` core is (G262.2).

This freezes the first exact obstruction without converting an artificial HB component into a false lower bound.

---

## Primary-source ledger

### External theorem actually used

**D. R. Heath-Brown**, “Prime Numbers in Short Intervals and a Generalized Vaughan Identity,” *Canadian Journal of Mathematics* **34** (1982), no. 6, 1365–1377, DOI `10.4153/CJM-1982-095-9`.

- **Lemma / pages:** Lemma 1, printed p. 1367, equations (6)–(8); regrouping discussion on printed p. 1368. Divisor-coefficient estimate used only for the norm ledger: Lemma 2, printed p. 1370.
- **Exact hypothesis:** integer `k>=1`; truncate the Möbius Dirichlet polynomial at `X`; for a sum over `n<=x`, choose `X^k>=x` so the final residual term has no coefficient in the range.
- **Weight hypothesis:** `f(n)` is arbitrary in the identity application; this is why the fixed-reflection choice `f(n)=mu(N-n)` is legal.
- **Dyadic structure:** `O((log x)^(2k))` blocks of the source's equation (8); the `k` Möbius variables are restricted by `2N_i<=X`; some intervals may contain only `1`.
- **Uniformity in residues/targets:** **none is asserted or needed by the identity.** Lemma 1 does not estimate `f`; it only decomposes `Lambda`. Therefore it supplies no theorem-level cancellation uniform in a fixed Goldbach target `N`.
- **Primitive/nonprimitive residues:** not part of Lemma 1. Any such treatment belongs to the subsequent estimate of `f`, and the Möbius gcd audit (G262.9) must be done separately.
- **Coefficient hypotheses:** the source's grouped coefficients are fixed-order divisor-bounded; Lemma 2 supplies the standard fixed-`k` divisor bounds. Constants depend on fixed `k` (and epsilon where used).

No other external theorem is newly invoked in this G262 certificate. The square-root Möbius-BV collar and selector/q-localization facts are accepted **parent project inputs** from Routes 111/118/120/121 as mandated by the task, rather than re-proved here.

---

## Reusable statement

### G262 no-new-average lemma (Heath--Brown fixed-target certificate)

Let `N` be fixed, `q>=1`, `k>=1` fixed, `x<N`, and choose `X` with `X^k>=x`. Define

\[
F_{N,q}(n)
=1_{n\equiv N\pmod q}
\mu\!\left(\frac{N-n}{q}\right)
\]

on the congruence support. Then Heath--Brown Lemma 1 decomposes

\[
\sum_{n\le x}\Lambda(n)F_{N,q}(n)
\]

into `O_k((log x)^(2k))` dyadic multilinear forms whose exact final arithmetic factor is

\[
F_{N,q}\!\left(\prod_i n_i\right).
\]

Consequently:

1. **fixed target is preserved:** no average over `N` is introduced;
2. **grouping does not separate the reflection:** writing the product as `uv` yields `mu((N-uv)/q)` jointly in `u,v`;
3. **degenerate cells are unavoidable in the source decomposition:** singleton-1 intervals are legal, and for `q=1`, `k=3` the block family includes balanced cells of the form (G262.1);
4. **generic Cauchy requires a new two-point Möbius input:** in the balanced example it produces (G262.7) with discriminant (G262.8); the diagonal alone is harmless, but the off-diagonal is not controlled by the identity;
5. **common gcds are not a general escape:** they obey the exact reduction (G262.9);
6. **full exact recombination gives no new theorem:** it recovers the original prime--Möbius correlation, and a localization-stable selector theorem must in particular control the `q=1` atom and hence the fixed-target two-Möbius slice (G262.2) after the parent collar.

Therefore a Heath--Brown-based closure of the current Goldbach route requires an **additional theorem** that supplies fixed-target cancellation for the reflected bilinear/multilinear Möbius factor (or an equally strong cross-cell cancellation theorem). The identity alone and the currently accepted one-variable Type-I/BV inputs do not imply `o(N/log N)`.

This statement is reusable as a theorem-interface guardrail: a proposed “HB Type I/II” lemma is incomplete unless it explicitly names the estimate that controls `mu(N-uv)` at fixed `N`, including its discriminant/gcd uniformity and the cost of all HB dyadic blocks.

---

## Goldbach

**OPEN.** No closure of the binary Goldbach conjecture is claimed or obtained here.
