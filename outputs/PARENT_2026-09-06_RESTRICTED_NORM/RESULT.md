# U5 — Restricted generic-frequency Kloosterman norm remains sharp

日期：2026-09-06。状态：**proved obstruction**. This is a barrier result, not a Goldbach proof.

After U4 the remaining frequency set is
\[
 T=\{t\bmod C:(t,\pi_1\pi_2)=1\},
\qquad C=C_r\pi_1\pi_2.
\]
One might hope that deleting frequencies divisible by a giant prime lowers the complete Kloosterman operator norm by a fixed power. It does not.

Let \(x_0\in(\mathbb Z/C\mathbb Z)^\times\), and define a vector supported on \(T\) by
\[
 \beta_t=|T|^{-1/2}e_C(t x_0)\mathbf 1_T(t).
\]
Then \(\|\beta\|_2=1\). Write
\[
 \check\beta(x)=\sum_{t\bmod C}\beta_t e_C(-tx).
\]
For the unnormalized Kloosterman matrix
\[
 \mathsf K_C(z,t)=\sum_{x\in(\mathbb Z/C\mathbb Z)^\times}e_C(z\bar x-tx),
 \qquad (\mathsf K_C\beta)(z)=\sum_{t\bmod C}\mathsf K_C(z,t)\beta_t,
\]
finite Fourier expansion and Parseval give
\[
 \|\mathsf K_C\beta\|_2^2
 =C\sum_{x\in(\mathbb Z/C\mathbb Z)^\times}
 |\check\beta(x)|^2.
\]
At \(x=x_0\),
\[
 \check\beta(x_0)=|T|^{1/2},
\]
so
\[
 \|\mathsf K_C\beta\|_2\ge\sqrt{C|T|}.
\]
Since
\[
 |T|=C(1-\pi_1^{-1})(1-\pi_2^{-1}),
\]
we obtain
\[
 \boxed{
 \|\mathsf K_C\|_{\ell^2(T)\to\ell^2(\mathbb Z/C\mathbb Z)}
 \ge C\sqrt{(1-\pi_1^{-1})(1-\pi_2^{-1})}
 =C(1-o(1)).}
\tag{U5.1}
\]
The upper bound \(\|K_C\|\le C\) is the standard complete-Fourier factorization, so the restricted norm is asymptotically sharp.

Therefore the condition \((t,\pi_1\pi_2)=1\) alone cannot yield a power saving. The unresolved theorem must use the actual physical vectors (the signed atom coefficients, the ratio/one-count geometry, and cross-modulus aggregation), exactly as in the pre-Cauchy UPC target. This obstruction is compatible with U4 and rules out a generic norm shortcut after the frequency cleanup.

