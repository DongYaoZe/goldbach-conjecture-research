# G500 TRACE — current-theorem audit for Route212 variable-affine two-Möbius H4 correlations

Date: 2026-08-30
Durable child: `goldbach-g500-260830`

## Scope / discipline

Task: audit primary literature through 2026 for a literal theorem attachment to the Route212 beyond-joint-root H4 bulk, or identify the sharp theorem-interface failure.

Hard constraints observed:
- fixed adversarial Goldbach target `N` throughout;
- no target average invented;
- retained Möbius signs and component-vs-whole distinction;
- only `outputs/G500` written;
- no Lean/lake; no push; no destructive git operation.

No sibling-independent-duplicate isolation was specified in `tasks/G500.md`. Route212 explicitly cites G479, so `outputs/G479/RESULT.md` was read as the exact reduction input.

## 1. Exact Route212 interface reconstructed

From Route212/G479 the normalized H4 equation is

\[
Ek+Bun=C,\qquad BXY\asymp C,
\]

with outer sign containing

\[
\mu(E)\mu(u)\mu(n).
\]

On `E\asymp Q`, the small initial complementary range is already thin; the genuine bulk is

\[
k\asymp K:=C/Q\asymp BXY/Q.
\]

For fixed `(u,k)`, put

\[
d=(Bu,k),\qquad a=Bu/d,\qquad b=k/d,\qquad C'=C/d.
\]

Solvability forces `d|C`. Since `(a,b)=1`, all solutions of

\[
bE+an=C'
\]

are

\[
E=E_0-at,\qquad n=n_0+bt,
\]

with exact determinant identity

\[
\boxed{\Delta:=bE_0+a n_0=C'.}
\]

The exact interval length is

\[
T_{u,k}\asymp \min(Q/a,Y/b)
= d\min\!\left(\frac Q{Bu},\frac Yk\right),
\]

and on generic bulk layers this has power-scale size `Q/(BX)` up to the inherited gcd factor.

The signed inner component is

\[
S_{u,k}=\sum_{t\in I_{u,k}}
\mu(n_0+bt)\mu(E_0-at)W_{u,k}(t).
\]

The target is not to bound each `S_{u,k}` separately and then pay the `u,k` family absolutely: Route212 requires a joint signed bulk estimate after restoring `mu(u)` and `log k`.

## 2. New exact determinant lower bound used in the literature audit

On the dyadic bulk, `u\asymp X` and `k\asymp C/Q`. Hence, with absolute dyadic constants,

\[
d\le Bu\ll BX\quad\Longrightarrow\quad
C'=C/d\gg C/(BX)\asymp Y,
\]

and

\[
d\le k\ll C/Q\quad\Longrightarrow\quad
C'=C/d\gg Q.
\]

Therefore

\[
\boxed{|\Delta|=C'\gg \max\{Y,Q\}.}
\]

This is a useful hostile guardrail: the Route212 affine pair cannot be placed inside a theorem whose affine coefficients/intercepts/determinant are all only polylogarithmic, on any macroscopic-`Y` live state.

A transient finite checker verified the determinant identity and these dyadic lower bounds on 171,343 solvable synthetic bulk tuples. This is only a sanity check; the inequalities themselves are elementary consequences of the exact algebra.

## 3. Reflected Liouville normalization: the closest geometric model

On nonzero Möbius support,

\[
\mu(m)=\lambda(m)\mu^2(m).
\]

Ignoring neither squarefreeness nor signs, the two-Möbius factor can be written

\[
\mu(n)\mu(E)=
\lambda(n)\lambda(E)\mu^2(n)\mu^2(E).
\]

For Liouville alone, complete multiplicativity gives

\[
\lambda(n)\lambda(E)
=\lambda(ab)\lambda(an)\lambda(bE).
\]

Since `an+bE=C'`, setting `x=an` gives the reflected fixed-sum geometry

\[
\boxed{\lambda(n)\lambda(E)
=\lambda(ab)\lambda(x)\lambda(C'-x).}
\]

However the exact H4 component still carries:
- squarefree selectors `mu^2(n)mu^2(E)`;
- the arithmetic progression / interval determined by `x=an`;
- moving `(a,b,C')` tied to `(u,k)`;
- the outer signed `mu(u)` and complementary `log k` family.

Thus a theorem for the **whole** reflected Liouville convolution is not automatically a theorem for this component.

## 4. Primary literature audit — exact reflected/fixed-sum results

### 4.1 Mangerel 2024, unconditional reflected Liouville convolution

Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117.
Primary source: https://arxiv.org/abs/2404.12117

Theorem 1.2 proves, for all sufficiently large integers `M`,

\[
\left|\sum_{1\le m<M}\lambda(m)\lambda(M-m)\right|<M-1.
\]

This is the closest literal geometry found: fixed adversarial sum, unweighted, all sufficiently large target scales.

But it is only strict non-extremality. The paper explicitly remarks that even a bound

\[
|\mathcal L_\lambda(M)|<M-g(M)
\]

with a sufficiently fast increasing `g(M)=o(M)` would be substantially stronger. It does not prove `o(M)`, a fixed positive proportion saving, or `M(log M)^{-A}` cancellation.

Route212 needs arbitrary-log cancellation on a restricted squarefree/AP component, not merely one sign change in the whole convolution. Therefore Theorem 1.2 does **not** attach.

### 4.2 Mangerel 2024/2025 GRH sign-pattern theorem

A. P. Mangerel, *On Shusterman's Goldbach-type problem for sign patterns of the Liouville function*, arXiv:2412.17199.
Primary source: https://arxiv.org/abs/2412.17199

Assuming GRH, Proposition 1.4 gives for prime `M` at least

\[
M\exp(-C(\log\log M)^6)
\]

occurrences of every sign pattern `(lambda(m),lambda(M-m))`.

This remains conditional, controls the full reflected convolution rather than the Route212 component, and does not imply the required mean cancellation with arbitrary log saving. It is recorded as geometric evidence, not an unconditional attachment.

## 5. Primary literature audit — newest quantitative two-point theorems

### 5.1 Tao–Teräväinen, arXiv:2512.01739v2 (25 Apr 2026)

Terence Tao and Joni Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*.
Primary source: https://arxiv.org/abs/2512.01739
Version audited: v2, 2026-04-25.

Theorem 3.1 gives a natural-average two-point estimate outside a common exceptional set of scales. For a small absolute `c>0`, it is uniform for

\[
W\le \mathcal L^c,\qquad b,h_1,h_2=O(\mathcal L^c),\qquad h_1\ne h_2,
\]

and yields a `mathcal L^{-c}` saving for suitable 1-bounded multiplicative functions. The same exceptional-scale set works across the small parameter family.

Remark 3.2 gives the Liouville affine specialization: for

\[
a_1,a_2,b_1,b_2\le (\log M)^c,
\qquad a_1b_2\ne a_2b_1,
\]

one has

\[
\frac1M\sum_{m\le M}
\lambda(a_1m+b_1)\lambda(a_2m+b_2)
\ll(\log M)^{-c}
\]

outside the common exceptional-scale set.

This is materially stronger than the older Route212 literature ledger, but it still fails the exact H4 interface:

1. Route212 has determinant `|Delta|=C'>>max(Y,Q)`, while the displayed TT affine specialization has all four parameters polylogarithmic, hence determinant polylogarithmic.
2. Route212 has one increasing and one decreasing affine form. Scaling by `a,b` turns this into a reflected fixed-sum correlation with shift/sum `C'`, not a small same-direction shift.
3. The required local scale is fixed by the adversarial H4 state; TT permits an exceptional set of scales. There is no legal average over Goldbach targets to escape it.
4. The saving exponent is one fixed small `c`, whereas the H4 restoration target is arbitrary `A` after outer ledgers.
5. The particularly clean four-parameter reduction uses complete multiplicativity of `lambda`; the H4 factors are `mu`, with squarefree restrictions that cannot simply be erased.

Hence no Route212 theorem attachment follows.

### 5.2 Guo, arXiv:2608.23500v3 (26 Aug 2026)

Jizhou Guo, current v3 title *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*.
Primary source: https://arxiv.org/abs/2608.23500
Version audited: v3, 2026-08-26 (a very recent preprint as of this task).

The current v3 contains several stronger shift-uniform statements than were available to Route212/G479:

- Theorem 1.6: for every fixed `A>0`, all sufficiently large `x` satisfy an all-shifts bound for `1<=h<=(log x)^A`, with a fixed power-logarithmic saving, but with logarithmic weight `1/n`.
- Theorem 1.1: stretched-logarithmic shift ranges outside a very sparse shift exceptional set.
- Theorems 1.2–1.4: moment/average results over contiguous shift windows; Theorem 1.3 allows an arbitrary 1-bounded second sequence and, for windows `H>=x^theta`, `theta>1/3`, gives strong maximal harmonic-tail control on average over shifts.

These results still do not attach to Route212:

1. They are logarithmically weighted shift-correlation theorems, not the required unweighted fixed component.
2. The pointwise all-shift result is for ordinary same-direction `lambda(n)lambda(n+h)` with `h` polylogarithmic; Route212 is reflected with fixed sum `C'>>max(Y,Q)`.
3. The strong arbitrary-second-sequence statement is a **shift-window average**. The desired reflected component corresponds to one selected fixed determinant/sum; it may be an exceptional member.
4. As `(u,k)` vary, `C'=C/d` ranges over target-divisor quotients, a sparse arithmetic family, not a contiguous shift interval. Enlarging this to every shift in a long interval and applying an average theorem pays a density/family factor and invents an average not forced by the algebra.
5. The exact H4 object is Möbius with squarefree selectors; Guo's theorems are Liouville statements.

Thus Guo v3 sharpens the *near-miss*, especially for genuine shift families, but does not cross the fixed-determinant/reflection interface.

## 6. Other audited interfaces

### Teräväinen 2024 (polynomial arguments)

Joni Teräväinen, *On the Liouville function at polynomial arguments*, Amer. J. Math. 146 (2024); arXiv:2010.07924.
Primary: https://arxiv.org/abs/2010.07924

Corollary 2.1 proves both signs occur with positive lower density for `lambda(P(n))` when a **fixed** nonsquare polynomial `P` splits into linear factors. This is not a zero-mean theorem and its constants depend on `P`. Route212's polynomial `(n_0+bt)(E_0-at)` varies with `N,u,k`; no uniform arbitrary-log cancellation follows.

### Matthiesen 2016/2017 linear correlations

Lilian Matthiesen, *Linear correlations of multiplicative functions*, arXiv:1606.04482.
Primary: https://arxiv.org/abs/1606.04482

Theorem 1.2 explicitly requires the nonconstant coefficients of the linear forms to be independent of the scale parameter `T`; only constants may vary at `O(T)`. Its multiplicative-function class and main-term framework are also not a two-Möbius cancellation theorem. Route212 violates the fixed-slope hypothesis directly.

### Klurman–Mangerel–Teräväinen 2023

*On Elliott's conjecture and applications*, arXiv:2304.05344.
Primary: https://arxiv.org/abs/2304.05344

Gives unweighted two-point cancellation for fixed distinct shifts along a set of scales of full upper logarithmic density. Fixed adversarial H4 scale and growing/reflected affine data are outside the quantifiers.

### Matomäki–Radziwiłł–Tao / Lichtman–Teräväinen shift averages

- MRT, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.
- Lichtman–Teräväinen, *On the Hardy-Littlewood-Chowla conjecture on average*, arXiv:2111.08912.

These exploit averaging over additive shifts (with bounded/fixed affine coefficients in the relevant generalizations). Route212's bulk variable `k` is not a free additive shift: exact reassembly of `k,E` reconstructs the von Mangoldt convolution, and `(u,k)` control the slopes/determinant. No legal identification supplies the required shift average.

### Green 2016 large-modulus progressions

Ben Green, *A note on multiplicative functions on progressions to large moduli*, arXiv:1604.04481.
Primary: https://arxiv.org/abs/1604.04481

The theorem averages almost all **prime** moduli `q~Q` and keeps one fixed residue `a`. Route212's progression orientation has composite squarefree `E` and residue depending on `u` and `E`; the fixed-residue theorem therefore does not attach.

### Tao 2016 logarithmic two-point Elliott

Terence Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422.
Primary: https://arxiv.org/abs/1509.05422

Treats fixed affine forms with logarithmic averaging. Coefficients/intercepts are fixed as the asymptotic scale grows; Route212's forms vary with the same scale and need an unweighted pointwise estimate.

## 7. Zero/principal/component audit

- No theorem was used after deleting the squarefree factors `mu^2(n)mu^2(E)`.
- No full reflected-convolution estimate was promoted to a restricted AP/interval component estimate.
- No exceptional-scale or exceptional-shift set was assumed to miss the fixed adversarial H4 state.
- No shift average was substituted for the sparse target-divisor family `C/d`.
- No `o(1)` or one fixed `log^{-c}` saving was promoted to arbitrary `log^{-A}` saving.
- No principal/mean term from a progression theorem was silently discarded.

## 8. Sharp current theorem target after the 2026 audit

The strongest reusable missing interface is now more precise than the generic phrase "growing-coefficient Elliott":

> **Fixed-target reflected squarefree binary theorem, with signed family restoration.** Uniformly on Route212 bulk states beyond the joint root, control
> \[
> \sum_{u\asymp X}\mu(u)
> \sum_{k\asymp C/Q}(\log k)
> \sum_{t\in I_{u,k}}
> \mu(n_0+(k/d)t)\mu(E_0-(Bu/d)t)W_{u,k}(t)
> \ll_A XY(\log N)^{-A},
> \]
> where `d=(Bu,k)|C`, while the determinants satisfy
> \[
> |\Delta|=C/d\gg\max\{Y,Q\}.
> \]
> Equivalently, after the Liouville scaling identity, prove enough cancellation for squarefree-restricted reflected correlations `lambda(x)lambda(C'-x)` in the exact sparse AP/components and jointly over the target-divisor-generated `(u,k,d)` family, without averaging the Goldbach target.

No audited theorem through 2026 has these quantifiers.

## 9. Search conclusion

The current-theorem search found genuine 2026 progress that was absent from G479's earlier ledger, especially Tao–Teräväinen v2 and Guo v3. It also identified Mangerel's unconditional result as the closest theorem in **reflection/fixed-sum geometry**.

None attaches to the complete Route212 H4 bulk. The first unavoidable mismatch is not simply "coefficients grow": after exact scaling, the more invariant obstruction is a **large fixed determinant / reflected fixed sum** `C'=C/d`, with `C'>>max(Y,Q)`, plus squarefree/component restrictions and a fixed adversarial local scale. Current quantitative same-direction shift theorems and current whole reflected-convolution theorems control opposite sides of this interface but do not overlap at the strength Route212 requires.

Goldbach remains OPEN.

## Final archival audit

- `RESULT.md` frozen read-only after pre-freeze validation.
- SHA-256: `1599697d907a181e6ccdb234c95f93116a1ea68cf1cfdcbe598e4ff706ed8231`.
- Digest reverified after setting read-only.
- Final child-owned file set: `RESULT.md`, `TRACE.md`, `RESULT.sha256`.
- `git status --porcelain -- outputs/G500` reports only `?? outputs/G500/`; all explicit workspace writes by G500 were under that directory.
- No Lean/lake command, no push, no reset/clean/destructive operation.
- Fixed adversarial target preserved; no target average or generic shift family was substituted for the exact Route212 family.
