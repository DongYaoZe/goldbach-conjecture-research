# U6 — Exact audit of the Irving average bound at the U1 scale

日期：2026-09-06。状态：**literature-dependent parameter audit; insufficient for closure**.

For the raw fixed-atom expression
\[
 T=H^{-1}\sum_{q\asymp Q}\sum_{h\ne0}a_{q,h}
 \sum_{P<n\le2P}\Lambda(n)e_q(Nh\bar n),
\]
the bounded-atom input gives \(\sum_h|a_{q,h}|\ll HN^{o(1)}\). Hence Irving's Theorem 1, applied with the maximum over \(a\), yields the legal coarse bound
\[
 |T|\ll N^{o(1)}\Big(Q^{5/4}P^{5/8}+QP^{9/10}+Q^{7/6}P^{13/18}\Big),
\tag{U6.1}
\]
provided \(Q^{2/3}\le P\le Q^{3/2}\), which holds here because \(Q=N^{1/2}\) and \(P=N^\beta\), \(9/16<\beta<7/12\).

With \(Q=N^{1/2}\), the three exponents are
\[
 e_1=\frac58+\frac{5\beta}{8},\qquad
 e_2=\frac12+\frac{9\beta}{10},\qquad
 e_3=\frac7{12}+\frac{13\beta}{18}.
\]
At the strict upper endpoint they become
\[
 e_1=\frac{95}{96}<1,\qquad
 e_2=\frac{41}{40}>1,\qquad
 e_3=\frac{217}{216}>1.
\]
The second term is already \(161/160>1\) at \(\beta=9/16\). Thus (U6.1) is nontrivial relative to the trivial \(QP\) line, but it does not reach the required \(N H^{-\theta}\) line anywhere uniformly across the full U1 strip.

The estimate also does not see the exact giant-prime centering: it takes a maximum over \(a\) separately for each modulus and discards the signed local zero-mean structure. Therefore it cannot be inserted as a substitute for the surviving generic-frequency covariance. A successful use would require a centered/physical refinement improving the terms \(QP^{9/10}\) and \(Q^{7/6}P^{13/18}\) below exponent one, or a genuinely cross-modulus estimate before absolute values.

The positive literature input is Irving, *Average Bounds for Kloosterman Sums Over Primes*, Theorem 1, read from the project primary TeX source `outputs/G584/sources/irving_1301.6372.tex`. This note imports only its stated bound and performs the exponent substitution; it does not claim a new theorem.
