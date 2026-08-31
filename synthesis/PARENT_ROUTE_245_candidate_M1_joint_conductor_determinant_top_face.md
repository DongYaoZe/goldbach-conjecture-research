# Parent Route245 — parent-checked candidate M1 simultaneous conductor/determinant top-face reduction

Date: 2026-08-31
Status: **HIGH-VALUE PARENT-CHECKED CANDIDATE. Requires fresh blind hostile duplicate before promotion. M1 OPEN. Goldbach OPEN.**

Candidate source: G564, frozen RESULT SHA-256
`8d28c64a94d0cac1706fcc5f007234a261d00749b9e266ed588964cafdccedab`.

Parent independently checked the two central finite/multiplicative identities over many squarefree moduli using a separate standard-Python implementation:
\[
\sum_{d\mid m} d\phi^*(d)=\phi(m)^2,
\]
and
\[
\sum_{d\mid m}\mu(d)d\,c_{m/d}(C)\Pi_d(C)
=\mu(m)\phi(m)c_m(C-1),
\]
as well as the resulting \(S^{-2}\) envelope. These checks support the algebra but are not a substitute for an independent source/interface audit.

## Exact proposed compatibility transform

Start by preserving the exact numerator gcd
\[
g=(h,q),\qquad q=gm,\qquad h=gh_0.
\]
Only after this descent decompose the squarefree descended modulus
\[
m=dS
\]
by true primitive conductor d and inducing cofactor S. Periodic Fourier/Poisson in \(h_0\) retains \((g,m,d,S,\ell)\) simultaneously and exactly reconstructs the physical Ramanujan/Fourier packet after summing d.

On the determinant top face
\[
\boxed{m\mid u\ell-N},
\]
the primitive-conductor pieces become an exact **positive partition of unity** with weights
\[
\boxed{w_m(d)=\frac{d\phi^*(d)}{\phi(m)^2},\qquad w_m(d)\ge0,\qquad \sum_{d\mid m}w_m(d)=1.}
\]
If \(S=m/d\), then
\[
\boxed{w_m(d)\ll S^{-2}N^{o(1)}}.
\]
This positivity is special to the determinant top face. It must not be extended to off-top Ramanujan faces, where conductor states cancel with signs.

For the principal numerator-gcd layer \(g=1\), the determinant equation is the Route238/244 coordinate. Combining the scalar nonnegative conductor weight with Route238 counting gives the candidate bound
\[
\boxed{\mathfrak D^{\rm top}_{R,S}\ll HQR\,S^{-2}N^{o(1)}.}
\]
Thus, writing
\[
R=QK^{-\sigma},\qquad S=K^\rho,
\]
every fixed-power cell with \(\sigma+2\rho>0\) is automatically subcritical. The proposed fixed-power-critical determinant survivor is therefore
\[
\boxed{R=QK^{-o(1)},\qquad q/d=K^{o(1)}}.
\]
It is simultaneously high determinant quotient and near-full primitive conductor. The prime-modulus/full-conductor family has weight \(1+o(1)\), so a genuine hard witness remains.

The candidate joint coordinate also explains Route236 compatibility: on the proposed hard survivor, d lies a fixed positive power above the old linear low-conductor frontier \(D_{lin}=(Q/H)^{2/3}\) on compact M1 cells.

## Parent candidate corollary including determinant gcd e

Route244 independently hostile-certifies the determinant gcd decomposition \(e=(a,r)\), with an absolute physical bound \(HQR/e\) on a fixed e-layer. Because the G564 top-face conductor weights are scalar and nonnegative for each physical top-face tuple, the same argument suggests the joint candidate envelope
\[
\boxed{
\mathfrak D^{\rm top}_{R,S,e}
\ll
\frac{HQR}{e}\,S^{-2}N^{o(1)}.
}
\]
If valid under the exact one-count restoration, the only fixed-power-critical principal top face must satisfy simultaneously
\[
\boxed{R=QK^{-o(1)},\qquad S=K^{o(1)},\qquad e=K^{o(1)}}.
\]
This corollary is **not hostile-certified** because it depends on the one-child G564 compatibility theorem. It is assigned for independent Wave23 replay and must not be used as an input to a promotion before that replay passes.

No analytic cancellation theorem for the remaining near-full-conductor, high-R, small-e affine packet is proved here.

**Goldbach remains OPEN.**
