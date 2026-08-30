# G169 RESULT — averaged Chowla/Elliott does not reach the Route090 diagonal-order four-Mobius moment

Date: 2026-08-29  
Durable child: `goldbach-g169-260829`  
Logical session: `s_39411e06fb024ad3e5b400b6`

## Executive verdict

**NO-MATCH for every genuine beyond-root power box currently isolated by Route090.**

For a smooth box

\[
a\asymp A,\quad c\asymp C,\quad b\asymp B,\quad d\asymp D,
\qquad AB\asymp CD\asymp N,
\qquad BD=N^{1-\delta},\ \delta>0,
\]

Route090 reduces the needed estimate to

\[
\sum_{b\asymp B}\sum_{d\asymp D}|M_{b,d}(N)|^2\ll N(\log N)^C,
\tag{G169.1}
\]

where

\[
M_{b,d}(N)=\sum_{ba+dc=N}\mu(a)\mu(c)V_{b,d}(a,c)
\]

with harmless smooth/logarithmic weights.  I re-derived the exact lattice and the second moment.  If `g=(b,d)` and `g|N`, write `b=gb_0`, `d=gd_0`, `(b_0,d_0)=1`.  Then every solution is

\[
a=a_*+d_0t,\qquad c=c_*-b_0t,
\tag{G169.2}
\]

and the active `t`-interval has length

\[
T_{b,d}\asymp \min(A/d_0,C/b_0)\asymp \frac{Ng}{BD}.
\tag{G169.3}
\]

The diagonal `t_1=t_2` sums to `N log^{O(1)}N`, exactly as Route090 claims.  In contrast, the trivial full second moment is

\[
\ll \frac{N^2}{BD}N^{o(1)}=N^{1+\delta+o(1)}.
\tag{G169.4}
\]

Thus a genuine beyond-root box requires a **full factor of essentially `T`** beyond the trivial correlation scale.  This is the decisive normalization test.

The off-diagonal at `h=t_1-t_2` is exactly

\[
\mu(a_*+d_0t)\mu(a_*+d_0(t-h))
\mu(c_*-b_0t)\mu(c_*-b_0(t-h)).
\tag{G169.5}
\]

Equivalently, after `s=t-h`, the same scalar `h` moves two affine arguments by the linked vector

\[
(d_0h,-b_0h).
\tag{G169.6}
\]

No audited MRT/Lichtman/Tao--Teräväinen/Guo theorem supplies the diagonal-order bound (G169.1).  More strongly, **even if one temporarily grants away the affine/linkage mismatch**, the published averaged-Chowla/Elliott gains are logarithmic relative savings from a trivial `HT` correlation total.  With the Route090 shift length `H\asymp T`, such a theorem gives at best

\[
T^2\times(\hbox{logarithmic saving}),
\]

whereas (G169.1) requires `T log^{O(1)}N` on the corresponding average scale.  For `T\gg N^\delta` this is a power-sized gap.  The actual theorem interfaces then fail for additional reasons: independent shift boxes versus the linked line (G169.6), pair-compression into a nonmultiplicative sequence, growing coefficients/moduli, logarithmic rather than Cesaro averaging, or exceptional scales/targets.

Hence **there is no rigorously surviving fixed-target Route090 high-high box supplied by the cited averaged Chowla/Elliott technology.**  Goldbach remains open.

---

## 1. Exact lattice, gcd, diagonal, and trivial scale

Fix `b,d` and set `g=(b,d)`.  The equation

\[
ba+dc=N
\]

has solutions only when `g|N`.  Then, with `b=gb_0`, `d=gd_0` and `(b_0,d_0)=1`, one particular solution `(a_*,c_*)` generates all solutions by (G169.2).  On a smooth dyadic box, both support inequalities give

\[
|t|\ll A/d_0\asymp Ng/(BD),\qquad
|t|\ll C/b_0\asymp Ng/(BD),
\]

so (G169.3) follows up to fixed smooth-box constants.

Squaring gives

\[
|M_{b,d}|^2
=\sum_{t,h}
\mu(a_*+d_0t)\mu(c_*-b_0t)
\mu(a_*+d_0(t-h))\mu(c_*-b_0(t-h))
W_{b,d}(t,h).
\tag{1.1}
\]

The smooth product weight is bounded and supported on `|h|\ll T_{b,d}`.

### Diagonal

For `h=0`, the absolute contribution is `\ll T_{b,d}`.  For fixed `g|N`, the number of pairs `b\asymp B,d\asymp D` with `(b,d)=g` is at most

\[
\ll \frac{BD}{g^2}.
\]

Therefore

\[
\sum_{\substack{b\asymp B,d\asymp D\\(b,d)=g}}
\operatorname{Diag}|M_{b,d}|^2
\ll \frac{BD}{g^2}\frac{Ng}{BD}
=\frac Ng.
\]

Summing over `g|N` gives

\[
\operatorname{Diag}\ll N\sum_{g|N}\frac1g
\ll N\log\log(3N),
\tag{1.2}
\]

and all inherited logarithmic/smooth coefficients only enlarge this to `N log^{O(1)}N`.

### Trivial full second moment

Using `|M_{b,d}|\ll T_{b,d}` instead gives, for every admissible `g`,

\[
\frac{BD}{g^2}\left(\frac{Ng}{BD}\right)^2
\ll \frac{N^2}{BD}.
\]

There are only `N^{o(1)}` relevant divisors `g|N`, hence

\[
\sum_{b,d}|M_{b,d}|^2
\ll \frac{N^2}{BD}N^{o(1)}.
\tag{1.3}
\]

At `BD=N^{1-\delta}` this is `N^{1+\delta+o(1)}`.  The Route090 target (G169.1) therefore requires a factor `N^{\delta-o(1)}`, equivalently essentially one whole lattice-length factor `T` in the dominant `g=1` sector.

This normalization is the first filter that every proposed averaged-Chowla attachment must pass.

---

## 2. Why ordinary averaged Chowla is quantitatively too weak even in an imaginary perfect match

Suppose, unrealistically, that the four-factor correlation (G169.5) were replaced by an ordinary two-point Chowla correlation of length `T` and that the physical `h` were exactly the theorem's shift.  MRT-type estimates have the shape

\[
\sum_{|h|\le H}
\left|\sum_{t\le T}F(t,h)\right|
\ll \varepsilon(T,H)HT,
\tag{2.1}
\]

where `\varepsilon` is a negative power of a logarithm, `\log\log H/\log H`, or merely `o(1)`.  Route090 has `H\asymp T`.  Consequently (2.1) gives

\[
\ll \varepsilon(T,T)T^2.
\tag{2.2}
\]

But diagonal-order second moment control needs

\[
\ll T\,\log^{O(1)}N.
\tag{2.3}
\]

Thus one would need

\[
\varepsilon(T,T)\ll T^{-1}\log^{O(1)}N,
\tag{2.4}
\]

not merely `\varepsilon=o(1)`.  None of the audited averaged Chowla/Elliott theorems has this strength.  In a genuine power box `T\gg N^\delta`, no fixed logarithmic saving can satisfy (2.4).

This point is independent of all slope, multiplicativity, residue-class, or exceptional-set issues.  Those issues only make the mismatch worse.

---

## 3. MRT 2015: strongest affine theorem and the exact failures

Primary source: Matomäki--Radziwiłł--Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121, especially Theorem `main` and Theorem `elliott-thm` in the authors' TeX.

### 3.1 What MRT actually gives

For fixed `k` and `10\le H\le X`, Theorem `main` gives

\[
\sum_{h_2,\ldots,h_k\le H}
\left|\sum_{n\le X}\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)\right|
\]

\[
\ll k\left(\frac{\log\log H}{\log H}+\log^{-1/3000}X\right)H^{k-1}X,
\tag{3.1}
\]

and the same type of result for Möbius.

More importantly for this audit, Theorem `elliott-thm` allows **fixed positive affine coefficients**:

\[
g_j(a_jn+b_j+h_j),\qquad a_j\le \mathcal A,\quad b_j\le \mathcal A X,
\]

where only one `g_j` must be multiplicative.  Its bound carries a prefactor `\mathcal A^2` and the same logarithmic relative gain, and its stronger form fixes one shift while averaging the remaining `k-1` shifts independently.

### 3.2 Hostile correction: a negative physical slope is not, by itself, the first MRT obstruction

It would be too strong to reject MRT merely because (G169.5) contains `c_*-b_0t`.  Since all but one of the `g_j` in `elliott-thm` may be arbitrary 1-bounded functions, one may reflect an argument inside an arbitrary `g_j` while retaining one genuinely multiplicative Möbius slot.  Thus **sign alone is not the decisive MRT failure**.

### 3.3 First structural failure: a linked one-dimensional shift family is not an independent shift box

The Route090 off-diagonal uses one scalar `h` and the linked additive displacements

\[
(d_0h,-b_0h).
\]

MRT averages `h_2,\ldots,h_k` independently over a rectangular box.  To encode the Route line literally, one must restrict that box to a low-dimensional arithmetic slice such as

\[
(h_2,h_3)=(d_0h,b_0h)
\]

(up to harmless translations/reflections).  Since MRT bounds a sum of **absolute values**, restricting to the slice gives no density factor for free.  If two independent theorem shifts are needed, a full `H^2` bound restricted trivially to a line loses one entire factor `H`; for the four separate factors and the one-fixed-shift form, the ambient shift volume can be `H^3`, losing still more.

Moreover the raw additive theorem shifts have size up to `d_0T` and `b_0T`, while the Route summation variable has length only `T`.  Using the theorem without further padding therefore conflicts with `H\le X`; padding the summation range to the affine-argument scale merely inserts another coefficient/volume loss.

### 3.4 Pair compression does not fix the theorem interface

Define on the lattice

\[
F_{b,d}(t)=\mu(a_*+d_0t)\mu(c_*-b_0t).
\]

Then (1.1) is a correlation `F(t)F(t-h)`.  This removes the linked-vector notation, but `F_{b,d}` is not a multiplicative function of `t`.  Applying MRT with `k=2` would require at least one multiplicative coefficient function.  If instead one keeps one Möbius factor multiplicative and packages the other three into an arbitrary function, that arbitrary function depends on the shift `h`; MRT requires the `g_j` to be fixed before the shift averaging.

### 3.5 Growing coefficients make the loss worse

For genuine high-high boxes, `b_0,d_0` may be powers of `N`.  MRT's affine theorem is not coefficient-free: choosing `\mathcal A\ge\max(b_0,d_0)` costs `\mathcal A^2`.  Residue decomposition does not remove this cost uniformly.  Even if `b_0,d_0` were only polylogarithmic, the fundamental normalization failure in Section 2 would remain.

**Verdict for MRT:** no Route090 box beyond root.  The earliest universal quantitative failure is the missing `1/T` saving; the earliest literal-interface failure is the linked shift slice (or, after pair compression, loss of multiplicativity).

---

## 4. Lichtman 2022 and Lichtman--Teräväinen 2022

### 4.1 Lichtman, shifted primes / higher correlations

Primary source: Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, QJM 73 (2022), arXiv:2009.08969.

Theorem `thm:main` proves, under `\log H/\log_2X\to\infty`,

\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)),
\]

with a `\log^{-1/3+\delta}X` relative saving for `H=X^\theta`.

Theorem `thm:Chowktuple` gives, for `(\log X)^{300}<H<X`, fixed prime shifts, and `m` averaged Möbius shifts,

\[
\sum_{h_1,\ldots,h_m\le H}
\left|\sum_{n\le X}\prod_{j=1}^m\mu(n+h_j)\prod_i\Lambda(n+a_i)\right|
\ll
\frac{XH^m}{\min\{\psi(X)^m,(\log X)^{m/3-\delta}\}}.
\tag{4.1}
\]

The technical Theorem `thm:mainChowla` allows a fixed `L^2`-controlled weight `G(n)` but still averages ordinary additive shifts `n+h_j` independently and only supplies logarithmic savings.

None gives the `1/T` relative gain required by Section 2; and making `G` absorb the second same-side Möbius factor in (G169.5) leaves another `h`-dependent factor, so `G` would not be fixed.

### 4.2 Lichtman--Teräväinen, HLC/HLE on average

Primary source: Jared Duker Lichtman and Joni Teräväinen, *On the Hardy--Littlewood--Chowla conjecture on average*, Forum Math. Sigma 10 (2022), arXiv:2111.08912.

Theorem `thm_hybrid` fixes `h_2,\ldots,h_k,a_1,\ldots,a_\ell` and averages only `h_1`, giving

\[
\sum_{h_1\le H}\left|\sum_{n\le X}
\mu(n+h_1)\cdots\mu(n+h_k)
\Lambda(n+a_1)\cdots\Lambda(n+a_\ell)
\right|
\ll HX\frac{\log\log H}{\log H}
\tag{4.2}
\]

in its stated range, with an almost-all-shift quantitative refinement on polylogarithmic windows.  The HLE theorem `thm:multsums` has the same one-moving-shift geometry for fixed multiplicative functions.

Route090 requires the **same** `h` to move two factors at different speeds and opposite orientation.  If the second moving factor is absorbed into a fixed coefficient/function, that function becomes `h`-dependent.  Thus the theorem does not attach.  And even a hypothetical attachment would still have only the relative logarithmic gain of Section 2.

**Verdict for Lichtman / Lichtman--Teräväinen:** no match.

---

## 5. Tao 2016 and Tao--Teräväinen 2018: logarithmic, not the ordinary second moment

Tao's 2016 two-point theorem, arXiv:1509.05422, proves logarithmically averaged Chowla/Elliott for fixed affine forms.  The source explicitly distinguishes this from the ordinary/Cesaro conjecture.  A bound for

\[
\sum_{n\le x}\frac{f(n)}n
\]

does not imply the required bound for

\[
\sum_{n\le x}f(n)
\]

at one prescribed terminal scale.  Abel summation in the reverse direction gives no cancellation improvement without substantially stronger uniform local information.

Tao--Teräväinen 2018, arXiv:1708.02610, develops the structure of **logarithmically averaged** correlations.  Its odd-order Liouville/Möbius consequences do not yield cancellation for this four-factor even-order correlation, and the weight mismatch already prevents direct use in (G169.1).

**Verdict:** these results are important Chowla progress but are not an ordinary fixed-target Route090 second-moment theorem.

---

## 6. Tao--Teräväinen 2026: ordinary two-point progress, but wrong order/geometry/quantifier

Primary current source: Terence Tao and Joni Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2 (25 Apr 2026).

Its quantitative correlation theorem is a genuine **natural/Cesaro two-point** theorem for 1-bounded multiplicative functions, on dyadic scales outside a common exceptional set of scales of small logarithmic density.  Its usable special cases involve small shifts/moduli (and, in the affine specialization highlighted by Guo, small positive affine coefficients/intercepts).

This still does not control G169:

1. It is two-point, while (G169.5) is a four-Möbius second-moment correlation.
2. Compressing the two Möbius factors at one endpoint into `F_{b,d}(t)` makes `F` nonmultiplicative.
3. Trying to apply the theorem directly to `M_{b,d}` meets the fixed-sum anti-parallel forms `a_*+d_0t` and `c_*-b_0t`; reflecting one factor destroys multiplicativity of that slot.
4. The small-shift/modulus interface does not cover power-sized `b_0,d_0` uniformly.
5. Most decisively for Goldbach, the natural estimate is stated outside an exceptional **scale set**.  One prescribed target `N` is not licensed to avoid that set.

The theorem is therefore a genuine modern Cesaro improvement but not a fixed-target Route090 input.

---

## 7. Guo current v3: task-packet range correction, then no-match

Primary current source: Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, 26 Aug 2026.

### 7.1 The packet's “only polylog growing shifts” description is stale

Current v3 is substantially stronger than the earlier version:

- Theorem 1.6: all shifts `h\le(\log x)^A` for every fixed `A`, no shift exceptions, with a fixed power-log **harmonic** saving.
- Theorem 1.1: shifts up to `\exp((\log x)^\eta)`, `\eta<1`, outside an explicitly power-log sparse shift set.
- Theorems 1.2/1.3: fixed `L^p` moments over shift windows, with an **arbitrary 1-bounded second sequence**; for `H\ge x^\theta`, `\theta>1/3`, the high tail is arbitrarily power-log small.
- Theorem 1.4 / Theorem 11.8: quantitative first/second moment information on shorter polynomial or general growing shift windows.

So G169 does **not** rely on the obsolete claim that Guo only reaches a tiny fixed polylogarithmic range.

### 7.2 Why the stronger v3 still fails G169

All the displayed correlation theorems above are harmonic:

\[
\sum \frac{\lambda(n)b(n+h)}n.
\]

G164 showed an important positive fact: using the underlying 2026 Möbius Fourier-uniformity input and Guo's operator argument, one can derive ordinary Möbius reflection cancellation for **almost all reflection targets** in polynomial target windows.  That is a real near-match for a two-Möbius reflection problem.

It does not solve the present four-Möbius second moment.

At fixed `(b,d)`, set

\[
F_{b,d}(t)=\mu(a_*+d_0t)\mu(c_*-b_0t).
\]

Then G169 needs the average autocorrelation `F(t)F(t-h)`.  Guo's arbitrary-`b` theorem has one distinguished Liouville (or, after the G164 adaptation, Möbius) sequence in the first slot and one arbitrary shifted sequence in the second.  Here **both endpoint sequences are the nonmultiplicative pair `F_{b,d}`**.  Choosing one individual Möbius factor as the distinguished slot leaves an extra same-endpoint Möbius factor depending on `t`; it cannot be absorbed into `b(n+h)` without making `b` depend on the shift.

Thus the arbitrary-`b` flexibility does not encode (G169.5) with a fixed second sequence.

There is also a pure strength failure.  Even if one pretended that the harmonic theorem did apply to `F`, a fixed power-log harmonic gain on a dyadic interval converts at best to an ordinary correlation of size

\[
T(\log T)^{-A}
\]

for any fixed `A`, not `O(1)` per shift.  Summing `H\asymp T` shifts gives `T^2(\log T)^{-A}`, still much larger than the diagonal scale `T\log^{O(1)}N` whenever `T` is a genuine power of `N`.  Arbitrarily large **fixed** logarithmic exponents do not beat `N^\delta`.

**Verdict for Guo v3:** stronger than the packet states, but still no G169 box.

---

## 8. Almost-all-shift statements do not survive the Route090 normalization

Suppose, again generously, that one had for each `(b,d)` a theorem saying all but

\[
E\ll H(\log T)^{-C}
\]

shifts satisfy an ordinary correlation bound

\[
\ll T(\log T)^{-A},
\]

with `H\asymp T`.  Bounding exceptional shifts trivially gives

\[
\sum_{|h|\le H}|\operatorname{Corr}(h)|
\ll T^2(\log T)^{-A}+T^2(\log T)^{-C}.
\tag{8.1}
\]

For fixed `A,C`, (8.1) is still `T^{2-o(1)}`, not the required `T\log^{O(1)}N`.

MRT's quantitative `k=2` exceptional-set theorem is no better for this purpose.  For fixed `\eta>0`, it gives correlation at most `\eta T` for all but `H^{1-\eta/5000}` shifts in a fixed large window.  The good shifts already contribute `\eta T^2`; `\eta` is fixed, not `1/T`.  Choosing `\eta=\eta(T)` is not licensed by the theorem's fixed-parameter quantifiers.

So the almost-all-shift issue is not merely “an exceptional h might occur”.  **Even after spending the exceptional set perfectly, the quantitative normalization is still too weak.**

For Tao--Teräväinen 2026, the exception is instead in the outer scale; a fixed Goldbach target may simply lie at an exceptional scale.  For G164's Guo-derived reflection consequence, the exceptions are reflection targets; again one prescribed target is not excluded.

---

## 9. Residue classes, characters, and affine changes do not repair the mismatch

Several natural repairs were checked.

1. **Common affine reparameterization.**  It multiplies the two Route slopes by the same scalar, so their ratio remains `-b_0/d_0`; it does not turn the pair into parallel equal-speed shifts.
2. **Progression restriction.**  Replacing `t` by the actual first argument `n=a_*+d_0t` makes the other argument an affine reflection on the residue class `n\equiv a_*\pmod{d_0}`.  Character orthogonality modulo `d_0` costs a modulus that may be power-sized; the current TT small-modulus interface does not cover it, and MRT's affine interface pays growing-coefficient losses.
3. **Reflect an arbitrary function.**  This is legal inside MRT for nonmultiplicative slots, so negative slope alone is not fatal.  It does not remove the linked-shift slice or the missing `1/T` gain.
4. **Pair the two endpoint factors.**  This yields the clean autocorrelation `F(t)F(t-h)` but `F` is nonmultiplicative, defeating MRT/TT multiplicative slots and Guo's distinguished Möbius/Liouville first slot.
5. **Characters to separate the linked line.**  Orthogonality can enforce congruences but does not manufacture a density saving when the theorem only gives a positive `L^1` sum over an ambient independent-shift box.  One still pays the missing shift dimensions, plus modulus losses.

No legal transform found here converts the current theorem interfaces into (G169.1).

---

## 10. Fixed diagnostic strips remain outside any high-high averaging claim

G162 already corrected an unsafe localization claim: the literal `b=d=2` cell is a useful theorem-interface diagnostic but is not a robust isolated obstruction after legal one-sided recombination.  The fixed odd strip

\[
(\log 3)\sum_c\mu(c)\Lambda(N-3c)w(c/N)
\]

survives as a genuine fixed-target Möbius--prime diagnostic.

G169 concerns the high-high second-moment proposal, so an average over large `B,D` cannot silently dispose of `d=3`.  Even a future proof of all genuine high-high boxes would still need a separate legal treatment of such fixed small-factor strips and compatibility with Route085's global main-term recombination.

No cited averaged Chowla/Elliott theorem supplies that treatment.

---

## 11. Precise no-match statement

**Proposition (G169 audit conclusion).**  Fix `\delta>0`.  In a Route090 smooth box satisfying

\[
AB\asymp CD\asymp N,\qquad BD=N^{1-\delta},
\]

none of the audited results of MRT 2015, Lichtman 2022, Lichtman--Teräväinen 2022, Tao 2016, Tao--Teräväinen 2018, Tao--Teräväinen 2026, or Guo v3 (26 Aug 2026) implies

\[
\sum_{b\asymp B,d\asymp D}|M_{b,d}(N)|^2\ll N(\log N)^C
\]

for every fixed admissible `N` and any fixed `C`.

The obstruction can be certified before any conjectural step:

- the diagonal scale is `N log^{O(1)}N`;
- the trivial second moment is `N^{1+\delta+o(1)}`;
- available averaged-Chowla/Elliott estimates supply only logarithmic relative savings (or qualitative `o(1)`) from the correlation volume, not the required factor `T\asymp N^\delta`;
- the exact Route correlation lies on the linked affine shift line `(d_0h,-b_0h)`;
- compressing to one shift produces a nonmultiplicative pair sequence;
- current natural two-point progress has exceptional scales and does not give a four-point fixed-target theorem;
- current Guo v3 remains harmonic/two-point at theorem level, and its arbitrary-second-sequence flexibility does not absorb the extra same-endpoint Möbius factor with a shift-independent sequence.

There is therefore **no nontrivial covered beyond-root power region** to promote from this route.

A merely logarithmic/root collar may of course have different bookkeeping, but no claimed Goldbach saving follows here: the trivial second moment then cancels the Cauchy gain, and the cited averaged Chowla bounds do not create the missing power at a fixed target.

---

## 12. Parent-safe promotion

The safe conclusion to promote is:

> Route090's exact high-high second moment is much stronger than a standard averaged Chowla statement.  For `g=(b,d)|N` the lattice length is `T~Ng/(BD)`, the diagonal summed over `(b,d)` is `N log^{O(1)}N`, while the trivial second moment is `N^2/(BD)`.  Hence at `BD=N^{1-delta}` one must save essentially a full factor `T~N^delta`.  MRT/Lichtman averaged Chowla/Elliott gives only logarithmic relative savings from the `H*T` correlation volume; even with perfect geometric matching it cannot reach diagonal order.  In reality the Route off-diagonal is the linked different-slope four-Mobius family `(d0 h,-b0 h)`, while the cited theorems average independent shifts, require a multiplicative slot after any pair compression, or are two-point/logarithmic/almost-all-scale.  Guo arXiv:2608.23500v3 is stronger than the task packet's old polylog description (stretched-log almost-all shifts and polynomial shift-window moments), but this does not change the verdict.  No genuine beyond-root fixed-target box is covered, and fixed strips such as `d=3` remain separate obligations.

Goldbach is not proved.

---

## 13. Primary-source provenance

Directly audited primary sources:

1. K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121; local author TeX `outputs/G112/sources/mrt_chowla/Chowla.tex`, especially `main`, `th:quant`, `elliott-thm`.
2. J. D. Lichtman, *Averages of the Möbius function on shifted primes*, QJM 73 (2022), arXiv:2009.08969; local author TeX `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, especially `thm:main`, `thm:Chowktuple`, `thm:mainChowla`.
3. J. D. Lichtman, J. Teräväinen, *On the Hardy--Littlewood--Chowla conjecture on average*, Forum Math. Sigma 10 (2022), arXiv:2111.08912; local author TeX `outputs/G112/sources/lichtman_teravainen/main.tex`, especially `thm_hybrid`, `thm:multsums`.
4. T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422.
5. T. Tao, J. Teräväinen, *The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chowla and Elliott conjectures*, arXiv:1708.02610.
6. T. Tao, J. Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2, 25 Apr 2026.
7. J. Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, 26 Aug 2026.
8. The related current 2026 Möbius Fourier-uniformity input used by Guo, as audited in G164: K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026), 967--1091.

Project sources read: `00_RESEARCH_PROTOCOL.md`, `tasks/G169.md`, Routes 085/086/089/090, G162 and G164.

No Lean/lake command was run.  No push was performed.  All G169-owned writes are under `outputs/G169/`.
