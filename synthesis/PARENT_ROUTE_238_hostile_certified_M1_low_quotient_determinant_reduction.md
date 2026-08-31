# Parent Route238 — hostile-certified M1 low-quotient determinant reduction

Date: 2026-08-31
Status: HOSTILE-CERTIFIED PARTIAL REDUCTION; M1 OPEN; Goldbach OPEN

Certification chain: late G533 construction + blind hostile G548 PASS.

Starting from the G514 fixed-target determinant coordinate

\[
\boxed{ab-qr=N},
\qquad a\asymp Q/K,\quad b\asymp QK,\quad q\asymp Q,\quad |r|\ll Q,
\]

put `e=(a,r)`. Solvability forces `e|N`; after writing `a=ea_0`, `r=er_0`, the q-variable lies in one residue class modulo `a/e`. Exact gcd-layer counting yields, on a dyadic block `|r|\asymp R`,

\[
\boxed{\mathfrak D_R(N)\ll HQRN^{o(1)}}.
\]

Hence

\[
\boxed{|r|\le Q/K\quad\Longrightarrow\quad
\mathfrak D(N)\ll Q^2HK^{-1}N^{o(1)}}.
\]

More generally, every fixed-power collar `R\le QK^{-\rho}` with fixed `rho>0` is already `K^{-rho}`-subcritical. The `r=0` face is power-negligible. Thus the fixed-power-critical determinant quotient is confined to

\[
\boxed{R=QK^{-o(1)}},
\]

with the hostile top represented by `R\asymp Q`.

On the coprime face `(a,r)=1`, every determinant solution forms the exact affine chain

\[
q=q_0+ja,\qquad b=b_0+jr,\qquad j\asymp K.
\]

Undoing `a=\ell t_2` and setting `u=t_2pt_1` gives the literal source-legal Bettin--Chandee determinant

\[
\boxed{\ell u-rq=N},
\qquad \ell\asymp Q/H,\quad u\asymp QH,
\]

where `q` carries `mu(q)` and `u` carries the actual three-prime coefficient. Bettin--Chandee Corollary c1 applies, but even at the optimal `R\asymp Q` aspect its error relative to the critical `Q^2H` scale is

\[
Q^{-1/20}H^{11/10}=Q^{(22\upsilon-1)/20},\qquad H=Q^\upsilon,
\]

with fixed positive excess

\[
\boxed{3/28< (22\upsilon-1)/20 <2/15}
\]

through strict M1. Therefore the generic compressed determinant theorem is quantitatively insufficient.

The surviving theorem must exploit the factorization

\[
t_2\asymp H/K,\qquad pt_1\asymp QK
\]

inside the long coefficient, or equivalently cancellation in the length-`K` affine packet. Compressing that coefficient to an arbitrary `L^2` sequence erases the only remaining `K` geometry.

Route238 is independent of Route236's low-conductor projection in the following sense: Route236 acts before positive Cauchy in a primitive-character decomposition; Route238 arises after physical reassembly and a second Poisson/divisor switch. The two survivor coordinates cannot be intersected without an additional compatibility argument.

M1 and Goldbach remain **OPEN**.
