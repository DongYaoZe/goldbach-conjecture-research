# U15 — Full CRT character expansion including the material frequency (h)

日期：2026-09-06。状态：**proved exact reformulation and neutral-scale audit; no closure**。

## 1. Exact expansion on the unit-(h) stratum

Fix a squarefree physical modulus \(q=r\pi\asymp Q\), with \(\pi\) the unique giant prime, and restrict first to

\[
 (Nh,q)=1.
\]

This is the genuinely unit numerator stratum, so in particular \((N,q)=(h,q)=1\). The complementary target-gcd strata are descended separately below.

For a character \(\eta\pmod q\), write \(\eta=\psi\chi\) under CRT, with \(\psi\pmod r\) and \(\chi\pmod\pi\). The exact finite character identity is

\[
 e_q(Nh\bar n)
 =\frac1{\varphi(q)}
 \sum_{\eta\pmod q}\tau_q(\eta)\,\overline{\eta}(Nh)\,\eta(n).
 \tag{U15.1}
\]

Giant-prime centering deletes precisely the sectors with \(\chi=\chi_0\). Hence the centered unit-(h) packet is exactly

\[
 T_{\rm cent}^{(1)}
 =\frac1H\sum_{q\asymp Q}
 \sum_{\substack{\eta\pmod q\\\eta_\pi\ne\chi_0}}
 \frac{\tau_q(\eta)}{\varphi(q)}\,\overline{\eta}(N)
 \left(\sum_{h\in\mathcal H_q}a_{q,h}\overline{\eta}(h)\right)
 \left(\sum_{n\asymp P}\Lambda(n)\eta(n)\right).
 \tag{U15.2}
\]

No factorization (a_{q,h}=a_qc_h) is used. The physical one-count and all local masks remain inside the joint coefficients (a_{q,h}).

## 2. The short (h)-interval gives no norm gain

Because (H<Q) throughout the strip, distinct (h) in one dyadic material block are distinct modulo (q). Character orthogonality therefore gives, for each fixed (q),

\[
 \sum_{\eta\pmod q}
 \left|\sum_{h\in\mathcal H_q}a_{q,h}\overline{\eta}(h)\right|^2
 =\varphi(q)\sum_{h\in\mathcal H_q}|a_{q,h}|^2.
 \tag{U15.3}
\]

For squarefree (q), the Gauss factor satisfies the safe upper bound

\[
 \left|\frac{\tau_q(\eta)}{\varphi(q)}\right|^2
 \ll \frac{q}{\varphi(q)^2}N^{o(1)}.
 \tag{U15.4}
\]

Combining (U15.3)–(U15.4), and then summing over the (O(QN^{o(1)})) physical moduli, gives

\[
 \sum_q\sum_{\eta_\pi\ne\chi_0}
 \left|\frac{\tau_q(\eta)}{\varphi(q)}
 \sum_h a_{q,h}\overline{\eta}(h)\right|^2
 \ll HQ\,N^{o(1)}
 =P\,N^{o(1)}.
 \tag{U15.5}
\]

Thus the (h)-sum is already at its exact orthogonality scale. Treating (h) by a multiplicative large sieve cannot replace (H) by a smaller power: the coefficients are allowed to vary with (q), and (U15.3) is attained by flat legal coefficient vectors.

## 3. Prime-character norm and the neutral (N)-line

The second factor in (U15.2) is a prime character sum. The standard multiplicative large sieve over (q\asymp Q) gives

\[
 \sum_{q\asymp Q}\sum_{\eta\pmod q}
 \left|\sum_{n\asymp P}\Lambda(n)\eta(n)\right|^2
 \ll (P+Q^2)P\,N^{o(1)}.
 \tag{U15.6}
\]

Since (P<Q^2=N) on the whole strip, the (Q^2P) term dominates. Cauchy in the exact expansion (U15.2), using (U15.5)–(U15.6), yields

\[
 |T_{\rm cent}^{(1)}|
 \ll H^{-1}(P\cdot Q^2P)^{1/2}N^{o(1)}
 =\frac{PQ}{H}N^{o(1)}
 =Q^2N^{o(1)}
 =N^{1+o(1)}.
 \tag{U15.7}
\]

This reproduces the neutral line exactly. It is a direct full-CRT derivation of the U12 normalization audit, now showing explicitly why including the short material frequency (h) does not remove the (Q^2) dual term.

## 4. Nonunit (h) does not improve the scale

If (d=(h,r)>1) while (pi\nmid Nh), write (h=d\tilde h) and descend the residual phase to the modulus (r/d) (retaining the giant factor (pi)). Splitting into divisor strata (d\mid r) costs only (N^{o(1)}) strata. The material support in the (d)-stratum has length (O(H/d)), so its analogue of (U15.5) is at most (H/d) per modulus. Summing (d) gives (H N^{o(1)}), while the lifted prime-character second moment still has the (Q^2P) term.

More generally, if (g=(N,r)>1), the phase first descends from (r\pi) to ((r/g)\pi) after the exact gcd split. The same character expansion on the descended modulus has at most the original coefficient norm and the same (Q^2P) large-sieve term. Thus target-gcd strata cannot improve this norm route; the genuinely unit stratum already reaches (U15.7).

## 5. Exact successor requirement

To improve (U15.7), one must prove a genuinely signed correlation between the two factors in (U15.2), for example a fixed-target estimate of the form

\[
 \sum_{q\asymp Q}\sum_{\eta_\pi\ne\chi_0}
 \frac{\tau_q(\eta)}{\varphi(q)}\overline{\eta}(N)
 \left(\sum_h a_{q,h}\overline{\eta}(h)\right)
 \left(\sum_n\Lambda(n)\eta(n)\right)
 \ll N H^{-\delta}
 \tag{U15.8}
\]

for some fixed \(\delta>0), while retaining the physical joint coefficients. Any proof that applies Cauchy before exploiting the Gauss phases returns (U15.7). This is the same structural gap as the shifted-prime covariance in U9–U14, expressed in full CRT character coordinates.

The binary Goldbach conjecture remains open.

## 6. Finite diagnostic

`CHECKER.py` verifies the full CRT character identity, the exact deletion of the giant-prime principal sector, and the short-(h) character orthogonality identity at (q=35). It returns

```text
U15_CRT_CHARACTER_H_CHECK_PASS
```

This computation is diagnostic only; the asymptotic neutral bound is the analytic calculation in (U15.3)--(U15.7).
