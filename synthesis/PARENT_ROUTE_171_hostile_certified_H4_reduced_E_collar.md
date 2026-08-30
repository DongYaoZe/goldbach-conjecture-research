# PARENT_ROUTE_171 — hostile-certified noncoprime reduced-complementary-modulus H4 collar

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED H4 partial lemma. Goldbach OPEN.**

This route promotes Route164/G398 after independent blind hostile duplicate G408.

Inside the Route127 pivotal Type-II packet write
\[
q=p^evh,\qquad A=p^eh,
\]
and for a nonzero Mobius tuple put
\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]
After removing all forced gcd layers, define
\[
F=(D,A),\qquad D=FD_1,
\]
\[
H=\gcd\!\left(D_1,\frac{N}{gF}\right),
\]
and then
\[
\boxed{
E=
\frac{D/(D,A)}
{\gcd(D/(D,A),N/(g(D,A)))}.
}
\]
The free normalized Mobius variable lies in one reduced residue class modulo `E`.

A second exact normalization gives
\[
\boxed{\frac d{(d,q)}=GE}
\]
for a forced target-gcd factor `G`. Thus outside the coprime sector the raw `D=d/(d,m)` is not the theorem-facing complementary modulus; `E` is.

For every prescribed final saving exponent `S` and fixed modulus exponent `K`, there is `C_{S,K}` such that every normalized pivotal Type-II block satisfying
\[
\boxed{
V\ge\exp(C_{S,K}(\log\log(3N))^2),
\qquad E\le(\log V)^K
}
\]
is arbitrary-logarithmically negligible:
\[
\boxed{
\mathcal T_{\partial}^{\rm red\,comp}(N)
\ll_{S,K}N(\log N)^{-S}.
}
\]
The proof uses the classical all-residue small-modulus Mobius progression estimate with `exp(-c sqrt(log U))`, exact finite-prime coprimality removal, and a long/compressed normalized-length split. Severe compression is paid by reciprocal forced-gcd Rankin/Euler mass rather than by an absolute divisor-count loss.

Consequences:

1. the previous coprime Route163 is a specialization `E=D`;
2. the noncoprime promotion blocker in Route164 is discharged;
3. every fixed-power `V>=R^delta` collar is eventually covered whenever `E<=(log V)^K`;
4. the live H4 residual is therefore concentrated on ultra-short `V` and/or genuinely large reduced complementary modulus `E`, together with the Route159 top higher-prime-power transition.

In the literal short collar `V<sqrt R`, Route159 already forces
\[
\boxed{e=1,\qquad p>\sqrt R,\qquad R/p<v<\sqrt R.}
\]
After Route171, for fixed `S,K` every such survivor must additionally satisfy
\[
\boxed{
V<\exp(C_{S,K}(\log\log N)^2)
\quad\text{or}\quad
E>(\log V)^K.
}
\]
No gcd-sector exception remains.

## Provenance
- G398 RESULT SHA-256: `4b1f414cbfcf852d96592a04517a869c9e626b2697a99a67fc58984c3d94a721`.
- G408 blind hostile RESULT SHA-256: `b8a79a54a48cdae4f14ccc912ab6090d83ed59f719346d9ee74e7c7c2afa6710`.
- G409 integrator RESULT SHA-256: `b9c056dafb5f4c380014795a66747ace7be9c6ac3d4808968167bfc396d6de2d`.

**Goldbach remains OPEN.**
