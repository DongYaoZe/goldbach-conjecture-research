# Parent Route 058 — small outer k does not make the reflected-Mobius Route006 block a classical BV problem

Date: 2026-08-29

Status: **[exact theorem-interface warning from Route006 + G44]**.

A tempting response to the Route053/G80 low-complement terms is that their outer complementary moduli are only

\[
k=1,p_1,p_2,
\qquad p_i\asymp N^{1/4+o(1)},
\]

well below the classical Bombieri--Vinogradov square-root range.  This does **not** imply that their centered Route006 discrepancy is BV-small.

The reason is the reflected coefficient `mu(N-n)`.  In a physical block write

\[
m=N-n=kd.
\]

G44's hostile-audited squarefree expansion gives

\[
P_H
=-\sum_d\mu(d)\log d
\sum_k\mu^2(dk)\Lambda(N-dk).
\]

Expanding

\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b),
\]
writing `b=gc`, `g=(b,d)`, yields

\[
k=gc^2\ell
\]
and the actual prime progression modulus

\[
\boxed{q=dgc^2=[d,b^2].}
\]

Thus classical BV is applied only after the reflected squarefree weight has been expanded, and its modulus scale is controlled primarily by the high divisor `d`, not by the original outer complementary modulus `k` alone.

For the low-complement canonical `Omega=3` terms, small `k` corresponds to large `d`; the induced `q=dgc^2` is not automatically below `sqrt N/log^B N`.  Route011 succeeds in the **opposite** high-`k` tail precisely because then

\[
d<N/H
\]

is small enough that, after polylogarithmic `g,c` truncation,

\[
q=dgc^2\le\sqrt N/\log^B N.
\]

When `k` is quarter-scale or smaller, this mechanism reverses and gives no classical-BV theorem.

Therefore:

\[
\boxed{\text{small outer Route006 }k\ \not\Rightarrow\ \text{ordinary BV-small centered block}.}
\]

Any centered treatment of the G80 low-complement sector must retain the reflected-Mobius structure, use a different distribution theorem, or combine it algebraically/analytically with other physical sectors.  The raw PNT obstruction and the centered theorem-interface difficulty are compatible.

Goldbach remains open.
