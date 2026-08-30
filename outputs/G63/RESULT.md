# G63 RESULT — stable tail verified; Triple short-Lambda interface is real but not a direct Route006 deletion; long-Lambda survivor remains

Date: 2026-08-29  
Durable child: `goldbach-g63-260829`  
Logical session: `s_04cea8e823e2260efa1f9995`

## Executive verdict

The hostile audit gives the following classification.

1. **The stable pure-tail identity is exact:**
   \[
   \boxed{
   \sum_{s\ge4}(-1)^{s-1}F_s=-\Lambda*H^{*3},
   \qquad H=1_{n>1}.
   }
   \]
   The finite Bonferroni formula
   \[
   \boxed{
   \sum_{s=1}^{K}(-1)^{s-1}F_s
   =\Lambda+(-1)^{K+1}\Lambda*H^{*K}
   }
   \]
   is also exact.  Prime powers do not create an exception: at `p^e` the stable tail is $-\binom{e-1}{3}\log p$.

2. **The identity survives the actual Route006 functional only if the cross-`s` recombination is performed before factorwise localization.**  External weights depending on the total integer, including the moving endpoint, congruence, `mu(N-n)`, and `log(k/(N-n))`, may multiply the pointwise identity.  But one may not take independently localized `s`-layer HB boxes and identify them cellwise with `-Lambda*H^3`.  In particular, pre-localizing the distinguished `log` slot produces `(L_I*mu)`, not a localized `Lambda` slot.

3. **Maynard's `prpstn:Triple` really does permit `delta=0`.**  The primary source explicitly says `MainProp` and the subsequent propositions in that section do not require `delta>0`.  At an exact separated balanced root modulus `Q=R=x^{1/4}`, `Triple` gives the strict short-residual range
   \[
   \boxed{M<x^{1/8}/(\log x)^{C(A)}}.
   \]
   For a fixed polylogarithmic root displacement, the same statement holds after enlarging `C`; for a general unspecified `x^{o(1)}` displacement one should retain Maynard's exact `x^{4delta}`, `x^{2delta}` formula.

4. **Therefore Route045's short-`Lambda` statement is valid as a bare post-compression AP theorem interface.**  Put `alpha_m=Lambda(m)/log x` (or normalize by `2log x`), smoothly partition the three `H` slots, and `Triple` gives arbitrary logarithmic saving for the centered AP discrepancy.  It has no Siegel--Walfisz hypothesis on the arbitrary residual and its proof handles tiny displayed factors.

5. **But `Triple` alone does not delete the actual Route006 stable-tail term.**  Route006 retains the coupled reflected arithmetic factor
   \[
   \mu(N-n)\log\frac{k}{N-n}\,1_{n<Y_k}.
   \]
   The smooth/cutoff pieces are harmless for the algebra, but `mu(N-n)` is not Maynard's residual coefficient and is not one of the three smooth displayed weights.  Thus the direct transfer “short `Lambda` => Route006 stable tail deleted” is **refuted** unless a prior exact transformation removes that reflected coefficient.  The mandatory Route044 file now itself points to the later Motohashi correction Route047; that route reorganizes the stable tail into a different low-divisor BV piece plus a fixed-reflection prime correlation, neither of which is a direct `Triple` application.  G63 does not independently re-audit Motohashi.

6. **A genuine relative-open long-`Lambda` theorem-interface survivor remains** for the bare post-compression AP problem.  One convenient box is
   \[
   \boxed{
   0.175<a,b_1<0.185,\qquad
   0.315<b_2,b_3<0.325,\qquad
   a+b_1+b_2+b_3=1,
   }
   \]
   centered at `(0.18,0.18,0.32,0.32)`, with `a` the `Lambda` exponent.  It survives `Triple`, Maynard/Lichtman DoubleDivisor, Fundamental/Type-I, every balanced Lichtman MainProp subproduct assignment, Maynard MainProp/SecondProp/Zhang, and Maynard `ExtendedTypeII`.  Route033 removes its medium-prime part but not the simultaneous all-gap remainder.

7. **Maynard `ExtendedTypeII` provides no hidden escape.**  At the zero-slack closure it requires `Q2<x^{1/16}` and, when `Q2=1`, the strict `Q3` interval collapses to `x^{1/10}<Q3<x^{1/10}`.  Assigning either balanced `x^{1/4}` modulus prime to `Q2` violates the first condition.  All nine assignments of the two prime factors among `Q1,Q2,Q3`, allowing bundling, fail.  The lemma itself also literally assumes `delta>0`; unlike `Triple`, exact `delta=0` may not be silently inserted.

8. **Route043's Iwaniec endpoint no-go survives the presence of `Lambda`.**  Iwaniec Theorem 4 obtains the `Q^2/log Q` true-order constant at `N=Q^2` only for the cropped coefficient
   \[
   a_n\left(1-\frac{\log n}{\log N}\right).
   \]
   On an uncropped localized endpoint pair, removing the crop loses two logarithms in the quadratic norm.  A natural `Lambda` logarithm does not compensate because the theorem is homogeneous; partial summation cannot create the total-product vanishing factor.  In a power-unbalanced 2+2 split the short pair can gain `1/log`, but the complementary long pair hits its own enlarged endpoint and loses the inverse logarithm, so the direct two-sided Cauchy/tensor route has no net logarithmic gain.

9. **Pointwise negativity is not a Route010/014 sign gain.**  Although
   \[
   -\Lambda*H^3\le0
   \]
   pointwise, a centered AP discrepancy of `Lambda*H^3` has either sign; the outer `mu(k)` adds another sign.  The task-local finite probe exhibits both signs already for `q=3`.  Routes010/014 constrain the full signed Route006 block, not an isolated pointwise component, so their negative-margin constants cannot be transported to the stable tail from pointwise negativity alone.

10. **Goldbach remains open.**  The useful correction is structural: the completed stable tail is much simpler than `F4`, and its short-`Lambda` bare AP cells fit a published theorem, but the actual reflected Route006 weight and the long-`Lambda` region still prevent a proof-level closure.

---

## 1. Exact algebra and prime-power sanity

Define

\[
F_s=L*H^{*(s-1)},
\qquad L(1)=0,\quad L(n)=\log n\ (n>1).
\]

Since `delta_1+H=1` and the Dirichlet inverse of the constant-one function is `mu`, coefficientwise finiteness gives

\[
\sum_{r\ge0}(-H)^{*r}=\mu.
\]

Hence

\[
\begin{aligned}
\sum_{s\ge4}(-1)^{s-1}F_s
&=-L*H^3*\mu\\
&=-(L*\mu)*H^3\\
&=-\Lambda*H^3.
\end{aligned}
\]

For `p^e`, $H^{*r}(p^e)=\binom{e-1}{r-1}$, whence

\[
(\Lambda*H^3)(p^e)=\binom{e-1}{3}\log p.
\]

Thus the stable tail vanishes for `Omega<4`, but proper prime powers with exponent at least four remain exactly as the convolution predicts.  The child script `stable_tail_probe.py` verifies the infinite-tail and finite-`K` identities through `n=500` and `K=7`.

---

## 2. The localization rule that must be respected

Let `W(n,k,N)` be any weight depending on the total integer and external Route006 parameters, but not on a chosen multiplicative factorization.  Then

\[
W(n,k,N)\sum_{s\ge4}(-1)^{s-1}F_s(n)
=-W(n,k,N)(\Lambda*H^3)(n)
\]

pointwise.  This covers the Route006 moving endpoint, congruence, reflected `mu(N-n)`, and logarithmic weight.

What fails is **cellwise factor-label cancellation**.  For example, if the original distinguished logarithmic slot is localized to a set `I`, the cross-`s` collapse is

\[
-(L_I*\mu)*H^3,
\]

not a dyadic localization of `-Lambda*H^3`.  The explicit probe gives

\[
(L_{\{2\}}*\mu)(6)=-\log2\ne0=\Lambda(6).
\]

Similarly, independently localizing every later `H` slot changes the geometric inverse.  The safe workflow is therefore:

\[
\boxed{
\text{cross-}s\text{ recombine first}\ \longrightarrow\ -\Lambda*H^3\ \longrightarrow\
\text{smoothly localize its four final slots.}
}
\]

This is a genuine cross-layer operation and cannot be reproduced after taking absolute values separately in the original `s`-layers.

---

## 3. Literal Maynard `Triple` audit

Maynard's primary statement is

\[
QR=x^{1/2+\delta},\qquad N_1N_2N_3M\asymp x,
\]

with

\[
M<\min\left(
\frac{R}{x^{4\delta}(\log x)^C},
\frac{Q^{1/2}}{x^{2\delta}(\log x)^C}
\right).
\tag{T}
\]

The arbitrary residual satisfies only `|alpha_m|<=tau(m)^A`; the three displayed variables have smooth unit-type weights.  The conclusion is the full uniform-residue averaged discrepancy with a supremum over primitive residue classes.

The source explicitly states that `MainProp` and the subsequent **propositions** in that section do not require positive `delta`, so `delta=0` is legal for `Triple`.

If

\[
Q=x^{1/4}(\log x)^u,\qquad R=x^{1/4}(\log x)^v,
\]

then `x^delta=(log x)^{u+v}` and the two ceilings in (T) become

\[
x^{1/4}(\log x)^{-4u-3v-C},
\qquad
x^{1/8}(\log x)^{-3u/2-2v-C}.
\]

Thus any fixed polylog-balanced box has a clean `x^{1/8}/log^{C'}` short-residual range.  This is the exact corrected version of Route045's root claim.

After the stable-tail collapse, choosing

\[
\alpha_m=\Lambda(m)/\log x
\]

is legitimate (or divide by `2log x` for a trivial uniform bound); the three `H` factors are then exactly the three smooth displayed slots after partition of unity.  Restoring the logarithm and summing the partitions costs only fixed powers of `log x`.

### Scope boundary

The theorem just described estimates the **bare centered AP kernel**.  It does not permit an extra arbitrary coupled coefficient `mu(N-mn_1n_2n_3)`.  This is the precise reason the standalone short-`Lambda` theorem interface does not, by itself, estimate Route006's actual reflected-weight discrepancy.

---

## 4. Explicit long-`Lambda` survivor and exhaustive finite loopholes

Take the center

\[
(a,b_1,b_2,b_3)=(0.18,0.18,0.32,0.32).
\]

All nontrivial oriented subproduct exponents are

\[
\boxed{0.18,\ 0.32,\ 0.36,\ 0.50.}
\]

A small relative-open simplex neighborhood preserves fixed gaps from every strict boundary below.

### `Triple`

Separated balanced modulus factors give the best arbitrary residual ceiling `1/8`, before the mandatory logarithmic shrink.  The `Lambda` exponent is `0.18`; adding an `H` factor only makes it larger.  The `Lambda` coefficient may not be put into a smooth displayed slot.

### DoubleDivisor

Over-generously allow **any** two factors as the displayed unit variables.  The smallest possible residual comes from displaying the two `0.32` factors and equals `0.36`.  Root-scale DoubleDivisor requires residual exponent `<1/4` with source slack.  Hence every pairing fails.

### Lichtman MainProp

For two balanced prime modulus factors, G58's source-level six-assignment audit leaves only the zero-slack windows

\[
(0,1/32)\cup(1/4,9/32).
\]

None of `0.18,0.32,0.36,0.50` lies in those windows.  This test already grants every subproduct as a legal coefficient, so analytic coefficient restrictions cannot create a hidden escape.

### Fundamental / Type I

No individual displayed `H` factor is longer than `x^{0.325}`, far below a root modulus.  Grouped products are not the single unweighted rough variable in Lichtman's Fundamental lemma.

### `ExtendedTypeII`

At zero slack its modulus conditions include

\[
u_2<1/16,
\qquad
\max(1/10-u_2,u_2)<u_3<1/10-3u_2/5.
\]

The two balanced prime factors contribute indivisible exponents `1/4`.  If one enters `Q2`, the first inequality fails.  If `Q2=1`, the second interval is the empty strict interval `1/10<u_3<1/10`.  All nine assignments fail in `long_lambda_survivor_audit.py`.

### Adjacent Maynard Type-II / Zhang mechanisms

The balanced modulus itself is the obstruction: `MainProp` needs a modulus factor on the `x^{1/10}` scale, `SecondProp` needs a genuine small third factor, and the separated Zhang inequality gives `x^{19/4}` on the left of an `x^{4-o(1)}` bound.  These failures occur before the long-`Lambda` coefficient is exploited.

### Route033 / all-gap

If an `H` slot has an eligible medium prime, G55/G56's repaired Bettin--Chandee cell can remove that sector.  The simultaneous all-gap sector remains, and G58's four-factor independent gap estimate is only `O(x/log^{8/5}x)` after the two explicit logs, short of the local `o(x/log^2x)` target.

Hence the long-`Lambda` box is a real relative-open theorem-interface survivor.

---

## 5. Iwaniec crop audit, including the Lambda-weight question

Iwaniec Theorem 2 gives a true-order prime-modulus large sieve below endpoint, with `D=Q/sqrt N`; its logarithmic saving degenerates as `N` approaches `Q^2`.  Theorem 4 reaches `N=Q^2`, but only after multiplying the coefficient by

\[
w_N(n)=1-\frac{\log n}{\log N}.
\]

If an uncropped pair coefficient `c_n` lives a fixed multiplicative distance below `N`, then `w_N(n)=Theta(1/log Q)`.  To make Theorem 4 estimate `c_n`, set `a_n=c_n/w_N(n)`, and its quadratic norm becomes `Theta(log^2Q) sum|c_n|^2`.  Thus

\[
\frac{Q^2}{\log Q}
\quad\leadsto\quad
Q^2\log Q
\]

for the uncropped endpoint sequence.

A `Lambda` factor does not help.  Its `log` size is already inside `c_n` and appears on both sides of the homogeneous inequality.  Partial summation may rearrange a logarithmic weight but cannot synthesize `w_N(n)`, which is a vanishing function of the **total pair product**.

For an off-center pair split, the short side can indeed sit a fixed power below `P^2` and use the endpoint theorem with crop bounded away from zero, gaining `1/log P`.  But the complementary side is a fixed power longer than `P^2`; when the theorem parameter is enlarged to match that longer length, this side is at its own cropped endpoint and loses the inverse logarithm.  The direct Cauchy/tensor product therefore returns only the generic scale, with no net logarithmic gain.

This verifies Route043 as a black-box no-go.  It does not exclude a new specialized bilinear theorem using Iwaniec's underlying ideas before Cauchy.

---

## 6. Sign audit

Write

\[
Q=\Lambda*H^3\ge0,\qquad G=-Q\le0.
\]

Pointwise sign does not survive centered AP subtraction:

\[
\Delta_G(a;q)=-\Delta_Q(a;q),
\]

and `Delta_Q` has no fixed sign.  The task probe finds both signs already at `q=3`, `n<=250`.  Route006 then weights the discrepancy by `mu(k)`.

Consequently the exact negative stable tail cannot be inserted as a one-sided numerical improvement into the Route010/014 counterexample margins.  Those routes concern the **full** signed block.  Pointwise Bonferroni inequalities before centering remain valid, but exploiting them would require a different one-sided proof architecture that tracks all main terms and remainders together.

---

## 7. Primary-source disposition

- Maynard `prpstn:Triple`, exact residual range and zero-delta legality: **verified from `Uniform.tex`**.
- Maynard `lmm:ExtendedTypeII`, exact modulus-scale obstruction: **verified from `Uniform.tex`**.
- Lichtman DoubleDivisor/Fundamental/MainProp interfaces used for the survivor: **checked from `primesAPGold2.tex` and against G58/G61's source audits**.
- Iwaniec Theorems 2/4 and endpoint crop: **verified from the 2022 publisher PDF**.
- Route044's old “no root-minus-log tau4 BV” claim: **not used; the file itself now withdraws it**.

Reproducibility files are `stable_tail_probe.py/.txt` and `long_lambda_survivor_audit.py/.txt`, all under `outputs/G63`.

## Final classification

| Claim | G63 verdict |
|---|---|
| `sum_{s>=4}(-1)^{s-1}F_s=-Lambda*H^3` | **verified exact** |
| finite Bonferroni identity | **verified exact** |
| stable tail vanishes on every proper prime power | **refuted** (`p^e`, `e>=4` survives) |
| total-product Route006 weights break the algebraic identity | **no**, if cross-`s` recombination is done first |
| independently localized `s`-layer cells collapse cellwise to localized `Lambda*H^3` | **refuted** |
| prelocalized HB `log` slot is a localized `Lambda` slot | **refuted** |
| `Triple` requires positive `delta` | **refuted**; zero is allowed for the proposition |
| bare AP short-`Lambda` cell below `x^(1/8)/log^C` | **verified at balanced root** |
| `Triple` alone deletes the actual reflected Route006 stable-tail term | **refuted as a direct transfer** |
| `ExtendedTypeII` handles balanced-semiprime long `Lambda` | **refuted** |
| Iwaniec crop is cancelled by the natural `Lambda` log / partial summation | **refuted** |
| direct Iwaniec tensor yields missing log | **refuted** |
| relative-open long-`Lambda` survivor near `.18,.18,.32,.32` | **verified for the bare post-compression AP theorem interface** |
| pointwise tail negativity transports to Route010/014 centered margin | **refuted** |
| Goldbach conjecture | **open** |
