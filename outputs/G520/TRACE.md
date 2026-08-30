# G520 TRACE — sparse large-determinant reflected Möbius theorem attack

Date: 2026-08-31 local / 2026-08-30 durable child label  
Durable child: `goldbach-g520-260830`  
Logical session: `s_6c63eae4681fcd27eeaa96f3`

## 0. Scope and protocol

Task: starting from G500's invariant Route212 formulation, test whether the 2026 growing-shift / common-exception / reflected-correlation literature can be combined with the *actual sparse target-divisor family* to delete a beyond-joint-root H4 component.

Hard guards used throughout:

- fixed adversarial Goldbach target `N`; no averaging over targets;
- retain the signed Möbius / squarefree structure and exact family counts;
- distinguish whole reflected convolutions from the exact selected H4 component;
- no exceptional-set density statement is promoted to a pointwise statement on a sparse selected set without a proved transversality argument;
- no Lean/lake; no push; all writes under `outputs/G520`.

Task packet SHA-256:
`d8e1a390ee553bf6d8c91f15e425f959911727b2da529e402b34ab69100892e5`.

Protocol SHA-256:
`67fac6d6b376366625624c8f885f34e7de6df7d1049dd6cbd125b8a9390a955`.

No independent-duplicate blindness restriction was stated for G520. G500 is the explicit starting input and was read directly.

## 1. Exact G500 / Route212 invariant

The normalized H4 complementary bulk is

\[
Ek+Bun=C,
\qquad E\asymp Q,
\qquad k\asymp K:=C/Q,
\qquad BXY\asymp C.
\]

For fixed `(u,k)` put

\[
d=(Bu,k),\qquad a=Bu/d,\qquad b=k/d,\qquad C'=C/d.
\]

Solvability forces `d|C`, `(a,b)=1`, and every solution has

\[
E=E_0-at,
\qquad n=n_0+bt,
\]

with exact determinant

\[
\boxed{bE_0+a n_0=C'=C/d.}
\tag{520.1}
\]

G500 proves, at dyadic scale,

\[
\boxed{C'=C/d\gg\max\{Y,Q\}.}
\tag{520.2}
\]

The parameter interval satisfies

\[
T_{u,k}\asymp d\min\!\left(\frac Q{Bu},\frac Yk\right).
\tag{520.3}
\]

In the genuine bulk `u~X`, `k~K~BXY/Q`, the two entries of the minimum match at scale level, so

\[
\boxed{T_{u,k}\asymp d\frac{Q}{BX}.}
\tag{520.4}
\]

The signed theorem-facing correlation is

\[
S_{u,k}
=
\sum_{t\in I_{u,k}}
\mu(n_0+bt)\mu(E_0-at)W_{u,k}(t),
\tag{520.5}
\]

with outer `mu(u)` and `log k` still present.

On nonzero Möbius support,

\[
\mu(n)\mu(E)=\lambda(n)\lambda(E)\mu^2(n)\mu^2(E),
\]

and complete multiplicativity gives the exact reflected Liouville identity

\[
\lambda(n)\lambda(E)
=\lambda(ab)\lambda(x)\lambda(C'-x),
\qquad x=an.
\tag{520.6}
\]

Thus the invariant problem is a **large-fixed-sum / large-determinant reflected correlation**, but on a sparse AP/interval component with squarefree selectors and a moving target `C/d`.

## 2. New G520 divisor-layer mass ledger

The task asks whether averaging over `d|C` can turn almost-all-shift results into a theorem on the selected family. Before using any literature, the exact density of a `d`-layer must be tracked.

If `(Bu,k)=d`, then certainly

\[
d\mid Bu,\qquad d\mid k.
\]

Let

\[
r_d:=\frac d{(B,d)}.
\]

Then `d|Bu` is equivalent to `r_d|u`. Hence on dyadic intervals

\[
\#\{u\asymp X:k\text{ not yet counted},\ d\mid Bu\}
\ll X\frac{(B,d)}d+1,
\]

and

\[
\#\{k\asymp K:d\mid k\}
\ll K/d+1.
\]

The exact gcd condition `(Bu,k)=d` only decreases this count. Therefore

\[
\boxed{
\#\{(u,k):(Bu,k)=d\}
\ll
\left(X\frac{(B,d)}d+1\right)
\left(\frac Kd+1\right).
}
\tag{520.7}
\]

Multiplying the leading macroscopic term in (520.7) by the natural `t` length (520.4) gives

\[
XK\frac{(B,d)}{d^2}\cdot d\frac Q{BX}
=
\boxed{XY\frac{(B,d)}d},
\tag{520.8}
\]

because `K~BXY/Q`.

Thus the selected target-divisor family is emphatically **not uniformly weighted by `1/tau(C)`**. Its natural absolute support mass is harmonic/Euler-like in `d`, with leading scale

\[
\boxed{w_d^{\rm abs}\asymp \frac{(B,d)}d}
\tag{520.9}
\]

when the dyadic layer is populated and boundary `+1` terms are negligible. The full upper ledger from (520.7) also has the edge terms

\[
\ll XY\frac{(B,d)}d + \frac{(B,d)Q}{B}+Y+\frac{dQ}{BX},
\tag{520.10}
\]

up to fixed dyadic and `N^{o(1)}` factors. These edge terms do not create an averaging resource.

### The `d=1` layer is heavy

For `d=1`, `(Bu,k)=1`. On macroscopic boxes its exact local density is

\[
\boxed{
\prod_{p\mid B}\left(1-\frac1p\right)
\prod_{p\nmid B}\left(1-\frac1{p^2}\right)
=
\frac1{\zeta(2)}
\prod_{p\mid B}\frac1{1+1/p}.
}
\tag{520.11}
\]

This is a positive Euler density. Even for primorial-type `B` it decays only at an inverse-loglog type rate, not by arbitrary powers of `log N`. Therefore, whenever the `d=1` layer is structurally populated, its absolute support has natural size `XY` up to such an Euler factor. Route212 contains no universal rule eliminating this layer.

This does **not** claim the signed `d=1` contribution is large. It proves the narrower but decisive exceptional-set fact: a theorem that leaves `d=1` uncontrolled may leave a full-mass H4 component uncontrolled.

## 3. Cardinality of the target-divisor family

The determinant/target values are

\[
\mathcal D_C:=\{C/d:d\mid C,\ d\text{ admissible}\}.
\]

Thus

\[
|\mathcal D_C|\le\tau(C)=C^{o(1)}.
\tag{520.12}
\]

But this is only an upper bound. There is **no useful uniform lower bound**: for prime or divisor-poor `C`, the family can have only `O(1)` elements.

This immediately rules out any argument of the form “the bad set has small ambient density, therefore most `C/d` are good” unless an independent arithmetic transversality theorem is proved. The target is adversarial and the divisor family is not a random sample.

Moreover, because of (520.9), even proving that *some* selected determinants are good is insufficient. One must control the **weighted bad mass**, not merely its cardinality.

## 4. Tao--Teräväinen v2: common exceptional scales do not intersect a finite set generically

Primary source archived as
`outputs/G520/sources/tt_2512.01739v2.tar`, SHA-256
`d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`.

Main TeX SHA-256:
`66eb00d6506974a42db872c26f6e4673eed0a4d5ab68b552c86a38d2f1bc3292`.

Their quantitative correlation theorem gives one common measurable exceptional set

\[
\mathcal E\subset[\sqrt X,X]
\]

with

\[
\frac1{\log X}\int_{\mathcal E}\frac{dt}{t}
\ll\mathcal L^{-c},
\tag{520.13}
\]

and outside it a natural-average `mathcal L^{-c}` bound, uniformly over small polylogarithmic progression/shift parameters.

For Liouville, the displayed affine specialization allows

\[
a_1,a_2,b_1,b_2\le(\log N)^c,
\tag{520.14}
\]

with nonzero determinant.

There are two independent failures.

### 4.1 Exceptional-measure failure on sparse selected scales

A finite or countable set of real scales has logarithmic measure zero. Therefore the measure bound (520.13) is **compatible with every one of the finitely many divisor-generated scales being exceptional**. The fact that the exceptional set is *common* across small affine parameters does not change this.

Consequently there is no meaningful comparison

\[
\tau(C)\quad\text{versus}\quad \int_{\mathcal E}dt/t
\]

that forces even one selected scale outside `mathcal E`.

This is stronger than the generic statement “the target may be exceptional”: the theorem's exceptional-set norm is literally blind to any finite divisor family.

### 4.2 Large-determinant interface failure

Even if the selected scale were known good, Route212 has determinant

\[
C/d\gg\max\{Y,Q\},
\]

whereas the clean TT affine specialization has all coefficients/intercepts polylogarithmic. The reflected squarefree AP component is outside the printed interface before any exceptional-set averaging is attempted.

**TT verdict:** no attachment and no partial weighted divisor-family deletion.

## 5. Guo v3: quantitative integer exceptions, but no sparse-family transversality

Primary v3 archive:
`outputs/G520/sources/guo_2608.23500v3.tar`, SHA-256
`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

Key primary section hashes:

- `01_introduction.tex`: `cd00415c9738caa2a92c231e2670442a52648b66f686f65c6891f8f289e9dd2f`;
- `08_scope.tex`: `bf92354316784501324a4d4fd3bcac7b08d39eae768e3724484495c7fd6654f4`;
- `11_polynomial_average.tex`: `c07a6219904cacbd59d55efb6034a73b980fa5e5721a1c2b6704693e2658aaee`.

### 5.1 Stretched-log theorem

For fixed `0<eta<1` and every fixed `C_1>0`, Guo supplies

\[
\mathcal E_{x,\eta}
\subset[1,\exp((\log x)^\eta)]\cap\mathbb Z,
\]

with

\[
\boxed{
|\mathcal E_{x,\eta}|
\ll_{\eta,C_1}
\exp((\log x)^\eta)(\log x)^{-C_1}.
}
\tag{520.15}
\]

Outside this set the logarithmically weighted Liouville shift correlation has a fixed power-log saving.

This is a genuine integer-cardinality statement, unlike TT. But it still does not control the divisor family. If an ambient shift window has length `H`, a bound `O(H log^{-C_1})` may be much larger than

\[
|\mathcal D_C|\le\tau(C)=C^{o(1)}.
\]

In polynomial-size windows the bad-set budget is polynomial divided by a log power, while `tau(C)` is subpolynomial. Thus the theorem can be consistent with **all selected divisor targets being bad**.

Even in a numerical regime where `tau(C)` happened to exceed the bad-set cardinality, cardinality alone would not control the weighted mass (520.9): the exceptional set could contain the heavy small-`d` layers.

### 5.2 The one-Landau--Page-conductor structure does not uniformly rescue `C/d`

Guo proves a much more structured description. For a possible exceptional conductor `q_0`, at an outer parameter `R`,

\[
\boxed{
\mathcal E_R
=
\left\{h\le H_R:
\frac{q_0}{(q_0,h)}\le R^2
\right\},
\qquad
q_0\gg_A R^A\ \text{for every fixed }A.
}
\tag{520.16}
\]

There are useful corollaries for prime shifts, bounded prime support, and shifts of small radical.

However fixed-target H4 needs a uniform theorem for adversarial `C`. In any attempted application where the selected `d=1` target `h=C` lies inside Guo's permitted shift window, if

\[
q_0\mid C,
\]

then

\[
\frac{q_0}{(q_0,C)}=1\le R^2,
\tag{520.17}
\]

so the heavy target is exceptional according to the exact criterion. If `C` lies outside the permitted shift window, Guo's theorem does not attach in the first place. There is no permission to assume the fixed Goldbach target is coprime to the possible Landau--Page conductor.

Thus the one-conductor structure is a valuable diagnostic but not a uniform deletion theorem on `C/d`.

A conditional arithmetic-transversality statement is possible: if one separately proves that every heavy selected `C/d` avoids (520.16), then the **exception-set issue** disappears for those targets. But the reflection/component/log-weight mismatches below still remain, so this is not a G520 positive H4 theorem.

### 5.3 Long-shift moments do not convert to the selected family

Guo's long-window theorem is strong: for `1<p<infinity`,

\[
\frac1H\sum_{L<h\le L+H}
\sup_{y\le x}
\left|\sum_{n\le y}\frac{\lambda(n)b(n+h)}n\right|^p
\ll_p 1+x/H
\tag{520.18}
\]

for every 1-bounded sequence `b`. For `H>=x^theta`, `theta>1/3`, the corresponding localized theorem has bounded moments and arbitrarily power-log sparse exceptions. Polynomial windows at any fixed positive exponent have quantitative `L^1/L^2` bounds.

The arbitrary second sequence means reflection can be *encoded in an averaged family*: for a fixed ambient `T`, choosing

\[
b(m)=\lambda(T-m)
\]

makes `b(n+h)=lambda(T-h-n)`. This is the closest possible use of Guo for G520.

It still fails Route212 because:

1. the theorem averages **all shifts in a contiguous window**, while `C/d` is a sparse divisor-selected set;
2. Hölder/Markov on the ambient window pays the ambient `H`, not `tau(C)` or the harmonic component weights;
3. the theorem is logarithmically weighted by `1/n`;
4. the exact first H4 factor is a squarefree/AP-restricted Möbius sequence, not unrestricted `lambda(n)`;
5. reflection at one fixed `C/d` is not a same-direction multiplicative translate, so the pointwise polylog-shift theorem cannot be reached by a harmless change of variables.

The harmonic-weight issue is substantive: a bound of size `O(1)` or `(log x)^epsilon` for harmonic prefixes converts by partial summation only to an `O(x)` or worse unweighted bound on a dyadic physical block. It does not give the required `x(log x)^{-A}` cancellation. Guo's arbitrarily small high tail in the `theta>1/3` moment theorem does not control the low prefix that remains.

**Guo verdict:** sharp near-miss and useful exceptional-conductor structure, but no selected-family H4 cancellation theorem.

## 6. Mangerel reflected correlation: correct geometry, insufficient strength and wrong component

Primary source archive:
`outputs/G520/sources/mangerel_2404.12117.tar`, SHA-256
`0b04a2e4252b46c5332eecafede8a7b0e9111af2002c8b99241a351fd69fe667`.

Main TeX SHA-256:
`08663fe3ad83b624608c6dd49485baa17db67356114e3024ea5e9d9f242a5ef5`.

Mangerel proves for all sufficiently large integers `M`

\[
\boxed{
\left|\sum_{1\le m<M}\lambda(m)\lambda(M-m)\right|<M-1.
}
\tag{520.19}
\]

This is pointwise in the reflected target and therefore has exactly the right *global geometry*. It still cannot control G520:

- (520.19) is only strict improvement over the trivial extremal bound; it gives no `o(M)`, fixed positive proportion, or arbitrary-log saving;
- it treats the **whole** reflected Liouville convolution;
- H4 needs a squarefree-restricted sparse AP/interval component and signed outer `u,k` restoration.

Even applying (520.19) separately to every selected divisor target would at most guarantee an `O(1)` additive deficit per full target, hence at most `O(tau(C))` total guaranteed deficit. This is negligible as a *cancellation theorem* compared with the natural mass scale and does not imply cancellation of the selected component.

**Mangerel verdict:** no attachment.

## 7. Why averaging over `d|C` cannot combine the near-misses

The four hoped-for resources fail in complementary ways:

1. **TT common exceptional scales:** log-measure control cannot see a finite divisor family at all.
2. **Guo integer exceptional shifts:** ambient bad cardinality may exceed `tau(C)` by orders of magnitude; its one-conductor structure can still capture the heavy `d=1` target for adversarial `C`.
3. **Mangerel:** pointwise reflected geometry but only whole-convolution strict nonextremality.
4. **`d|C` averaging:** at most `tau(C)=C^{o(1)}` points, possibly `O(1)`, and the weights are nonuniform with heavy small `d`.

There is therefore no legal interpolation in which one theorem controls the exceptional targets left by another. In particular, the statement

\[
|\text{bad shifts}|\ll H L^{-A}
\]

cannot be combined with

\[
|\mathcal D_C|\le\tau(C)
\]

to conclude a good selected target: both are upper bounds, and there is no lower-density/transversality statement for `mathcal D_C`.

The exact weighted version would need a theorem of the form

\[
\sum_{\substack{d\mid C\\C/d\in\mathcal E}}
\frac{(B,d)}d
\ll L^{-A},
\tag{520.20}
\]

or a stronger signed analogue. None of the audited results proves (520.20), and (520.17) shows why it cannot follow from the one-conductor description alone.

## 8. Zero/principal/squarefree/component audit

- No average over Goldbach targets was used.
- The `d`-family is a derived gcd family, not a free independent shift family.
- No cancellation in `mu(u)` was assumed after grouping by `d`; it remains entangled with the exact gcd and residual variables.
- TT's Liouville specialization has zero main term in its nonpretentious setup, but that does not remove the H4 squarefree/AP component restriction.
- Guo's statements are harmonic Liouville correlations; no unweighted principal term was silently discarded.
- Mangerel's whole reflected convolution was never assigned to the H4 subcomponent.
- The factors `mu^2(n)mu^2(E)` in (520.6) were not dropped. Opening them would create further square-divisor/growing-coefficient layers, not simplify the theorem interface.
- Equality/endpoint cases in external shift-window hypotheses were not promoted beyond their printed conditions.

## 9. Sharp reusable missing theorem after G520

A current theorem that would actually solve the sparse-family issue must work **directly on the selected weighted family**, rather than first proving a density-one result on an ambient interval.

One exact form is:

\[
\boxed{
\begin{aligned}
&\sum_{d\mid C}
\sum_{\substack{u\asymp X,\ k\asymp K\\(Bu,k)=d}}
\mu(u)(\log k)
\sum_{t\in I_{u,k}}
\mu\!\left(n_0+\frac{k}{d}t\right)
\mu\!\left(E_0-\frac{Bu}{d}t\right)
W_{d,u,k}(t)\\
&\hspace{4cm}\ll_A XY(\log N)^{-A},
\end{aligned}}
\tag{520.21}
\]

uniformly for fixed adversarial `C`, with

\[
C/d\gg\max\{Y,Q\}
\]

and all inherited H4 selectors.

An equivalent theorem may be phrased as **divisor-restricted reflected squarefree cancellation** for the targets `C/d`, with weights compatible with the natural harmonic mass `(B,d)/d`, and with enough component-level uniformity to restore the signed `(u,k)` family.

A theorem that merely says “all but `H/log^A` ambient shifts are good”, “all but a log-measure-zero set of scales are good”, or “the whole reflected convolution is not extremal” is not enough.

## 10. Computational guardrail

`outputs/G520/checker.py` finite-checks:

- exact cardinality of the divisor quotient family on sample `C`;
- 2,592 exact `(Bu,k)=d` pair layers against the divisibility upper bound (520.7);
- the rational component-weight identity `(B,d)/d` from the leading pair density times the `t`-length factor;
- empirical `d=1` densities against the Euler product (520.11);
- the one-conductor worst case `q0|C => q0/(q0,C)=1`;
- the logical fact that a cardinality budget at least as large as the sparse selected family can contain the entire family.

The checker is an algebra/combinatorial guardrail only, not evidence for infinite Möbius cancellation.

## 11. Classification

| Item | G520 status |
|---|---|
| determinant `C'=C/d` and lower bound `>>max(Y,Q)` | inherited proved algebra from G500 |
| divisor-layer pair count (520.7) | proved counting lemma |
| leading absolute mass `XY(B,d)/d` | proved scale ledger |
| `d=1` Euler density (520.11) | proved Euler-density formula / finite guardrail |
| `tau(C)` supplies a uniform averaging resource | **FAIL** |
| TT common exceptional set forces a good divisor-selected scale | **FAIL — measure norm cannot see finite set** |
| Guo ambient exceptional cardinality forces a good `C/d` | **FAIL** |
| Guo one-conductor structure uniformly removes heavy selected targets | **FAIL; q0|C makes d=1 exceptional** |
| Guo long-shift moments close reflected H4 component | **FAIL; ambient average + harmonic weight + component mismatch** |
| Mangerel whole reflected theorem closes H4 component | **FAIL; only strict nonextremality / whole sum** |
| combination of the four mechanisms yields a new beyond-root deletion | **NO** |
| sharp missing interface | selected weighted theorem (520.21) / reflected squarefree divisor-family analogue |
| Goldbach | **OPEN** |

## Bottom line

G520 finds no unconditional deletion beyond the G500/Route212 frontier. The sparse target-divisor family does not turn modern almost-all-shift results into a fixed-target theorem. The strongest new no-go observation is quantitative: the family has at most `tau(C)` members but can have very few, while its natural H4 mass is weighted roughly by `(B,d)/d`; consequently a single uncontrolled small-`d` layer can carry full scale. TT's exceptional measure can contain all selected scales for free, Guo's integer bad set can contain the whole divisor family and its one-conductor structure can select the heavy `d=1` target when `q0|C`, and Mangerel controls only the entire reflected convolution at nonquantitative strength.

**Goldbach remains OPEN.**
