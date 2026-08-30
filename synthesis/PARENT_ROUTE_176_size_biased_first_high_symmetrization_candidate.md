# PARENT ROUTE 176 — size-biased first-high symmetrization candidate

Status: **HIGH-PRIORITY CANDIDATE; hostile end-to-end duplicate pending (G425/G426).** Goldbach OPEN.

G413 observes that the ordered plain-Mobius recursion weights are exactly log-size-biased permutation probabilities. Summing the entire low-prefix tree to its first prime factor above R gives, for squarefree y with at least one prime >R,
\[
\boxed{
\mu(y)=-\sum_{s\mid y,\ s>R\text{ prime}}
\mu(y/s)\frac{\log s}{\log(sH_R(y/s))},
}
\]
where \(H_R(n)=\prod_{p\mid n,\ p>R}p\). Equivalently,
\[
\mu(y)=-\int_0^\infty\sum_{sL=y,\ s>R}(\log s)s^{-u}\,\mu(L)H_R(L)^{-u}\,du.
\]
Thus the low prefix \(c\) and condition \(c\mid L\) disappear before Cauchy/CRT/BC.

G413 also derives a weighted residual sequence
\[
b_u(n)=\mu(n)H_R(n)^{-u}
\]
and claims/proves a uniform low-modulus all-residue BV theorem by exact convolution with ordinary Mobius. The continuous u-family has O(1) mass and introduces no new power inequality. The true all-low macroscopic branch \(P^+(y)\le R\) is Rankin-negligible.

If hostile replay confirms the complete Route166 principal/diagonal/off-zero/squarefree/frequency interfaces with \(b_u\), then the specific Route167 prefix-CRT gate is **avoidable**, and the pure low-prime recursion obstruction disappears inside the existing Route166 exponent region without changing the fixed-power polygon
\[
33\alpha+36\nu<17,\qquad \alpha+\nu<8/15.
\]
This does not enlarge that polygon and does not touch Route119.

Evidence: G413 RESULT SHA-256 `3737248e515a84e57799d4a66cef816d84b438615f9810455da1875b7e0b7734`. Durable finalization of G413 was incomplete at parent capture time, so promotion waits for G425/G426 plus archive completion.
