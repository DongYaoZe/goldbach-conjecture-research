# Parent Route 022 — exact semiprime `nu` envelope and why higher-order Heath--Brown does not remove the bad window

Date: 2026-08-29

Status: **[proved direct-semiprime exponent geometry; decomposition obstruction repaired by G52 and Route025]**. For Goldbach-sized residues, the direct two-prime modulus geometry of Lichtman's `MainProp` has an exact good/bad phase diagram in the convolution exponent `nu`. The bad region is a whole interval, not a point. G52 showed that this local envelope cannot by itself be promoted to an integer-side Heath--Brown impossibility statement, because legal subproduct regrouping changes `nu`. Route025 then restored a narrower joint obstruction by simultaneously fixing the semiprime factor proportions.

This does not rule out a different combinatorial identity or cancellation between different Heath--Brown `j`-layers.

Primary source: Jared Duker Lichtman, arXiv:2309.08522, `MainProp`, `DoubleDivisor`, and the Heath--Brown identity in the recovered primary TeX.

## 1. MainProp exponent system at Goldbach residue size

Put

\[
N=x^\nu,\qquad Q_i=x^{u_i},\qquad |a|=x^{1+o(1)},\qquad \theta=\frac7{32}.
\]

Ignoring only fixed positive epsilon slack, the necessary conditions are

\[
u_1<\nu,
\tag{A}
\]
\[
2\nu+u_2+2u_3<1,
\tag{B}
\]
\[
\theta+\nu+u_1+5u_2+2u_3<2,
\tag{C}
\]
\[
2\theta(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2.
\tag{D}
\]

For a direct squarefree semiprime modulus `pr`, at most two of the three slots are nontrivial.

## 2. Exact upper envelope for direct semiprime total exponent

Let

\[
T=u_1+u_2+u_3.
\]

Solving the six one-/two-slot linear programs gives a particularly simple upper envelope. G52 independently extended the exact LP through the full range `0<nu<1/2` allowed by the proposition's geometry; `MainProp` itself does **not** assume `nu<=1/3`. On `0<nu<1/3` the first three branches below suffice, while the full envelope is recorded after them.

### Low-`nu` branch: use `Q2,Q3`

Set `u1=0`. The optimum is obtained from (B) and (C):

\[
u_2+2u_3=1-2\nu,
\]
\[
5u_2+2u_3=2-\theta-\nu.
\]

Hence

\[
\boxed{
T_{23}(\nu)
=
\frac58-\frac{\theta}{8}-\frac78\nu
=
\frac{153}{256}-\frac78\nu.
}
\tag{1}
\]

### High-`nu` branch: use `Q1,Q2`

Set `u3=0`. The optimum is obtained at the boundary `u1=nu` and (C):

\[
\boxed{
T_{12}(\nu)
=
\frac{2-\theta+3\nu}{5}
=
\frac{57}{160}+\frac35\nu.
}
\tag{2}
\]

### Middle branch: use `Q1,Q3`

Set `u2=0`. Conditions (A) and (B) give

\[
\boxed{T_{13}(\nu)\le\frac12.}
\tag{3}
\]

The three bundled one-slot configurations are always below the corresponding two-slot envelope and were independently audited in G50.

Therefore the direct-semiprime supremum is

\[
\boxed{
T_{\max}(\nu)
=
\max\left\{
\frac{153}{256}-\frac78\nu,
\frac12,
\frac{57}{160}+\frac35\nu
\right\}.
}
\tag{4}
\]

The source inequalities are strict, so equality in this closure does not give a usable `T` at the endpoint.

## 3. Exact bad convolution window

The low branch meets `1/2` when

\[
\frac{153}{256}-\frac78\nu=\frac12,
\]

i.e.

\[
\boxed{\nu=\frac{25}{224}\approx0.1116071429.}
\tag{5}
\]

The high branch meets `1/2` when

\[
\frac{57}{160}+\frac35\nu=\frac12,
\]

i.e.

\[
\boxed{\nu=\frac{23}{96}\approx0.2395833333.}
\tag{6}
\]

Thus

\[
\boxed{
\frac{25}{224}\le\nu\le\frac{23}{96}
\quad\Longrightarrow\quad
T_{\max}(\nu)\le\frac12.
}
\tag{BAD-NU}
\]

Outside this interval the **factor-size geometry alone** admits some direct semiprime boxes with `T>1/2`:

- for `nu<25/224`, the `Q2,Q3` assignment works for `T<T23(nu)`;
- for `nu>23/96`, the `Q1,Q2` assignment works for `T<T12(nu)`.

In particular `nu=1/5` is a convenient interior witness, not the unique obstruction.

The maximum of the low branch as `nu->0` is

\[
\boxed{\frac{153}{256}\approx0.59765625,}
\]

exactly the familiar large-residue level appearing in Lichtman's Goldbach application. This gives a useful geometric interpretation: a two-prime modulus can approach that level only when the singled convolution variable is extremely short; it cannot maintain that level uniformly across the Type-II convolution range.

## 4. `DoubleDivisor` does not create extra modulus factors

Lichtman's `MainProp` proof first splits the original `q2,q3` into rough/smooth parts, writes the rough product as

\[
r=q_2'q_3',
\]

and then Cauchy--Schwarz creates two copies `r1,r2`. In the final invocation of `lemma:Factorable`, each copy is expanded back into its own `q2' q3'` factors. Therefore the variables `r1,r2,s1,s2` in the quintilinear expression are copies of the **same original modulus-factor roles**; they do not give a squarefree semiprime `pr` any extra intrinsic factorization.

For a literal `pr`, the direct one-/two-slot enumeration of G50 is still exhaustive.

The separate Proposition `DoubleDivisor` is an absolute average over all moduli `q~Q`, so it automatically controls any semiprime subset **when its sequence hypotheses apply**. But it only applies to components of the counted integer having two explicit large rough variables `n1,n2`, with

\[
Q\le \left(\frac{x}{M}\right)^{2/3-o(1)}.
\tag{7}
\]

It does not turn an arbitrary Type-II component into a semiprime-modulus theorem.



### Full G52 extension through `0<nu<1/2`

G52's exact rational vertex enumeration gives

\[
T_{\max}(\nu)=
\begin{cases}
153/256-7\nu/8,&0<\nu\le25/224,\\
1/2,&25/224\le\nu\le23/96,\\
57/160+3\nu/5,&23/96\le\nu\le103/256,\\
1-\nu,&103/256\le\nu<1/2.
\end{cases}
\]

The source epsilon losses make the two endpoints of the plateau strictly bad for `T>1/2`.  The corrected final role map in the proof of `MainProp` is

\[
Q\mapsto Q_1,\qquad R\mapsto Q_3',\qquad S\mapsto Q_2',
\]

not the reversed `R=Q_2',S=Q_3'` assignment used in an earlier parent note.

## 5. What the Heath--Brown examples actually obstruct after regrouping audit

Lichtman's proof writes a Heath--Brown identity and then dyadically organizes the resulting variables. The first parent draft treated individual balanced variables as if they had to be the `N`-slot of MainProp. G52 found that this is too rigid: within one fixed `j`-subsum, several unweighted variables may sometimes be grouped before invoking MainProp.

### `k=3` and `k=4`: the original balanced witnesses are escapable

For `k=3,j=3`, the legal block with six variables of size `x^(1/6)` has individual exponent `1/6` in the bad interval, but two unweighted `n_i` variables can be grouped into a coefficient at scale

\[
N\asymp x^{1/3}.
\]

The localized two-divisor convolution is divisor-bounded, rough-supported, and satisfies the required Siegel--Walfisz condition by a standard small-modulus fundamental-lemma / large-modulus trivial split. Since `1/3` is to the right of the bad interval, the factor-size geometry again permits some semiprime levels above `1/2`.

Likewise, for `k=4,j=4`, grouping two of the four unweighted `n_i~x^(1/8)` variables gives

\[
N\asymp x^{1/4},
\]

again to the right of the bad interval. Thus the original `k=3` and `k=4` examples are obstructions only to the *specific one-variable grouping used in the first draft*, not to all standard regroupings.

### `j=5`: integer regrouping alone is not enough to decide the block

For every `k>=5`, the `j=5` layer contains the legal block

\[
m_1=\cdots=m_5=1,
\qquad n_1,\ldots,n_5\asymp x^{1/5}.
\tag{9}
\]

Within this **single fixed `j=5` layer**, a product of one original positive-length factor has exponent `1/5`, while a product of two has exponent `2/5`. G52 correctly observed that `MainProp` itself allows the latter exponent and that its factor-size envelope satisfies `Tmax(2/5)=477/800>1/2`. Hence the old claim that the block is invariant under ordinary within-layer regrouping is false **if one also optimizes the semiprime factor proportions**.

However, `Tmax` contains a hidden maximization over those proportions. Route025 fixes a balanced semiprime box `p,r~x^(1/4)` and enumerates all nine slot maps. At `nu=2/5,T=1/2`, feasibility occurs only when the smaller prime exponent lies in `[1/10,1/5]`; the balanced point `1/4` fails every map. Thus ordinary regrouping does not remove the **joint balanced-semiprime** witness, although it does refute the earlier integer-side-only obstruction. `DoubleDivisor` still does not cover this block at beyond-square-root modulus level.

### But for `k>=6`, Route023 shows exact cross-`j` cancellation

Route023 computes the pure `m_i=1` sector exactly. If

\[
A_j(n)=\sum_{n_1\cdots n_j=n}\log n_1,
\]

then

\[
A_j(n)=\frac{\tau_j(n)}j\log n.
\]

For squarefree `n` with `r` prime factors, the cross-layer coefficient is therefore

\[
\log n\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}j^{r-1}.
\]

Finite differences give zero for every `2<=r<=k`. In particular, when `k>=6` and

\[
n=p_1\cdots p_5,\qquad p_i\asymp x^{1/5},
\]

the cutoff `m_i<=2x^(1/k)` forces every allowed `m_i=1`, and the complete contribution of the canonical five-factor composite cancels **pointwise across the `j`-layers**.

Thus the safest conclusion is:

\[
\boxed{
\begin{minipage}{0.86\linewidth}
The exact MainProp bad-`nu` window is real, but it is only a local constraint. G52 removes the original integer-side `k=3,4` witnesses and shows that even the `j=5` block may be moved to `nu=2/5` for favorable semiprime factor proportions. Route025 restores a joint within-layer witness by fixing the balanced semiprime proportions, while Route023 shows that exact cross-`j` cancellation can still remove the corresponding composite sector. Thus no universal Heath--Brown impossibility theorem follows.
\end{minipage}}
\tag{HB-REFINED}
\]

## 6. Current combinatorial loophole

The remaining question is no longer whether *some* bad individual HB box exists. It is whether one can preserve enough of the binomial cancellation to eliminate all bad-medium composite pieces while still obtaining coefficient sequences compatible with the available large-residue estimates.

Route023 rewrites the full cancellation using the unexpanded geometric-series form of the Heath--Brown identity; that is now the preferred continuation. A complete cross-layer cancellation merely reconstructs `Lambda`, so a useful argument must be a **partial regrouping** rather than total cancellation.

## 7. Consequence for the current Goldbach route

The promising observation that semiprime parity has constant sign,

\[
\mu(pr)=+1,
\]

still narrows the desired new theorem: one can target semiprime-supported modulus weights rather than arbitrary Möbius weights. But the existing Lichtman machinery does not become directly sufficient merely by changing the order of the prime decomposition.

A viable continuation must do at least one of:

1. prove a large-residue distribution theorem specialized to semiprime moduli that survives the bad-`nu` window;
2. retain cancellation between several Heath--Brown/Vaughan layers instead of estimating them separately;
3. combine `DoubleDivisor` with a new estimate for the residual balanced/multi-medium components;
4. return to Route021's arithmetic-modulus-weighted quintilinear target.

## 8. Classification

- formulas (1)--(4): **proved_lemma by exact linear optimization**;
- exact bad window `[25/224,23/96]`: **proved_lemma**;
- `nu=1/5` is the only bad convolution length: **refuted**;
- the original `k=3,4` balanced witnesses are invariant under within-layer regrouping: **refuted by G52**;
- the fixed `j=5` all-`n` block is universally removed by `nu=2/5` regrouping: **false; G52 removes it only after optimizing semiprime proportions, while Route025 shows the balanced factor ratio still fails all slot maps**;
- the canonical `k>=6` five-factor composite survives exact cross-`j` summation: **refuted by Route023 finite-difference cancellation**;
- `DoubleDivisor` alone covers the bad balanced components: **refuted by its size condition**;
- useful partial cross-`j` regrouping can eliminate the entire bad-`nu` region without reconstructing `Lambda`: **open**;
- specialized semiprime large-residue theorem exists in current literature: **not located**;
- Goldbach conjecture: **open**.
