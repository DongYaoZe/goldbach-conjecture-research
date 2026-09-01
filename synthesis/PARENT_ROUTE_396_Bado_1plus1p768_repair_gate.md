# Route396 — Bado `(1+1.768)` repair gate after Wave34

Status: **HIGH-PRIORITY REPAIRABLE CANDIDATE; NOT VERIFIED. Goldbach OPEN.**

Wave34 materially strengthens the audit of the 19-Aug-2026 Bado preprint but does not promote it.

What now passes:

- G796 strict-blind reconstruction recovers the baseline coefficient `K0(a)=4(2-a-log(a-1))`.
- G798/G799/G809 independently confirm that Lichtman's large-residue/convolution theorems are genuinely uniform enough for the growing fixed Goldbach residue `N`; no target-average substitution is present.
- The principal exponent polytope, including the anatomy function, has no fatal uncovered cell after natural margin repairs.
- G801/G802 find no factor-two, semiprime-ordering, singular-series, or main-normalization mismatch after explicit local count repairs.
- G803 rigorously certifies the final numerical inequality at `a=221/125=1.768` by exact rational/interval arithmetic; the coefficient gap is positive.
- G808 finds no adversarial contradiction after local repairs.

What blocks promotion as written:

1. the lower Type-II epsilon cell can make a factor scale `<1`; an explicit small-`nu` split or two-margin hierarchy must be inserted and re-audited;
2. the double Heath--Brown expansion can carry two logarithmic factors while the cited source interface accounts for at most one; a uniform log-removal/normalization lemma must be written;
3. divisor-bounded long coefficients require the actual Lichtman Lemma-4.1/Shiu tail argument before the 1-bounded theorem, not the manuscript's quoted shortcut;
4. the coupled `r/q` product-window constraints need an explicit separation-of-variables reduction;
5. moving-cutoff, coprimality, prime-power, `N-p=1`, and sieve-survivor bookkeeping each need the local repairs isolated by G798/G801/G802/G808.

G804's end-to-end audit therefore gives `NOT PROMOTED / REPAIR GATE`: conditional on a fully written repaired transfer with the same main term and `o(C(N)N/log^2N)` error, the exact positive numerical gap proves `(1+1.768)`, but the repaired theorem itself has not yet passed hostile audit.

A support-capped optimization in G807 gives a conditional threshold near `a=1.7514743413`; this is exploratory until the repaired local transfer is certified on its full support. The still lower `~1.7510558` formal optimum is not a theorem.
