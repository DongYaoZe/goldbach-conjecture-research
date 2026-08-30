# Parent Route202 — main-thread Vaughan cutoff conservation / no-free-lunch lemma

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED ALGEBRAIC NO-FREE-LUNCH LEMMA (G466 blind PASS). Goldbach OPEN.**

Consider the literal two-parameter Vaughan identity on one dyadic prime scale \(n\asymp P\):
\[
\Lambda
=\mu_{\le U}*\log
-\Lambda_{\le V}*\mu_{\le U}*1
+1*\mu_{>U}*\Lambda_{>V}
+\Lambda_{\le V}.
\]
Assume fixed-power margins with \(V=o(P)\) and \(UV>2P\) on the chosen dyadic block. Then the third term is empty and the last has no support, so
\[
\Lambda=\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V}*1
=\mu_{\le U}*\Lambda_{>V}*1.
\tag{202.1}
\]
Now write one surviving term as \(n=d\ell k\) with \(\ell>V\), and set \(r=n/\ell=dk\). Since \(n\le2P\),
\[
r<2P/V<U.
\]
Therefore the cutoff on the Möbius divisor is no cutoff at all on \(r\):
\[
\sum_{d\mid r,\ d\le U}\mu(d)=\sum_{d\mid r}\mu(d)=1_{r=1}.
\]
Consequently (202.1) collapses exactly to
\[
\sum_{\ell\mid n,\ell>V}\Lambda(\ell)1_{n/\ell=1}=\Lambda(n).
\]

Hence:

> **Any asymmetric Vaughan strategy that makes the rough \(\mu_{>U}*\Lambda_{>V}\) sector empty by forcing \(UV>2P\) (or any fixed-power margin \(UV/P\to\infty\)) cannot obtain analytic gain merely by recombining the remaining A/B pieces. Full recombination is exactly the original von Mangoldt projector.**

For G451's \(U=P^{2/5},V=P^{5/8}\), this applies with a fixed power margin. The balanced Type-III cell is therefore not an accidental artifact of that particular dyadic naming: it is the theorem-facing cost of refusing to collapse the Möbius projector all the way back to the original prime reciprocal sum.

This gives a decomposition-level dichotomy. Increasing both cutoffs has two outcomes:

1. \(UV>2P\) (or fixed-power \(UV/P\to\infty\)): the rough high-high term disappears, but exact A/B recombination is tautological and returns \(\Lambda\);
2. without such a margin, the rough high-high term may survive and itself requires analytic control.

Thus pure cutoff tuning cannot be the missing theorem. Progress must exploit coefficient-sensitive trilinear cancellation, a signed q/h average before positive moments, or a genuinely new treatment of the surviving rough high-high sector.


