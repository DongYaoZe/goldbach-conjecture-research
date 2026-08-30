# Parent Route 086 — symmetric two-Möbius additive-product coordinate for the coupled minor

Date: 2026-08-29

Status: **exact algebraic coordinate / theorem-interface candidate; no analytic closure. Requires independent hostile audits G161/G162.**

## 1. Exact coefficient factorization

Let
\[
\mathfrak S=\mathfrak S(N),
\qquad
G_N(1)=\mathfrak S,
\qquad
G_N(d)=\log d\quad(d>1).
\]
For the arithmetic logarithm `L(d)=log d` with `L(1)=0`, the standard identity
\[
\Lambda=\mu*L
\]
is coefficientwise exact. Hence
\[
\boxed{\Lambda+\mathfrak S\mu=\mu*G_N.}
\tag{1.1}
\]
Indeed the extra `d=1` atom of `G_N` contributes exactly `mathfrak S mu`.

Therefore the full fixed-target coupled convolution appearing after Route085 has the exact pre-localization form
\[
\begin{aligned}
T_N
&:=r_\Lambda(N)+\mathfrak S C_\mu(N)\\
&=\sum_{m<N}\Lambda(N-m)(\Lambda(m)+\mathfrak S\mu(m))\\
&=\boxed{
\sum_{ab+cd=N}\mu(a)\mu(c)\,\log b\,G_N(d).
}
\tag{1.2}
\end{aligned}
\]
All variables are positive integers; terms with `b=1` vanish, while `d=1` is precisely the centered Möbius boundary. Proper-prime-power and primitive/nonprimitive Route006 bookkeeping is separate from this exact von-Mangoldt convolution identity.

By Route085/G151,
\[
T_N=\mathfrak S N+\mathcal R_{\rm cent,\mathfrak m}(N)+O_A(N/\log^A N),
\tag{1.3}
\]
so the theorem-facing problem is to understand the minor/main-subtracted part of (1.2), not to re-prove its major.

## 2. Why this coordinate may be useful

Route070's prime-divisor peel produces `ab+pcd=N` but retains a quotient-prime factor `d`; this mismatches many AP/shifted-convolution theorems. Equation (1.2) instead fully Möbius-inverts both von Mangoldt factors before any Cauchy:

- two signed variables `a,c` carry Möbius coefficients;
- `b` and `d` carry dense nonnegative logarithmic weights (plus the single `d=1` atom);
- the additive relation is the symmetric product equation `ab+cd=N`;
- there is no residual condition that a quotient must itself be prime.

This makes ABL/DFI/Topaçoğulları/Pitt-style shifted-convolution machinery a more natural theorem-interface candidate than in Route070.

## 3. Immediate no-free-lunch warning

If the `a,b` convolution is recombined, it is exactly `Lambda`; if the `c,d` convolution is recombined, it is exactly `Lambda+S mu`. Thus (1.2) is globally equivalent to the Route085 coupled minor and hence cannot itself be counted as progress.

Likewise, same-frequency factor representations are not independent random signs. Any claimed gain must arise from an analytic theorem applied **before** recombination/Cauchy, while preserving enough cross-box cancellation to sum back to (1.2).

The test is therefore not whether one fixed factor box is estimable, but whether all unresolved boxes can be covered with summable error and with their explicit major/diagonal terms recombined to the already-known global main `S(N)N`.

## 4. Primary theorem interfaces to audit

The most relevant existing statements include:

1. Assing–Blomer–Li shifted convolution results. Their Theorem `thm1` treats a ternary divisor-type product against a Hecke coefficient, not arbitrary two-sided Möbius coefficients. Their later bilinear lemmas allow arbitrary bounded sequences in some slots but after Cauchy/spectral transformations; exact applicability to (1.2) must be checked rather than inferred.
2. Topaçoğulları generalized divisor shifted-convolution theorems: determine whether the Möbius coefficients can occupy arbitrary coefficient slots or whether the divisor structure is essential.
3. Deshouillers–Iwaniec / Bettin–Chandee reciprocal-phase estimates after dispersion: check whether applying the first Cauchy squares away either Möbius sign and merely recreates Route070's obstruction.
4. Maynard/Wright product-AP theorems: the quotient-prime mismatch is gone, but the modulus/residue/weight structure must be rebuilt from (1.2) before claiming a match.

## 5. Required classification

A useful positive result must specify a nontrivial exponent region of localized `A,B,C,D` with `AB+CD~N` where the complete main-subtracted signed block is `o(N/log N)` (or stronger), including all coefficient norms and aggregation losses.

A useful negative result should identify the smallest robust exponent/support box that survives every currently published theorem even in the symmetric coordinate, and state the weakest genuinely new shifted-convolution theorem needed there.

Do not use sectorwise major deletion: Route076/G138 proves individual boxes can have genuine `N/log N`-scale mains. Major terms must be recombined as required by Route083/085.

Goldbach remains open.
