# Parent Route 048 — Motohashi controls the low-d error, not the low-d main term

Date: 2026-08-29

Status: **[exact correction to Route047; stable tail reduced to a centered prime--triple-divisor problem, not to the raw correlation alone]**.

## 1. The error in Route047

Route047 correctly withdrew Route044 and correctly fixed the sign of the stable-tail contribution.  However, its Section 4/5 then made a second mistake: property (C) controls the **progression discrepancy**, not the progression main term.  Hence the low-divisor term cannot simply be declared `O_A(N/log^A N)`.

A decisive sanity check is the full prime weight itself.  For `f=Lambda`, the exact hyperbola decomposition has
\[
S_1[\Lambda]+S_2[\Lambda]=(\Lambda*\Lambda)(N),
\]
while Route006 proves
\[
S_1[\Lambda]=\mathfrak S(N)N+O_A(N/log^A N).
\]
Complementing the high divisors gives
\[
S_2[\Lambda]=(\Lambda*\Lambda)(N)+L_{\le\alpha}[\Lambda],
\]
so necessarily
\[
\boxed{
L_{\le\alpha}[\Lambda]
=-\mathfrak S(N)N+O_A(N/log^A N),
}
\]
not a small quantity.  Thus any argument claiming the full low-d complement term is negligible is false even in the basic test case.

## 2. What Motohashi really gives

For an arithmetic weight `f` satisfying Motohashi (C), expand the reflected squarefree factor
\[
\mu^2(N-n)=\sum_{b^2\mid N-n}\mu(b)
\]
and truncate `b` polylogarithmically.  Then the low-d term is a linear combination of AP sums of `f(n)` modulo `[d,b^2]`, all inside the root-minus-log range after choosing the hyperbola slack `L` sufficiently large.  Property (C) therefore replaces each AP sum by its exact coprime progression **main term**, with a total arbitrary-log-saving error.  The large-b tail is handled by the usual square-divisor/divisor-bounded argument.

Schematically,
\[
L_{\le\alpha}[f]
=\mathcal M_{\le\alpha}[f;N]
+O_A(N(\log N)^{-A}),
\tag{1}
\]
where `M_{<=alpha}` is an explicit weighted sum of the Motohashi coprime means.  In general it has main-order size and must be retained.

## 3. Stable pure tail

Let
\[
Q=\Lambda*H^{*3}\ge0,
\qquad G=-Q.
\]
The exact sign computation from Route047 remains correct:
\[
S_{2,\mathrm{st}}
=-\sum_{p<N}(\log p)Q(N-p)
-L_{\le\alpha}[Q].
\]
Using (1), the sourced conclusion is only
\[
\boxed{
S_{2,\mathrm{st}}
=-\sum_{p<N}(\log p)Q(N-p)
-\mathcal M_{\le\alpha}[Q;N]
+O_A(N(\log N)^{-A}).
}
\tag{2}
\]
The first two terms are both generally large.  The remaining analytic problem is their **centered difference**: a fixed-reflection prime--triple-divisor correlation versus the local AP main forced by the squarefree/hyperbola operator.

This is the correct higher-Titchmarsh-style interface.  It is much weaker than demanding the raw correlation itself be small, but it is not supplied by Motohashi BV, since property (C) averages the divisor/progression variable rather than the reflected prime target.

## 4. Consequence for Route041/F4

The same correction applies to the F4 complement.  Motohashi removes Route044's claimed *distribution-error* obstruction for the low-d F4 progression, but its main term remains.  Therefore Route041 should be read as a centered higher-Titchmarsh reduction after evaluating the low-d AP main, not as `prime-shifted F4 + negligible low-d`.

## 5. Status

- Route044 negative theorem claim: withdrawn.
- Route047 sign computation: retained.
- Route047 claim `low-d = O_A(N/log^A N)`: withdrawn.
- Correct statement: `low-d = explicit Motohashi main + O_A(N/log^A N)`.
- Stable-tail residual problem: centered prime--triple-divisor / local-main discrepancy.

No Goldbach conclusion follows.
