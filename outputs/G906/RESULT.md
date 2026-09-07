# G906 RESULT — fixed target a=1.70: exact coefficient deficit and the minimal successor theorem

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`.
Status: **proved obstruction + exact successor inequality; current sources do not prove the required new main-order correction. Goldbach remains OPEN.**

## 1. Executive verdict

Fix

\[
a=1.70=\frac{17}{10},\qquad
\tau=\frac{a-1}{a}=\frac7{17}.
\]

The strongest frozen repaired Bado architecture available to this task is G856, based on the hostile-certified transfer G851. Its improved one-Buchstab correction is source-legal only for

\[
\rho>\frac{21}{50},\qquad L=1-\rho<\frac{29}{50},
\]

while its ordinary baseline `4/L` transfer is available already for

\[
\rho>\frac{103}{256}.
\]

Since

\[
\frac7{17}>\frac{103}{256},
\]

the baseline architecture covers the whole `a=1.70` interval, but the repaired correction misses the narrow collar

\[
\boxed{
\frac7{17}\le \rho\le\frac{21}{50}
}
\qquad\Longleftrightarrow\qquad
\boxed{
\frac{29}{50}\le L\le\frac{10}{17}.
}
\]

The main conclusion is stronger than merely identifying this support gap.

1. The source-legal hybrid coefficient — improved G856 correction on `rho>21/50`, ordinary baseline on the collar — is diagnostically
   \[
   K_{\rm hyb}(1.70)\approx 2.4546768171.
   \]
   Against Runbo Li's published lower coefficient `1.9728`, the missing coefficient is therefore
   \[
   \boxed{\delta_{70}\approx0.4818768171.}
   \]

2. Formally extending the **same** G856 correction across the entire collar would save only
   \[
   \approx0.0015737547,
   \]
   leaving a deficit near `0.48030306`. Thus merely repairing the endpoint support of the old correction cannot approach `a=1.70`.

3. More decisively, even an impossible best-case theorem that deleted the **entire baseline contribution of the collar** could save at most
   \[
   \boxed{
   C_{\rm collar}
   =4\left(\log\frac{210}{203}+\frac{50}{29}-\frac{17}{10}\right)
   \approx0.23215793084.
   }
   \]
   Hence a collar-only improvement is mathematically incapable of filling the `0.4818768` gap. Even after perfect collar deletion one still needs about
   \[
   \boxed{0.2497188863}
   \]
   of new main-order saving from the already source-legal outer band `rho>21/50`.

4. Opening Buchstab one more time does not automatically produce such a saving. The exact second opening has the opposite sign:
   \[
   -S(\mathcal A_\ell,\ell)
   =-S(\mathcal A_\ell,Y)
   +\sum_{Y\le p<\ell}S(\mathcal A_{\ell p},p).
   \]
   The newly exposed second layer is **positive**. Therefore a second lower-sieve estimate cannot simply be subtracted again. A genuine improvement must use a new switching/recombination/double-sieve anatomy that creates a new physical negative branch before positivity, or an equivalent theorem that directly lowers the local upper coefficient without resurrecting erased signs.

The sharp successor target is consequently an **integrated new local saving theorem**, not a slightly longer distribution range.

---

## 2. Frozen inputs and evidence status

### 2.1 G856 — repaired bad-semiprime coefficient

Frozen `outputs/G856/RESULT.md`, independently re-read here, SHA-256

`a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.

G856 gives

\[
\tau(a)=\frac{a-1}{a},\qquad L=1-\rho,
\]

and the local correction

\[
\Delta(L)=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds,
\tag{2.1}
\]

with

\[
\sigma(L)=\max\left\{\frac19,2L-1\right\},
\]

\[
\vartheta(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\},
\]

and, on the relevant range,

\[
h(u)=
\begin{cases}
0,&u\le2,\\
\dfrac{\log(u-1)}u,&2<u\le4.
\end{cases}
\]

The global repaired coefficient on its legal support is

\[
K(a)=\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho,
\tag{2.2}
\]

while the uncorrected coefficient is

\[
K_0(a)=4\bigl(2-a-\log(a-1)\bigr).
\tag{2.3}
\]

G856 also records that the ordinary baseline `4/L` transfer is valid for `rho>103/256`, whereas the hostile-certified repaired correction is valid for `rho>21/50`.

### 2.2 G851 — source-legal repaired transfer

Frozen `outputs/G851/RESULT.md`, SHA-256

`3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`.

The repaired transfer is valid, on compact endpoint margins, for

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\left\{\frac19,1-2\rho\right\}<s<\frac{19}{96},
\]

with total lower-sieve modulus exponent

\[
\vartheta(s)=\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\]

Its proof preserves `(ell d,N)=1`, the outer Buchstab minus sign, the signed lower-sieve coefficients, and all Heath--Brown/Mobius signs until the discrepancy norm is taken. No sign is reused after that norm.

### 2.3 Runbo Li lower constant

The primary published text was directly re-read at

`outputs/G806/sources/li_2026_published.txt`, SHA-256

`0fade8073277a75622d8cbd0de86fe027e3c2c20d0b464b194c2eace2738776c`.

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78), 1--2 (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`, Theorem 1.1, states

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}
\]

for sufficiently large even `N` in the paper's notation.

G906 invokes no new external analytic theorem positively beyond the frozen repaired interfaces above. Current-source comparisons recorded elsewhere in the project were inspected only to test whether an already-audited theorem supplied the missing second negative layer; none did. No provisional sibling result is promoted to a theorem here.

---

## 3. Exact a=1.70 geometry

At `a=17/10`,

\[
\tau=\frac7{17}=0.4117647\ldots,
\qquad
L_{\max}=1-\tau=\frac{10}{17}=0.5882352\ldots.
\]

The ordinary baseline wall is

\[
\frac{103}{256}=0.40234375<\frac7{17},
\]

so the baseline local coefficient is legal throughout the target interval.

The repaired G851 wall is

\[
\rho>\frac{21}{50}=0.42,
\]

so the uncovered correction collar has exact width

\[
\frac{21}{50}-\frac7{17}=\frac7{850}.
\tag{3.1}
\]

In `L=1-rho` variables this is

\[
\frac{29}{50}\le L\le\frac{10}{17}.
\tag{3.2}
\]

The baseline coefficient is exactly

\[
\boxed{
K_0\left(\frac{17}{10}\right)
=4\left(\frac3{10}-\log\frac7{10}\right).
}
\tag{3.3}
\]

Numerically this is

\[
K_0(1.70)\approx2.62669977575493.
\]

---

## 4. The source-legal hybrid coefficient

Define the correction mass actually available from the frozen repaired transfer by

\[
E_R
:=\int_{1/2}^{29/50}
\frac{\Delta(L)}{L(1-L)}\,dL.
\tag{4.1}
\]

This uses the improved local coefficient only where G851/G856 prove it. On the collar `(29/50,10/17]`, retain the ordinary baseline coefficient.

Thus the legal hybrid upper coefficient is

\[
\boxed{
K_{\rm hyb}
=4\left(\frac3{10}-\log\frac7{10}\right)-E_R.
}
\tag{4.2}
\]

Runbo Li closes the desired `(1+1.70)` implication only if this upper coefficient is strictly below `1.9728` after all `o(1)` terms are made small. The exact missing saving is therefore

\[
\boxed{
\delta_{70}
:=4\left(\frac3{10}-\log\frac7{10}\right)
-\frac{1233}{625}
-E_R.
}
\tag{4.3}
\]

Here `1233/625=1.9728` exactly.

The finite diagnostic `coefficient_diagnostic.py` evaluates (2.1) and (4.1) by composite Simpson quadrature at two resolutions. It is explicitly **diagnostic, not interval proof**. At resolution 800 it gives

\[
E_R\approx0.172022958618641,
\]

\[
K_{\rm hyb}\approx2.454676817136288,
\]

and

\[
\boxed{
\delta_{70}\approx0.481876817136288.
}
\tag{4.4}
\]

The resolution-400/800 difference in `delta70` is about `2.23e-8`.

This numerical value is used only to size the successor theorem. The exact criterion is (4.3).

---

## 5. Why extending the existing support is negligible

For comparison only, formally pretend that the same formula (2.1) were legal all the way to `L=10/17`. Define

\[
E_{\rm collar}^{\rm formal}
:=\int_{29/50}^{10/17}
\frac{\Delta(L)}{L(1-L)}\,dL.
\tag{5.1}
\]

The finite diagnostic gives

\[
E_{\rm collar}^{\rm formal}\approx0.001573754657553.
\tag{5.2}
\]

So even a perfect **support repair for the existing G856 formula** would leave

\[
K_0-E_R-E_{\rm collar}^{\rm formal}-1.9728
\approx0.48030306248.
\tag{5.3}
\]

Therefore the `rho=21/50` endpoint is not the numerical `a=1.70` obstruction. The required advance is a new main-order correction.

---

## 6. Exact collar-only no-go

This section is an exact algebraic obstruction, independent of the quadrature used in Section 4 except when a decimal residual is quoted.

The baseline contribution of an `L` interval is

\[
\int \frac{4/L}{L(1-L)}\,dL
=4\int\frac{dL}{L^2(1-L)}.
\]

Hence the **entire** baseline mass of the low-`rho` collar is

\[
C_{\rm collar}
=4\int_{29/50}^{10/17}\frac{dL}{L^2(1-L)}.
\tag{6.1}
\]

Using

\[
\frac1{L^2(1-L)}=\frac1L+\frac1{L^2}+\frac1{1-L},
\]

one gets the exact value

\[
\boxed{
C_{\rm collar}
=4\left(
\log\frac{210}{203}
+\frac{50}{29}
-\frac{17}{10}
\right).
}
\tag{6.2}
\]

Numerically,

\[
C_{\rm collar}\approx0.23215793084065606.
\tag{6.3}
\]

Now consider any valid refinement that changes **only** the collar contribution while leaving the outer-band coefficient unchanged. The collar represents a nonnegative physical subcount. Even the ideal outcome “prove that the entire collar contributes zero” can reduce the upper coefficient by no more than its whole baseline mass (6.2). Therefore a collar-only method can save at most `C_collar`.

But the present hybrid deficit is about `0.4818768171`, strictly more than twice the formal same-Delta collar gain and substantially larger than the whole collar itself. Consequently:

\[
\boxed{
\text{No collar-only support/distribution theorem can prove the }a=1.70\text{ target.}
}
\tag{6.4}
\]

After ideal complete collar deletion, the remaining required saving is diagnostically

\[
\delta_{70}-C_{\rm collar}
\approx0.24971888630.
\tag{6.5}
\]

Thus every successful architecture must obtain a substantial new main-order saving from `rho>21/50` as well.

The natural outer-band weight mass is

\[
W_{\rm out}
=\int_{1/2}^{29/50}\frac{dL}{L(1-L)}
=\log\frac{29}{21}
\approx0.3227733923.
\tag{6.6}
\]

So even granting perfect collar deletion, a new correction supported only on the outer band would need weighted-average local size about

\[
\frac{0.2497188863}{\log(29/21)}\approx0.77366627.
\tag{6.7}
\]

This is a useful scale target for future double-sieve designs.

---

## 7. Why “one more Buchstab layer” has the wrong sign

The repaired first-layer identity is physically

\[
S_\rho(N^{1/2})
=S_\rho(N^\sigma)
-\sum_{N^\sigma\le\ell<N^{1/2}\atop \ell\nmid N}
S_{\rho,\ell}(\ell).
\tag{7.1}
\]

Every representation removed between the two cutoffs is assigned to its unique first eligible prime `ell`, so this is a one-count identity. The initial term carries `+`; each first exposed layer carries `-`.

For a frozen cutoff `Y<ell`, Buchstab gives

\[
S_{\rho,\ell}(Y)-S_{\rho,\ell}(\ell)
=\sum_{Y\le p<\ell}S_{\rho,\ell p}(p)\ge0.
\tag{7.2}
\]

Therefore

\[
\boxed{
-S_{\rho,\ell}(\ell)
=-S_{\rho,\ell}(Y)
+\sum_{Y\le p<\ell}S_{\rho,\ell p}(p).
}
\tag{7.3}
\]

The second exposed physical layer is **positive**. This has two consequences.

1. A lower bound for the second layer has the wrong direction for improving an upper bound.
2. One cannot reuse an internal Mobius/Heath--Brown sign after the discrepancy has passed through an absolute norm to turn this positive layer into a negative main term.

Hence the desired second main-order correction cannot be obtained by mechanically iterating the existing one-layer proof. A successful proof needs a switching/recombination inequality, a double-sieve relation, or another exact anatomy in which a new nonnegative physical branch is created with a global minus sign **before** positivity/norms erase the relevant sign information.

This is the precise sign barrier behind the failure of a naive “second Buchstab correction.”

---

## 8. The minimal sufficient successor theorem

The task asks for the minimal extra distribution/switching/anatomy theorem sufficient for `a=1.70`. It can be stated exactly at coefficient level while retaining the physical sign chronology.

### Successor theorem G906-S

For every fixed compact subrange of

\[
\frac7{17}<\rho<\frac12,
\qquad L=1-\rho,
\]

construct, before any positivity step that erases arithmetic signs, an exact one-count switching/anatomy decomposition of the local bad-semiprime block whose final upper bound has the form

\[
\boxed{
\mathcal B_\rho(N)
\le
\left(
\frac4L
-\mathbf 1_{L<29/50}\Delta(L)
-\Gamma(L)
+o(1)
\right)\mathcal M_\rho(N),
}
\tag{8.1}
\]

where

- `\mathcal B_rho(N)` is the physical canonically oriented bad-semiprime block;
- `\mathcal M_rho(N)` is exactly the same local main-term normalization used in G856;
- `\Gamma(L)>=0` comes from a new physical branch with a legal global minus sign, or from an equivalent source-legal switching inequality;
- every physical representation is counted at most once in the relevant branch decomposition;
- `(modulus,N)=1` restrictions are carried physically rather than inserted after the fact;
- all Mobius/kappa/root-number/Heath--Brown signs remain live until the exact theorem that uses them, and no sign is reconstructed after an absolute-value norm;
- target averaging is not used unless a theorem explicitly transfers it back to this fixed adversarial `N`.

The **only numerical condition** required is

\[
\boxed{
\int_{1/2}^{10/17}
\frac{\Gamma(L)}{L(1-L)}\,dL
>\delta_{70},
}
\tag{8.2}
\]

with exact `delta70` given by (4.3).

Then the resulting bad-semiprime coefficient is strictly below `1.9728`, and the standard G856/Li comparison yields the desired fixed-`N` restricted `(1+1.70)` conclusion for all sufficiently large even `N`.

This theorem is **minimal in coefficient budget**: equality in (8.2) is the scalar crossing, while any smaller aggregate saving cannot beat the published lower constant within the frozen lower interface.

### Necessary outer-band content

Because a valid collar contribution cannot be improved below zero, any such theorem must in particular satisfy the budget inequality

\[
\int_{1/2}^{29/50}
\frac{\Gamma_{\rm out}(L)}{L(1-L)}\,dL
>
\delta_{70}-C_{\rm collar}
\tag{8.3}
\]

unless the architecture also changes some other already-counted main term. Numerically the right side is about `0.2497188863`.

Thus an endpoint-only successor theorem is excluded before any delicate source audit is attempted.

---

## 9. Can current sources prove G906-S?

### What current repaired inputs do prove

G851/Lichtman/Maynard machinery proves the existing first-layer lower-sieve improvement and hence `Delta(L)` on the repaired range. It is strong enough to enlarge the lower-sieve level inside that branch while maintaining fixed-target legality and all sign/coprimality conditions.

### What it does not prove

The current frozen theorem interfaces do **not** provide a second physical negative branch of size (8.2). Their discrepancy estimates are invoked after an exact decomposition and ultimately behind absolute-value norms. They may validate a lower or upper sieve row whose physical sign was already fixed, but they cannot create a new negative main term after the sign has been erased.

The naive second Buchstab opening gives (7.3), with a positive second layer. Therefore the existing G851 distribution theorem, even if applied again to that layer, has no sign-legal route to a second subtraction.

Project-audited 2025--2026 Kloosterman/large-modulus inputs were also compared as possible replacements. They may offer substantial oscillatory power in their own kernels, but no already-audited theorem directly supplies the fixed-`N`, one-count switching identity plus a new negative physical branch required by (8.1). G906 does not promote any such near-match.

Hence:

\[
\boxed{
\text{G906-S is OPEN with the currently audited sources.}
}
\tag{9.1}
\]

The obstruction is now quantitative rather than qualitative: a future theorem must deliver aggregate net saving `>delta70`, and at least about `0.2497` of that budget must come from outside the low-`rho` collar even under perfect collar treatment.

---

## 10. Finite diagnostics

Files:

- `outputs/G906/coefficient_diagnostic.py`
- `outputs/G906/coefficient_diagnostic.txt`

The script uses only the explicit G856 coefficient formulas and standard-library floating arithmetic. It evaluates resolutions 400 and 800 and prints their difference.

Resolution 800 output includes:

- `K0 = 2.626699775754930`;
- legal correction `E_R = 0.172022958618641`;
- legal hybrid `K_hyb = 2.454676817136288`;
- deficit `0.481876817136288`;
- formal old-formula collar saving `0.001573754657553`;
- exact-formula collar baseline mass evaluated as `0.23215793084065606`;
- remaining deficit after perfect collar deletion `0.24971888629563233`;
- outer-band weighted-average target after perfect collar deletion `0.7736662695297963`.

These decimals are `finite diagnostic` evidence. Equations (3.3), (4.1)--(4.3), (6.1)--(6.2), (7.1)--(7.3), and the successor criterion (8.2) are the exact mathematical statements.

---

## 11. Final classification

| Claim | Status |
|---|---|
| baseline architecture covers all `a=1.70` blocks | **proved from frozen G856 interface** |
| repaired first correction covers collar | **NO; support stops at `rho>21/50`** |
| same-Delta collar extension could plausibly close `a=1.70` | **refuted numerically by large margin** |
| any collar-only theorem can close `a=1.70` | **refuted exactly by collar mass ceiling** |
| naive second Buchstab opening gives another negative layer | **refuted exactly; second layer has `+` sign** |
| current audited sources prove the needed new second correction | **NO / open** |
| exact minimal coefficient budget for a successor theorem | **proved: (8.2)** |
| substantial outer-band improvement is necessary | **proved modulo exact `delta70`; numerical size diagnosed by (6.5)** |
| Goldbach conjecture proved | **NO — OPEN** |

### Bottom line

For `a=1.70`, the bottleneck is no longer the `21/50` support wall. The collar is too small even if deleted completely. The next genuinely relevant theorem must be a **main-order, sign-legal double-sieve/switching/anatomy improvement on the already legal outer band**, with net integrated local coefficient saving exceeding (8.2). Current repaired distribution inputs do not provide that second negative row.
