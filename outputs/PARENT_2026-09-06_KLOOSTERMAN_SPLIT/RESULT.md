# U3 — Giant-divisible frequency split

日期：2026-09-06。状态：**proved structural lemma from U1**. This is a refinement of U2; it does not close the nonzero-frequency covariance.

For a distinct-giant packet, write
\[
 C=\frac{[q_1,q_2]}{(A,[q_1,q_2])}=C_r\pi_1\pi_2,
\qquad C_r=\frac{[r_1,r_2]}{(A,[r_1,r_2])},
\]
where \(\pi_1,\pi_2\) are distinct primes and are coprime to \(C_r\). The effective numerator \(A_*\) is coprime to \(C\).

## Exact CRT factorization

Define
\[
 K_m(a,t)=\sum_{x\bmod m\\(x,m)=1}e_m(a\bar x-tx).
\]
CRT gives an exact product
\[
 K_C(A_*,t)=K_{C_r}(A_r,t_r)
 K_{\pi_1}(A_1,t_1)K_{\pi_2}(A_2,t_2),
\]
where the local numerators are the CRT transports of \(A_*\). For a prime \(\pi\), direct inversion gives
\[
 K_\pi(a,0)=\sum_{x\ne0}e_\pi(a\bar x)=-1
\quad(a\not\equiv0\pmod\pi).
\tag{U3.1}
\]
Thus, on the frequency stratum \(\pi_1\pi_2\mid t\),
\[
 \frac1C K_C(A_*,t)
 =\frac1{\pi_1\pi_2}\frac1{C_r}K_{C_r}(A_r,t_r).
\tag{U3.2}
\]
The two giant-prime factors do not merely satisfy a square-root bound here; they are exactly the scalar \((-1)(-1)\).

## Consequence for the completed covariance

Let \(\mathcal C_{\ne}^{[\pi_1\pi_2]}\) denote the part of U2's completed form with \(t\equiv0\pmod{\pi_1\pi_2}\). Writing \(t=\pi_1\pi_2u\), (U3.2) gives the exact reduction
\[
 \mathcal C_{\ne}^{[\pi_1\pi_2]}
 =\sum_\lambda \frac{b_\lambda}{\pi_1\pi_2}
 \frac1{C_r}\sum_{u\bmod C_r}
 K_{C_r}(A_r,u)\widehat\Lambda_{C}(\pi_1\pi_2u).
\tag{U3.3}
\]
The prime transform in (U3.3) is still the transform with the original unit mask modulo \(C\); no mask has been silently discarded. Formula (U3.3) is therefore an exact residual-conductor packet, not an assertion that the term is small.

## What this proves and what it does not

- The double-giant-divisible frequency layer contains no giant-prime oscillatory Kloosterman factor.
- Its only possible cancellation is now in the residual kernel and the fixed-target prime transform.
- If one had a fixed-target estimate for the residual packet in (U3.3), the external factor \((\pi_1\pi_2)^{-1}\) could be summed over the dyadic giant primes by reciprocal-prime bounds.
- Such an estimate is available from the existing route only below the old Type-I/BV boundary. In the post-\(4/7\) range, \(C_r\) can reach size \(R^2\asymp N^{4\beta-2}\), which is beyond the straightforward \(P^{1/2}\) fixed-target AP range near the endpoint. No new theorem is claimed here.

The complementary strata, where one or both giant primes do not divide \(t\), retain one or two genuine giant-prime Kloosterman factors and remain part of the unresolved aggregate spectral problem.
