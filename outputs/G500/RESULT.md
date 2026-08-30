# G500 RESULT — 2026 theorem audit for Route212 variable-affine two-Möbius H4 bulk

Date: 2026-08-30
Durable child: `goldbach-g500-260830`

## Verdict

**NO LITERAL CURRENT-THEOREM ATTACHMENT TO THE FULL ROUTE212 BULK. SHARPER INTERFACE CERTIFICATE FOUND. Goldbach remains OPEN.**

The 2026 literature audit materially updates Route212's older statement that only fixed-shift / almost-all-scale Elliott technology is available. There are now stronger quantitative results, notably Tao–Teräväinen `arXiv:2512.01739v2` and the very recent Guo `arXiv:2608.23500v3`. They provide polylogarithmically uniform affine/shift bounds, common exceptional sets, and strong shift-window moments.

Nevertheless none closes Route212. The exact obstruction can be stated more invariantly than “growing coefficients”:

\[
\boxed{\text{Route212 is a large-fixed-determinant reflected two-Möbius component.}}
\]

For the hard complementary bulk,

\[
Ek+Bun=C,\qquad E\asymp Q,\qquad k\asymp C/Q,
\]

put

\[
d=(Bu,k),\quad a=Bu/d,\quad b=k/d,\quad C'=C/d.
\]

Every solvable fixed `(u,k)` cell has

\[
E=E_0-at,\qquad n=n_0+bt,
\]

and

\[
\boxed{bE_0+a n_0=C'.}
\tag{500.1}
\]

Thus the determinant of the two affine forms is exactly

\[
\boxed{|\Delta|=C'=C/d.}
\tag{500.2}
\]

Because `u\asymp X`, `k\asymp C/Q`, and `d<=min(Bu,k)`, one also has the new hostile-useful lower bound

\[
\boxed{C'\gg\max\{Y,Q\}.}
\tag{500.3}
\]

In the actual live H4 states this determinant is not a hidden polylogarithmic parameter.

---

## 1. Exact Route212 object

The normalized H4 scales satisfy

\[
BXY\asymp C,
\]

and the retained sign contains

\[
\mu(E)\mu(u)\mu(n).
\]

The initial small-`k` boundary and each individual fixed-`k` cell are already controlled by Route212/G479. The hard part is the full bulk

\[
\boxed{k\asymp K:=C/Q\asymp BXY/Q.}
\tag{500.4}
\]

The theorem-facing inner correlation is

\[
\boxed{
S_{u,k}=
\sum_{t\in I_{u,k}}
\mu(n_0+bt)\mu(E_0-at)W_{u,k}(t),
}
\tag{500.5}
\]

with exact interval scale

\[
|I_{u,k}|\asymp
\min(Q/a,Y/b)
=d\min\!\left(\frac Q{Bu},\frac Yk\right).
\tag{500.6}
\]

The required estimate is **joint** in the `u,k` bulk. Summing separate fixed-`k` or fixed-`(u,k)` estimates absolutely is not enough.

---

## 2. The reflected fixed-sum reformulation

On nonzero Möbius support,

\[
\mu(m)=\lambda(m)\mu^2(m).
\]

Hence

\[
\mu(n)\mu(E)
=\lambda(n)\lambda(E)\mu^2(n)\mu^2(E).
\tag{500.7}
\]

For the Liouville factors, complete multiplicativity and `an+bE=C'` give

\[
\lambda(n)\lambda(E)
=\lambda(ab)\lambda(an)\lambda(bE).
\]

Writing `x=an`,

\[
\boxed{
\lambda(n)\lambda(E)
=\lambda(ab)\lambda(x)\lambda(C'-x).
}
\tag{500.8}
\]

This shows why the usual “growing affine coefficients” description is incomplete. The slopes can be scaled away for Liouville, but what remains is a **reflected correlation at the large fixed sum `C'`**, together with:

- `mu^2(n)mu^2(E)` squarefree selectors;
- a sparse AP/interval component (`x=an`);
- moving `C'=C/d` over a target-divisor family;
- the signed outer `mu(u)` and `log k` bulk.

The fixed adversarial Goldbach target is never averaged.

---

## 3. Closest theorem in the correct reflection geometry: Mangerel 2024

A. P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117, Theorem 1.2, proves for every sufficiently large integer `M`

\[
\boxed{
\left|\sum_{1\le m<M}\lambda(m)\lambda(M-m)\right|<M-1.
}
\tag{500.9}
\]

Primary source: https://arxiv.org/abs/2404.12117

This is the closest literal **fixed-sum, unweighted, pointwise-in-target** theorem found.

It still cannot be attached to Route212:

1. (500.9) is only strict improvement over the trivial extremal bound, not `o(M)` or `M(log M)^{-A}`.
2. It controls the **whole** reflected Liouville convolution. Route212 requires a restricted squarefree/AP component; cancellation between complementary components of the whole sum cannot be assigned to the selected component.
3. Route212 needs the complete signed `u,k` restoration, not just one fixed `C'` whole convolution.

Mangerel's own discussion explicitly identifies a quantitative bound `M-g(M)` with growing `g` as a substantially stronger problem. Thus no hidden quantitative estimate is being discarded here.

A second Mangerel paper, arXiv:2412.17199, obtains quantitative sign-pattern lower bounds for `lambda(m),lambda(M-m)` under GRH. This is conditional and still does not supply the required mean cancellation/component estimate.

---

## 4. Tao–Teräväinen 2026: quantitatively close, but wrong determinant/scale quantifiers

T. Tao and J. Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2 (25 Apr 2026).
Primary: https://arxiv.org/abs/2512.01739

Their Theorem 3.1 gives a natural-average two-point estimate, outside one common exceptional set of scales, uniformly over small progression moduli, residues and shifts. In the Liouville specialization (Remark 3.2), for some small absolute `c>0`, affine data

\[
a_1,a_2,b_1,b_2\le(\log M)^c,
\qquad a_1b_2\ne a_2b_1,
\]

satisfy

\[
\frac1M\sum_{m\le M}
\lambda(a_1m+b_1)\lambda(a_2m+b_2)
\ll(\log M)^{-c}
\tag{500.10}
\]

outside the common exceptional-scale set.

This is a real 2026 strengthening of the literature frontier, but Route212 violates the theorem interface in several independent ways:

- By (500.3), the affine determinant is `C'>>max(Y,Q)`, whereas all four TT specialization parameters are polylogarithmic.
- Route212 is reflected (`+b` and `-a` slopes); after scaling, its fixed sum is `C'`, not a small translation.
- The H4 local scale is adversarially fixed and may lie in the exceptional scale set.
- (500.10) supplies one fixed power-log saving, not arbitrary `log^{-A}` restoration.
- Its clean affine reduction exploits complete multiplicativity of `lambda`; Route212 is Möbius with indispensable squarefree restrictions.

Therefore Tao–Teräväinen v2 does **not** yield a nonempty beyond-joint-root H4 collar.

---

## 5. Guo v3 (26 Aug 2026): strong shift-family theorems, still no fixed-determinant attachment

J. Guo, arXiv:2608.23500v3 (26 Aug 2026), current v3 title *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*.
Primary: https://arxiv.org/abs/2608.23500

As of 30 Aug 2026 this is a very recent preprint. Its current v3 strengthens the shift quantifiers substantially:

- Theorem 1.6: pointwise all-scales logarithmic Chowla bounds uniformly for every fixed polylogarithmic shift range `h<=(log x)^A`.
- Theorem 1.1: stretched-logarithmic shift ranges outside a power-logarithmically sparse exceptional set.
- Theorems 1.2–1.4: quantitative moments/averages over long or polynomial shift windows; Theorem 1.3 allows an arbitrary 1-bounded second sequence and strong maximal harmonic-tail control on average over shifts.

These statements are especially relevant to the G500 question “can coefficient-family averaging replace a fixed-shift theorem?”. The answer is still **no for Route212**, for an exact reason:

\[
\boxed{C'=C/d\text{ ranges over a sparse target-divisor family, not a free shift interval.}}
\tag{500.11}
\]

A shift-window `L^p` theorem does not imply that this sparse, target-selected family avoids its exceptional shifts. Enlarging the family to a contiguous interval pays the ambient shift-window size and invents an averaging resource not present in the H4 algebra.

In addition:

- Guo's results are logarithmically weighted;
- the pointwise theorem is for same-direction Liouville shifts, not the reflected squarefree component (500.8);
- the strong arbitrary-second-sequence statement is averaged over shifts rather than pointwise at the selected determinant;
- the exact H4 factors are Möbius, not unrestricted Liouville.

Thus Guo v3 is a **sharp theorem near-miss**, not an attachment.

---

## 6. Other primary theorem interfaces

### Fixed polynomial / linear-form theorems

J. Teräväinen, *On the Liouville function at polynomial arguments*, Amer. J. Math. 146 (2024), arXiv:2010.07924, proves positive-density sign changes for `lambda(P(n))` when a **fixed** nonsquare `P` splits into linear factors. This is not a zero-mean estimate, and the polynomial is not uniform in a growing family.

L. Matthiesen, *Linear correlations of multiplicative functions*, arXiv:1606.04482, Theorem 1.2 explicitly requires the nonconstant coefficients of its linear forms to be independent of the scale parameter. Route212 violates that hypothesis before any saving is considered.

### Fixed-shift / almost-all-scale Elliott

O. Klurman, A. P. Mangerel and J. Teräväinen, arXiv:2304.05344, prove unweighted two-point Elliott cancellation for fixed distinct shifts along scales of full upper logarithmic density. A fixed adversarial H4 scale and a determinant growing with that scale are outside the quantifiers.

Tao's arXiv:1509.05422 proves logarithmically averaged two-point Elliott for fixed affine forms. Again both the logarithmic weight and fixed-form quantifier fail Route212.

### Averaged shift families

Matomäki–Radziwiłł–Tao, arXiv:1503.05121, and Lichtman–Teräväinen, arXiv:2111.08912, gain cancellation by averaging additive shifts. Route212's complementary variable `k` is not a free shift: exact summation of `k,E` reconstructs `mu*log=Lambda`. Treating it as an independent shift average would erase the original prime/Möbius arithmetic.

### Large-modulus progressions

B. Green, arXiv:1604.04481, obtains distribution of bounded multiplicative functions for almost all **prime** moduli with a fixed residue. Route212's reduced modulus is a composite squarefree family and its residue varies with the outer variables/modulus, so the theorem does not attach.

---

## 7. Sharp 2026 no-go certificate

No unconditional theorem audited through 30 Aug 2026 gives the following Route212-strength estimate:

\[
\boxed{
\sum_{u\asymp X}\mu(u)
\sum_{k\asymp C/Q}(\log k)
\sum_{t\in I_{u,k}}
\mu(n_0+(k/d)t)
\mu(E_0-(Bu/d)t)
W_{u,k}(t)
\ll_A XY(\log N)^{-A},
}
\tag{500.12}
\]

uniformly for the fixed adversarial Goldbach target, where

\[
d=(Bu,k)\mid C,\qquad
|\Delta|=C/d\gg\max\{Y,Q\}.
\tag{500.13}
\]

An equivalent theorem could be phrased as a **squarefree-restricted reflected Liouville/Möbius correlation theorem** for

\[
\lambda(x)\lambda(C'-x),
\]

uniform on the exact sparse AP/components and jointly over the H4 target-divisor family, with enough saving to restore all outer ledgers. A theorem for the whole reflected convolution alone is insufficient; a theorem averaged over generic shifts alone is also insufficient.

This is the sharpest current interface identified by G500.

---

## 8. What changed relative to Route212/G479

Route212's conclusion “current fixed-shift/log-averaged/almost-all-scale theorems have the wrong quantifiers” remains correct, but the 2026 audit sharpens it in two ways:

1. **Current shift technology is stronger than that wording suggests.** Tao–Teräväinen 2026 gives natural averages with common small-parameter uniformity outside a quantitative exceptional-scale set; Guo v3 gives all-scale and long-window logarithmic shift results.
2. **The invariant obstruction is not just coefficient growth.** After scaling the Liouville factors, Route212 is a large-fixed-determinant reflected problem. The determinant obeys `C/d>>max(Y,Q)`, and the selected determinants form a sparse target-divisor family. This simultaneously explains why the new small-shift theorems and the existing reflected-convolution theorem miss each other.

No new unconditional H4 deletion beyond the Route195/208 joint-root frontier follows.

## Classification

| Claim | G500 status |
|---|---|
| Route212 determinant `Delta=C/d` | **proved algebra** |
| bulk lower bound `C/d >> max(Y,Q)` | **proved algebra (dyadic constants)** |
| Liouville scaling to reflected pair `lambda(x)lambda(C'-x)` | **proved exact identity, with squarefree selectors retained for Möbius** |
| Mangerel 2024 matches reflected whole-sum geometry | **YES, but only strict non-extremality** |
| Tao–Teräväinen 2026 attaches to Route212 | **NO — large determinant/reflection + exceptional scale + fixed saving** |
| Guo v3 shift-window results attach | **NO — logarithmic/shift-average + sparse target-divisor family + reflection** |
| fixed-polynomial linear-factor results attach | **NO — fixed coefficients / sign-change strength** |
| Green large-modulus theorem attaches | **NO — prime modulus + fixed residue** |
| unconditional beyond-joint-root H4 collar from current literature | **NONE FOUND / OPEN** |
| missing interface | **(500.12), equivalently fixed-target reflected squarefree binary cancellation with joint signed family restoration** |
| Goldbach conjecture | **OPEN** |

## Goldbach

**OPEN.** G500 is a literature/interface audit, not a proof of Goldbach.
