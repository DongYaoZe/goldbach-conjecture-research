# G496 PROVISIONAL — frozen blind verdict

## Classification

**REPAIR.**

Before reading G461 or Route207, G496 independently finds that the centered-covariance architecture is algebraically meaningful but the claimed **full** recovery of the Route197 `sqrt(K)` occupancy loss is not certified by principal centering alone.

Use

\[
Q=N^{1/2},\quad X=PT_1=QK,\quad H=M/Q=KT_2,\quad Y=HT_2.
\]

Route197's strict nonresonant geometry gives `Y<q~Q` with fixed margin and injectivity of

\[
(h,t_2)\mapsto h\bar t_2\pmod q.
\]

For one smooth tensor packet, center the `pt_1` residue distribution over reduced residues. The exact split is covariance + principal mean. The principal mean is power-negligible:

\[
\mathcal P_{nr}\ll QH^2N^{o(1)}.
\]

The nonresonant phase-side energy is valid:

\[
\boxed{\mathcal E_B\ll Q^2HT_2N^{o(1)}}.
\]

The product-side centered energy has exact character expansion

\[
\mathcal E_F
=
\sum_{q\sim Q}\frac{|\mu(q)|}{\phi(q)}
\sum_{\chi\ne\chi_0(q)}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
\]

After primitive-conductor decomposition, ordinary multiplicative large sieve gives the desired

\[
\mathcal E_F^{d\ge K}\ll QX N^{o(1)}
\]

for conductors `d>=K=X/Q`. But principal centering does **not** remove nonprincipal characters induced from `d<K`. The missing packet is

\[
\mathcal E_{<K}
=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
\]

No bound `E_<K << QX` follows from Route197 or from centering itself. A generic treatment gives `E_<K << X^2 N^{o(1)}`, and then Cauchy reproduces exactly

\[
Q^2H\sqrt K,
\]

not `Q^2H`.

Thus the proposed critical raw bound

\[
\boxed{Q^2H}
\]

is **conditional on an additional low-conductor semiprime/prime-character variance estimate** (or an exact projection removing that spectrum). The correct unconditional reduction is to isolate the `d<K` spectrum as the remaining obstruction.

Logarithmic lift matters at the critical exponent: Route125's physical lift already carries a `log N` factor up to normalized smooth factors, and tensor/dyadic restoration adds only fixed polylogarithms. Therefore even a critical `Q^2H L^{O(1)}` bound is not enough after the `H^{-1}` Poisson prefactor; one still needs arbitrary-log saving, or any fixed-power `K^{-eta}` gain when `K` itself is a fixed power.

**Goldbach remains OPEN.**
