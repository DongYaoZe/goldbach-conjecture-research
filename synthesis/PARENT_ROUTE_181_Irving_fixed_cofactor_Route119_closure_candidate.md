# PARENT_ROUTE_181 — Irving fixed-cofactor Route119 closure candidate

Date: 2026-08-30
Status: **MAJOR CANDIDATE / independent hostile duplication required. Goldbach OPEN.**

## Candidate result

G427 reopens the ordinary-central Route119 residual
\[
17/33<S\le T<9/17,\qquad T+11S/12\ge1.
\]
It finds two improvements over Route115/Baker.

First, Irving Theorem 1.1 directly applies in the near-balanced range and replaces the binding term `Q X^(11/12)` by `Q X^(9/10)`, deleting
\[
T+9S/10<1.
\]

Second, G427 derives an exact fixed-cofactor reciprocity transfer. For the hostile-certified Route115 phase
\[
e_q(A\overline{cp}),
\]
with fixed subpower cofactor `c`,
\[
\boxed{
e_q(A\overline{cp})
=e_{cq}(A\bar p)e_c(-A\bar q\bar p).}
\]
After splitting `q mod c`, the periodic second factor is expanded in multiplicative characters modulo `c`; its L1 Fourier mass is `N^{o(1)}`. In Vaughan Type II these characters factor across the two variables, so Irving Lemma 3.2 sees a literal fixed integer numerator `A` at modulus `cq`. Type I is intentionally left in the original modulus and controlled by Irving Lemma 3.4, whose theorem already has a maximum over primitive numerator.

The resulting candidate nonzero-frequency estimate is
\[
\boxed{
E_{\ne0}
\ll
N^{T/2+11S/8+o(1)}
+
N^{7T/6+2S/3+o(1)}.}
\]
Throughout Route119 the first exponent dominates. At the limiting top corner
\[
T=S=9/17,
\]
it equals
\[
\boxed{135/136<1},
\]
while the second equals `33/34`. Thus the full nonzero Route119 family would have a fixed power saving. Route115/G239 already hostile-certify the separate zero mode, so the entire ordinary-central Route119 residual would be deleted.

## Audit requirements before promotion

An independent hostile duplicate must verify at least:

1. the reciprocity identity with all natural inverse moduli;
2. that `A` is genuinely fixed across the transformed Type-II modulus average for each frozen material-frequency packet;
3. the `q mod c` split and multiplicative-character expansion do not create modulus-dependent Type-II coefficients;
4. Irving Lemma 3.2 admits the exact transformed coefficient class and subset of moduli `C=cq`;
5. Irving Lemma 3.4 legally handles the untransformed Type-I variable numerator;
6. Vaughan/prime-power decomposition and smooth coupled Route115 weights survive by tensor/partial summation at only `N^{o(1)}` cost;
7. the conductor factor `(1+|A|/(QX))^(1/2)` is harmless for every material frequency;
8. all small factors, nonprimitive descent, exceptional giant-prime cases, and frequency restoration retain the claimed exponents;
9. the zero mode remains exactly the already-certified Route115 theorem and is not silently recomputed.

No parent promotion is made until these gates pass.

**Goldbach remains OPEN.**
