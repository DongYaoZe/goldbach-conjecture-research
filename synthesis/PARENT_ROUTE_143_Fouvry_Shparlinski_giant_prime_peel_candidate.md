# PARENT_ROUTE_143 — Fouvry–Shparlinski giant peeled-prime H5 component

Date: 2026-08-30
Status: **PARENT + G355 POSITIVE CANDIDATE; primary theorem independently checked by parent; requires hostile duplication before promotion. Goldbach OPEN.**

Work in the hostile-certified Route125 log-lift and its exact kappa prime-peel anatomy after gcd/square layers. Write the reduced modulus scale as
\[
Q=A/g=N^{\alpha-\delta},
\]
and a peeled genuine-prime factor as `p~P=N^tau`, with residual squarefree factor `r~N^rho` and squarepart factor `v~N^nu`. The relation is
\[
\tau=\beta-\delta-\eta-2\nu-\rho.
\]
For fixed outer `g,h,g_1,r,v` and nonzero Poisson frequency, the reciprocal-prime phase is
\[
e_q(K_q\bar p),\qquad q=a_0.
\]

## Primary theorem
Fouvry–Shparlinski, *A ternary quadratic form over primes* (2011), Theorem 3.3, printed p.301, states for every epsilon>0
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
\]
uniformly for `1<=x<=Q^{3/2}`. Here `S_q(a;x)` is the reciprocal-prime sum over `x<p<=2x`, `(p,q)=1`. Composite moduli are allowed and the maximum is over primitive numerators. Parent independently extracted the theorem from the cached primary PDF and checked this exact range.

After restoring the residual `r` and squarepart `v` families, the primitive-layer powers are
\[
E_1=\frac{13}{10}(\alpha-\delta)+\frac35\tau+\nu+\rho,
\qquad
E_2=\frac{13}{12}(\alpha-\delta)+\frac56\tau+\nu+\rho.
\]
On the upper/giant peel `P>=Q`, both increase with `rho`; using `rho<=beta-alpha-eta-2nu` gives
\[
E_1\le \beta+\frac9{10}\alpha-\frac{19}{10}\delta-\eta-\nu,
\]
\[
E_2\le \beta+\frac{11}{12}\alpha-\frac{23}{12}\delta-\eta-\nu.
\]
Thus the primitive squarefree layer is worst. At `alpha=1/2`, every fixed-margin box with
\[
\boxed{10/19<\beta<13/24}
\]
has a fixed power saving on the complete `P>=Q` peeled-prime component.

## Nonprimitive descent and too-giant branch
Let `D=(K_q,q)` and descend to `q'=q/D`; the number of possible `D|K_q` is `N^{o(1)}`. Whenever `P<=(Q')^{3/2}`, Theorem 3.3 applies at the descended modulus and positive `D` only improves the powers. If `P>(Q')^{3/2}`, then `Q'<P^{2/3}` and direct summation of the short modulus family plus prime family costs at most `P^{5/3+o(1)}`. Restoring `r,v` gives
\[
E_{bad}=\frac53\tau+\nu+\rho
\le \frac53\beta,
\]
so at `beta<=13/24-sigma` this branch has ample power saving.

## Scope
This is a **component theorem candidate**, not a complete H5 box. It removes the upper/giant peeled-prime side of the Route139 kappa anatomy below `13/24` if hostile-certified. It does not remove:
- the lower peeled-prime side `P<Q`;
- the all-small prime peel of G356;
- the `u=1` squarepart-only layer;
- nonrecombined anatomy outside this exact prime peel.
Route135 already closes the zero mode and is not reopened.

Primary child: `outputs/G355/RESULT.md`, SHA256 `49C9F46A861D126E82E53FC3D77A3F2170D41E656620AF46346EE40C26DD19EB`.
Goldbach remains OPEN.
