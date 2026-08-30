# Parent Route 044 — low-divisor F4 root-minus-log endpoint is not covered by generic tau4 BV

Date: 2026-08-29

Status: **[primary-source theorem-interface correction]**.

Route041 complements the stable F4 high-divisor term as
\[
T_4
=-\sum_{p<N}(\log p)F_4(N-p)
-\sum_{d\le\alpha}\mu(d)\log d
 \sum_{m<N,\ d\mid m}\mu^2(m)F_4(N-m),
\qquad \alpha=\sqrt N/(\log N)^L.
\]
It was tempting to regard the second term as a routine `tau_4` Bombieri--Vinogradov range.  A primary-source audit shows this is not justified.

Nguyen, *Generalized divisor functions in arithmetic progressions: I* (JNT 227 (2021)), defines the averaged exponent by
\[
\sum_{d\le X^{\theta-\epsilon}}\max_{(a,d)=1}|\Delta(\tau_k;X,d,a)|
\ll_A X/(\log X)^A.
\]
Its Table 2 records, for `k>=4`, only every fixed `theta<1/2` from the general Bombieri--Vinogradov machinery, and lists `theta>=1/2` as open.  Thus this generic result does **not** reach the root-minus-polylog endpoint `sqrt X/(log X)^B` by a stated endpoint theorem.

Nguyen/Wei--Xue--Zhang type results can pass `1/2` for specially factorable moduli, but their modulus families require a large small-prime/smooth component.  A rough balanced semiprime has the opposite anatomy and is excluded; this was already audited in Routes030/G62.

Consequently the low-divisor F4 term in Route041 is a second genuine endpoint interface unless one exploits its additional signed `mu(d)log d`, squarefree-reflection, or convolution structure.  The complement identity is exact but does not reduce F4 to the shifted-prime higher-Titchmarsh term alone using currently sourced black boxes.

This is a negative theorem-interface statement, not a proof that the signed low-divisor term is intrinsically as hard as the complete tau4 BV endpoint.


## WITHDRAWAL (2026-08-29)
The theorem-interface claim in this route is withdrawn. Motohashi 1976 property (C) is a root-minus-polylog BV theorem and is closed under convolution; he explicitly obtains the analogue for all tau_k. The later fixed-power exponent table does not negate this endpoint. See Route047 for the correction and the reflected-mu^2 transfer.
