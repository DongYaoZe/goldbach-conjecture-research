# Parent Route 042 — F4 one-sided bridge obstruction and the stable pure tail

Date: 2026-08-29

Status: **[exact algebraic lemma; blocks a naive F4-only use of the Route010/014 margin]**.

## 1. Effective-factor functions

For `s>=1`, define
\[
F_s(n):=\sum_{b_1\cdots b_s=n\atop b_i>1}\log b_1.
\]
Route040 gives, in the pure `m_i=1` Heath--Brown sector after exact cross-`j` compression,
\[
\Lambda(n)=\sum_{s\ge1}(-1)^{s-1}F_s(n).
\tag{1}
\]
For fixed `s`, inclusion--exclusion gives the exact divisor-function form
\[
\boxed{
F_s(n)=\frac{\log n}{s}\sum_{j=1}^{s}(-1)^{s-j}\binom{s}{j}\tau_j(n),\qquad n>1.
}
\tag{2}
\]
In particular
\[
F_4(n)=\log n\left(\frac14\tau_4(n)-\tau_3(n)+\frac32\tau_2(n)-1\right).
\tag{3}
\]

## 2. The whole stable tail is much simpler than F4 alone

Using (1) and the explicit formulas for `F_1,F_2,F_3`,
\[
F_1=\log n,\qquad
F_2=\log n\left(\frac12\tau_2-1\right),
\]
\[
F_3=\log n\left(\frac13\tau_3-\tau_2+1\right),
\]
one obtains the exact identity
\[
\boxed{
\sum_{s\ge4}(-1)^{s-1}F_s(n)
=
\Lambda(n)+\log n\left(\frac32\tau_2(n)-\frac13\tau_3(n)-3\right).
}
\tag{4}
\]
Thus the `tau_4` term visible in `F_4` is not an invariant obstruction of the completed pure tail: it is cancelled exactly by higher effective-factor layers.

## 3. Consequence for Route010/014 constants

Route010/014 constrain the **full** Route006 signed discrepancy.  They do not assign a separate budget to `F_4`.  Since (4) shows that `F_4` can exchange mass with `F_5,F_6,...` at the same reflected integer, the implication
\[
\text{full block negative margin}\Longrightarrow
\text{an F4-only discrepancy exceeds a fixed transported constant}
\]
is invalid without an additional theorem controlling the higher pure tail in the same localization.

Therefore the sharp Route010 dyadic constant
\[
2e^\gamma\log2=2.4690906498\ldots
\]
may **not** be compared directly with an F4-only upper-sieve/discrepancy constant.

This does not weaken G62's safe sufficient input
\[
\sum_{p\sim P}\sum_{r\sim R}|\omega_{p,r}|\,|\Delta(F_{4,\alpha};x,pr,a_N)|
=o(x/\log^2x),
\]
which remains a valid way to delete F4 separately.  It only says that a weaker one-sided F4 criterion requires a new exact bridge controlling the other effective-factor layers and their signs.

## 4. Research implication

The higher-Titchmarsh `tau_4` problem in Route041 is therefore a **decomposition-stable theorem-interface bottleneck only if F4 is estimated separately**.  A potentially weaker route must keep a larger pure effective-factor combination intact.  But summing all `s>=4` via (4) reintroduces `Lambda`, so an unrestricted use of (4) is circular.  The useful object, if one exists, must be an intermediate stable combination restricted by additional complement/modulus structure before it collapses all the way back to the original prime sequence.

No Goldbach conclusion follows from this lemma.
