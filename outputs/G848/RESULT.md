# G848 RESULT — rigorous numerical re-audit of Runbo Li's published 1.9728 coefficient

Date: 2026-09-01  
Durable child: `Goldbach G848`  
Logical session: `s_aa385b8bc6777ae2af65020d`

## Verdict

**PARTIAL INTERNAL NUMERICAL CERTIFICATION / PRECISE RESIDUAL IDENTIFIED.**

G848 independently reconstructs the complete 15-term numerical ledger behind Runbo Li's published lower coefficient `1.9728`, directly from Li's primary paper and the author's official arXiv ancillary Mathematica notebook.

The main conclusions are:

1. The **algebraic signed combination is internally certified**. Using exactly the one-sided decimals printed in the paper gives
   \[
   3S_1+S_2-2S_3-S_4-S_5-S_6-S_7+S_8+S_9+S_{10}
   -2S_{11}-S_{12}-S_{13}-S_{14}-S_{15}
   =7.891266,
   \]
   hence
   \[
   \boxed{7.891266/4=1.9728165>1.9728.}
   \]
   The exact printed-decimal cushion above `1.9728` is therefore only
   \[
   \boxed{1.65\times10^{-5}.}
   \]

2. The official author notebook evaluates the same signed expression to
   \[
   \boxed{1.9728182870748967\ldots}
   \]
   and exact decimal recombination of the displayed `S_1,...,S_15` outputs gives
   \[
   \boxed{1.972818287074897708975.}
   \]
   Thus the raw-notebook adverse numerical-error budget in the unquartered signed sum is only
   \[
   \boxed{7.31482995908359\times10^{-5}.}
   \]

3. Every author-notebook raw value lies on the correct side of the paper's printed directed decimal. However, this is **not yet a rigorous numerical proof** of those one-sided inequalities. The notebook supplies numerical approximations, not validated interval enclosures.

4. The weakest directed rounding cushion is the four-dimensional term
   \[
   \boxed{S_{14}:\quad 0.1935019824660735769\ldots < 0.193502,}
   \]
   with only
   \[
   \boxed{1.75339264231\times10^{-8}}
   \]
   between the raw notebook output and the printed upper bound.

5. A sharper source-consistency issue occurs inside `S11`--`S15`. The notebook substitutes the raw numerical value
   \[
   G_1^{\rm nb}=6.069319445274914,
   \]
   whereas the paper's directional numerical statement is
   \[
   G_1<6.06932.
   \]
   Replacing the raw value by the paper-safe upper value through the elementary monotonicity inequality
   \[
   \min(A,(1+r)B)\le (1+r)\min(A,B),\qquad r\ge0,
   \]
   leaves the printed `S11`, `S12`, `S13`, and `S15` upper bounds safely intact, but for `S14` gives
   \[
   \frac{6.06932}{6.069319445274914}
   \cdot0.1935019824660735769
   =0.1935020001518132767\ldots,
   \]
   which exceeds the printed `0.193502` by only
   \[
   \boxed{1.51813276798\times10^{-10}.}
   \]
   This is **not a counterexample to Li's estimate**: the scaling inequality is deliberately coarse and the raw `S14` value itself has not been enclosed rigorously. It is a precise statement of where the simplest source-legal repair stops.

6. G848 also removes one apparent numerical complication from the future certification. On the well-factorable branches of `S14` and `S15`, the linear-sieve argument `s` is rigorously in `1<s<3`; indeed, using the source maximum distribution level `19101/32000` and `k_1=11.49`,
   \[
   s\le \frac{19101}{32000}\frac{1149}{100}-4
   =\frac{9147049}{3200000}
   =2.8584528125<3.
   \]
   Hence the dimension-one linear sieve has the exact elementary form
   \[
   F(s)=\frac{2e^\gamma}{s}
   \]
   on those branches. Thus a successor rigorous certification of `S14/S15` need not trust the external `SieveFunctions.m` implementation for that `F` factor; the remaining hard numerical objects are an explicit piecewise four-dimensional integral and a certified upper value for `G_1`.

Accordingly, G848 **does not promote the published coefficient `1.9728` from a primary-source/literature theorem to a fully internally interval-certified project theorem**. It does substantially narrow the missing numerical certificate to explicit one-sided enclosures, with `S14` the sharpest paper-style bottleneck.

This audit does **not** refute Runbo Li's theorem. It changes only the project's evidence classification of the decimal computation.

**Binary Goldbach remains OPEN.**

---

## 1. Primary numerical source recovered exactly

The relevant primary result is Runbo Li's paper *On Chen's theorem, Goldbach's conjecture and almost prime twins II* (published in *Mathematical Reports* in 2026; arXiv source chain `2405.05727v4`).

The arXiv submission includes the author's actual ancillary calculation files. G848 downloaded, task-locally:

- `sources/_Goldbach_II.nb` — SHA-256
  `B100E3FFB6798A25B8E3FE1EFD8FD366E191B918DAABB0814EA5EA1AC442775B`;
- `sources/SieveFunctions.m` — SHA-256
  `D05105AD6DDA489B8114BB1C3C0BD1928BC71C783367023125FDA198BA85A545`.

This is materially stronger provenance than reconstructing the numbers from rounded values in a secondary note: the notebook contains the actual definitions, integrations, parameter choices, displayed outputs, and final signed combination.

**Current-status check (2026-09-01):** the Romanian Academy / *Mathematical Reports* 2026 issue still lists the published article at volume 28(78), nos. 1--2, pp. 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`; Runbo Li's current publication page also lists it as published. Targeted searches for the title/DOI together with `erratum`, `correction`, `retraction`, or `withdrawal` found no such notice. This is a status/provenance check only, not an independent proof of the numerical inequalities.

G848 did not use unfinished G824/G830 outputs as positive evidence. They were explicitly excluded at the dependency gate regardless of any later sibling completion chronology.

---

## 2. Exact signed ledger

The final weighted inequality uses the signed coefficient packet

\[
\boxed{
\mathcal L=
3S_1+S_2-2S_3-S_4-S_5-S_6-S_7+S_8+S_9+S_{10}
-2S_{11}-S_{12}-S_{13}-S_{14}-S_{15}.
}
\tag{2.1}
\]

The paper prints the following directed numerical constants:

| term | direction needed | printed value | notebook raw value | directed raw-to-print cushion |
|---|---:|---:|---:|---:|
| `S1` | lower | 12.902021 | 12.902021198305567 | `1.98305567e-7` |
| `S2` | lower | 6.533916 | 6.533916074413712 | `7.4413712e-8` |
| `S3` | upper | 10.436523 | 10.43652258102573 | `4.1897427e-7` |
| `S4` | upper | 3.311305 | 3.3113047428125117 | `2.571874883e-7` |
| `S5` | upper | 0.272301 | 0.27230091024872316 | `8.975127684e-8` |
| `S6` | upper | 5.259433 | 5.25943291095352 | `8.904648e-8` |
| `S7` | upper | 2.659313 | 2.6593129122924477 | `8.77075523e-8` |
| `S8` | lower | 2.421452 | 2.4214527588254584 | `7.588254584e-7` |
| `S9` | lower | 1.382532 | 1.382532357898414 | `3.57898414e-7` |
| `S10` | lower | 0.960457 | 0.9604572683326614 | `2.683326614e-7` |
| `S11` | upper | 1.30656 | 1.3065591849421172 | `8.150578828e-7` |
| `S12` | upper | 3.912436 | 3.9124355230893557 | `4.769106443e-7` |
| `S13` | upper | 2.835087 | 2.8350861016936713 | `8.983063287e-7` |
| `S14` | upper | 0.193502 | 0.1935019824660735769 | **`1.75339264231e-8`** |
| `S15` | upper | 0.183611 | 0.1836102905953584272 | `7.094046415728e-7` |

All comparisons in this table are exact decimal arithmetic on the displayed strings; no floating-point comparison is used.

Substituting only the printed directed decimals into (2.1) gives exactly

\[
\mathcal L_{\rm printed}=7.891266,
\qquad
\frac{\mathcal L_{\rm printed}}4=1.9728165.
\tag{2.2}
\]

Thus the paper-style rounded ledger has coefficient margin

\[
1.9728165-1.9728=0.0000165.
\tag{2.3}
\]

The raw author-notebook outputs instead give exactly, when interpreted as their displayed decimal strings,

\[
\mathcal L_{\rm raw}=7.8912731482995908359,
\]

\[
\frac{\mathcal L_{\rm raw}}4
=1.972818287074897708975.
\tag{2.4}
\]

The notebook's final Mathematica output `1.9728182870748967` agrees with (2.4) to the expected displayed precision.

**Status:** the ledger arithmetic and rounding directions are `proved_lemma / exact finite arithmetic`. The analytic truth of the individual numerical integral inequalities is a separate question.

---

## 3. Why the ancillary notebook is reproducible evidence, not a rigorous interval certificate

The official notebook is unusually useful because it exposes the author's calculation. But several features prevent G848 from treating its displayed outputs as mathematical interval bounds without additional work.

### 3.1 Numerical warnings are explicitly suppressed

At notebook initialization the author executes

- `Off[NIntegrate::slwcon]`,
- `Off[NIntegrate::inumr]`,
- `Off[NIntegrate::eincr]`.

These suppress, respectively, messages involving slow convergence, nonnumerical integrands encountered during numerical integration, and increases in estimated error.

Suppression is not itself evidence that a calculation is wrong. It does mean that the stored notebook outputs cannot be promoted to rigorous one-sided enclosures merely because no warning is visible.

### 3.2 No explicit one-sided error enclosure is present

A source scan finds no explicit `AccuracyGoal` or `PrecisionGoal` setting. Several nested integrals use `WorkingPrecision -> 15`. The final four-dimensional `S14` and `S15` integrations use only

`WorkingPrecision -> 8`

with a global-adaptive Gauss--Kronrod method and `MaxErrorIncreases -> 1000`.

The notebook output for `S14`, for example, is explicitly an 8-digit-precision numerical object:

`0.1935019824660735769`8.`

This is a numerical approximation with Mathematica precision metadata, not an outward-rounded interval proof of `S14 < 0.193502`.

### 3.3 The external sieve-function package disclaims certified accuracy

The ancillary `SieveFunctions.m` package identifies itself as William F. Galway's 2009 package and states near the beginning:

> “we cannot guarantee the accuracy of any results computed with this package.”

G848 does not interpret that disclaimer as a defect in the mathematics. It simply prevents the project from treating the package's ordinary numerical return values as rigorous interval enclosures without an independent validation layer.

### 3.4 Local reproducibility limitation

No Wolfram kernel is installed in the current local environment, so G848 did not rerun the notebook in Mathematica. This is not the decisive obstruction: a second ordinary `NIntegrate` run, even at higher precision, would be an excellent numerical cross-check but still would not by itself prove an outward one-sided bound at the `10^{-8}` scale.

---

## 4. Exact `G1` splice audit

The source notebook defines a numerical auxiliary `G1[l]`. At the value used later it records

\[
G_1^{\rm nb}=6.069319445274914.
\tag{4.1}
\]

The paper then records the convenient directional decimal

\[
G_1<6.06932.
\tag{4.2}
\]

However, the notebook definitions of `S11`--`S15` embed the raw number (4.1), not the upper endpoint (4.2).

Put

\[
1+r=\frac{6.06932}{6.069319445274914}.
\]

Exact decimal division gives

\[
r=9.1398235173\ldots\times10^{-8}.
\tag{4.3}
\]

For the appearances of `G1` in these positive upper-integrand expressions, the elementary inequality

\[
\min(A,(1+r)B)\le(1+r)\min(A,B)
\tag{4.4}
\]

and ordinary linearity outside the `Min` region give a safe but coarse multiplicative repair.

Applying `(1+r)` to the raw outputs gives the following residual room below the printed upper constants:

| term | paper upper | crude repaired raw upper | remaining paper margin |
|---|---:|---:|---:|
| `S11` | 1.30656 | 1.30655930435932085... | `6.9564e-7` |
| `S12` | 3.912436 | 3.91243588067905774... | `1.1932e-7` |
| `S13` | 2.835087 | 2.83508636081553756... | `6.3918e-7` |
| `S14` | 0.193502 | **0.1935020001518132768...** | **`-1.51813e-10`** |
| `S15` | 0.183611 | 0.183610307377014947... | `6.9262e-7` |

Thus the crude source-legal repair succeeds automatically for four of the five terms but misses `S14` by

\[
\boxed{1.5181327679828\times10^{-10}.}
\tag{4.5}
\]

Equivalently, for this crude repair to prove the printed `S14` upper bound, the value of `S14` computed at `G_1^{nb}` would need to be at most

\[
0.193501982314260313977\ldots,
\]

whereas the stored notebook output is

\[
0.1935019824660735769\ldots,
\]

a difference of

\[
\boxed{1.5181326292282\times10^{-10}.}
\tag{4.6}
\]

Again, (4.5)--(4.6) **do not show that the mathematical integral violates the paper's upper bound**. They show exactly that the simplest monotone replacement of the raw auxiliary number by the paper-safe endpoint does not certify that *individual printed S14 decimal*.

Crucially, this local miss does **not** consume the final `1.9728` margin. If one keeps every other paper-directed decimal unchanged and enlarges only `S14` to the crude G1-safe value `0.1935020001518132768...`, the final coefficient is still

\[
\boxed{1.9728164999620466808\ldots>1.9728,}
\]

with margin `1.64999620466808e-5`. Even the coarser diagnostic that scales the entire raw `S11`--`S15` block by `6.06932/6.069319445274914` while retaining the other paper-directed constants gives `1.9728172105644836931...>1.9728` (conditional, of course, on those raw base integrals). Thus the `G1` splice is a **termwise-certification wrinkle, not the global numerical gate**.

The genuine remaining gate is validated one-sided quadrature/enclosure for the integral values themselves. The `1.5181327e-10` number is the sharpest concrete residue of the simplest *termwise paper-style repair*, not a deficit of the final signed coefficient.

---

## 5. New simplification of the `S14/S15` certification target

The apparent need to interval-evaluate the external linear-sieve implementation inside the four-dimensional `S14` and `S15` integrals can be removed.

On the `S14` well-factorable branch, define

\[
s=\frac{\Theta(t_1,t_2,t_3)-t_1-t_2-t_3-t_4}{t_4}.
\]

The branch condition contains

\[
t_1+t_2+t_3+2t_4<\Theta(t_1,t_2,t_3),
\]

hence

\[
s>1.
\tag{5.1}
\]

All four variables are at least `1/k1`, where

\[
k_1=11.49=\frac{1149}{100}.
\]

Using the primary-source maximum distribution level

\[
\Theta\le\frac{19101}{32000},
\]

we obtain

\[
\begin{aligned}
s
&\le
\frac{19101}{32000}k_1-4\\
&=
\frac{9147049}{3200000}\\
&=2.8584528125<3.
\end{aligned}
\tag{5.2}
\]

The same argument applies to the reversed well-factorable branch in `S15`.

For the dimension-one linear sieve, the source definition gives

\[
F(s)=\frac{2e^\gamma}{s},\quad f(s)=0\qquad(0<s\le2),
\]

and

\[
(sF(s))'=f(s-1).
\]

For `2<s<3`, one has `s-1<2`, so `f(s-1)=0`; continuity from `s=2` therefore gives

\[
\boxed{F(s)=\frac{2e^\gamma}{s}\qquad(0<s<3).}
\tag{5.3}
\]

Consequently the `F` branch in `S14` simplifies exactly to

\[
\boxed{
\frac{4}{
(\Theta-t_1-t_2-t_3-t_4)t_1t_2t_3t_4
}.
}
\tag{5.4}
\]

There is an analogous elementary expression for `S15`.

This is useful successor information: a rigorous `S14/S15` interval calculation can be implemented from rational inequalities, elementary functions, the explicit piecewise `omega_1`, and a certified `G_1` upper enclosure. It need not trust `SieveFunctions.m` for the most sensitive four-dimensional branch.

**Status:** `proved_lemma`, given the primary-source distribution-level bound.

---

## 6. What remains to upgrade 1.9728 to full internal numerical certification

There are two possible certification styles.

### 6.1 Reproduce the paper's termwise directed bounds

One may prove, with outward-rounded interval arithmetic, each of

\[
S_1\ge12.902021,\ldots,S_{15}\le0.183611
\]

in its required direction. In this route the sharpest target is the `S14` enclosure

\[
\boxed{S_{14}<0.193502.}
\tag{6.1}
\]

Because the raw value has only `1.7534e-8` of room, a rigorous enclosure should be substantially tighter than `1e-8`, preferably with an explicit safety factor.

The immediate subtargets are:

1. independently certify a one-sided bound for `G_1` at least as strong as `G_1<6.06932`;
2. evaluate the now-elementary/piecewise four-dimensional `S14` integrand with directed interval arithmetic, splitting at every `Theta`, `Boole`, `Min`, and `omega_1` boundary;
3. repeat for `S15` and then the remaining terms as needed.

### 6.2 Certify the final signed combination directly

Termwise decimal bounds are sufficient, but not logically necessary. From the raw displayed outputs the whole signed numerator has margin

\[
\boxed{
\mathcal L_{raw}-7.8912
=0.0000731482995908359.
}
\tag{6.2}
\]

Therefore a joint directed numerical enclosure for the final signed functional would suffice if its total adverse error is below `7.31483e-5`. Such a joint certificate could in principle be much less demanding than proving every printed six-decimal inequality separately, provided dependencies and signs are handled before any positive norm or independent error padding destroys the cancellation.

No such validated joint interval computation is supplied by the author notebook or by G848.

---

## 7. Claim classification

| claim | G848 status |
|---|---|
| exact final sign pattern of `S1,...,S15` | **PRIMARY SOURCE + CHECKED** |
| printed directed decimals imply `1.9728165` | **PROVED / exact decimal arithmetic** |
| raw notebook outputs recombine to `1.972818287074897708975` | **PROVED / exact decimal arithmetic on displayed outputs** |
| raw notebook outputs lie on correct side of all printed directed decimals | **FINITE VERIFIED / exact string-decimal comparison** |
| notebook outputs are rigorous one-sided interval bounds | **NOT ESTABLISHED** |
| ancillary notebook suppresses three `NIntegrate` warning classes | **SOURCE-VERIFIED** |
| `S14/S15` use `WorkingPrecision -> 8` and no explicit AccuracyGoal/PrecisionGoal | **SOURCE-VERIFIED** |
| `SieveFunctions.m` provides a certified-error guarantee | **NO; package explicitly disclaims guaranteed accuracy** |
| naive paper-safe `G1` replacement preserves `S11,S12,S13,S15` printed bounds | **PROVED conditional on raw base values** |
| same naive repair preserves `S14<0.193502` | **NO; misses by `1.51813e-10`** |
| this miss refutes Li's `S14` bound | **NO** |
| `1<s<3` throughout `S14/S15` well branch | **PROVED from source bounds** |
| linear-sieve `F` in the sensitive `S14/S15` well branch is elementary `2e^gamma/s` | **PROVED** |
| published `1.9728` coefficient fully internally interval-certified by G848 | **NO / PRECISE NUMERICAL RESIDUE REMAINS** |
| Runbo Li theorem as literature input | **NOT REFUTED** |
| binary Goldbach | **OPEN** |

---

## 8. Reproducibility artifacts

`outputs/G848/checker.py` performs only exact/source-verification tasks that are legitimately machine-checkable without assuming the truth of the integrals:

- SHA-256 verification of task, protocol and ancillary sources;
- exact decimal recombination of printed and raw coefficients;
- exact direction/cushion checks;
- exact `G1` monotonicity residual calculation;
- exact rational proof of the `s<3` numerical upper bound;
- source scans for numerical warning suppression, precision settings, and the `SieveFunctions.m` accuracy disclaimer.

It deliberately prints:

> `No statement here certifies the NIntegrate values themselves; that is the remaining numerical gate.`

This separation is essential: finite recomputation is evidence and bookkeeping, not a proof of a numerical integral inequality unless accompanied by a mathematically valid error enclosure.

---

## Parent-facing conclusion

G848 materially upgrades the provenance and precision of the project's use of Runbo Li's `1.9728` coefficient, but it stops short of a full internal numerical certification.

The good news is that the final arithmetic is clean: the paper's own one-sided decimals imply `1.9728165`, and the official ancillary notebook's raw outputs imply `1.9728182870748977...`. Nothing in this audit suggests a large numerical discrepancy.

The important caution is that the safety margin is very small relative to the way the final four-dimensional terms were computed. The notebook's most sensitive upper bound `S14<0.193502` has only `1.7534e-8` of raw rounding room; `S14/S15` were run at `WorkingPrecision -> 8`; relevant numerical warnings were disabled; and no validated outward error interval is stored. Moreover, replacing the raw embedded `G1` value by the paper's safe upper endpoint exhausts the `S14` margin under the simplest monotone repair, missing by `1.5181e-10`.

That is a **certification gap, not a detected mathematical contradiction**.

A successor child can now attack a sharply defined target: rigorous outward interval evaluation of the explicit `G1` and `S14` functionals. G848 proves that the sensitive linear-sieve factor inside `S14/S15` reduces to the elementary formula `F(s)=2e^gamma/s`, so that successor no longer needs to validate the whole legacy sieve-function package on the four-dimensional critical branch.

\[
\boxed{\textbf{Runbo Li 1.9728: literature/source accepted, internally numerically not yet certified.}}
\]

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]
