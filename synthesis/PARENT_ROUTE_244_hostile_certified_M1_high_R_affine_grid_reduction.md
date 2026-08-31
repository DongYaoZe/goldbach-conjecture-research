# Parent Route244 — hostile-certified M1 high-R affine-grid structural reduction

Date: 2026-08-31
Status: **HOSTILE-CERTIFIED STRUCTURAL REDUCTION / SHARP MEAN-SQUARE TARGET. M1 remains OPEN. Goldbach OPEN.**

Certification chain: G549 construction + blind hostile G560 PASS WITH STRUCTURAL STRENGTHENING, on top of hostile-certified Route238.

Frozen RESULT SHA-256:
- G549 `4f2038a59bc0c364cac8f5d8ac2af47ff9cc9d3b3f44a5e0b0d83ff6092a4db3`
- G560 `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`

Route238 already gives the dyadic physical count
\[
\mathfrak D_R\ll HQRN^{o(1)}
\]
for the determinant surface
\[
ab-qr=N,\qquad a\asymp A:=Q/K,\ b\asymp QK,\ q\asymp Q,\ |r|\asymp R.
\]
Hence every fixed-power lower quotient \(R\le QK^{-\rho}\) is already \(K^{-\rho}\)-subcritical. The only fixed-power-critical collar is
\[
\boxed{R=QK^{-o(1)}}.
\]

On the primitive gcd face \((a,r)=1\), resolve
\[
q_j=q_0+ja,\qquad r_k=c+ka,
\]
with \(j\asymp K\) and \(k\asymp K_R:=RK/Q\). The determinant entry is exactly
\[
\boxed{b_{j,k}=B_0+q_0k+cj+ajk}.
\]
At \(R\asymp Q\), \(K_R\asymp K\): the hostile top is a genuine \(K\times K\) affine grid.

For differences \(h=j_1-j_2\), \(\ell=k_1-k_2\), the exact identities include
\[
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}=Nh,
\]
and the strengthened four-corner identity
\[
\boxed{b_{j_1,k_1}b_{j_2,k_2}-b_{j_1,k_2}b_{j_2,k_1}=Nh\ell.}
\]
The fixed Goldbach target remains fixed; \(h,\ell\) are internal difference variables, not target averages.

Let \(\mathcal M_R\) be the exact j-mean square over the complete \((a,c,k)\) family. Then
\[
\mathcal M_R^{\rm diag}\ll ARK N^{o(1)},\qquad
\mathcal M_R^{\rm triv}\ll ARK^2 N^{o(1)}.
\]
The weakest sufficient analytic input is simply: for any fixed \(\delta>0\),
\[
\boxed{\mathcal M_R\ll ARK^{2-\delta}N^{o(1)}.}
\]
One outer Cauchy then gives
\[
\boxed{\mathfrak D_R\ll HQRK^{-\delta/2}N^{o(1)},}
\]
which is a fixed-power deletion throughout the fixed-power-critical collar. Random-scale \(ARK\) would be much stronger than necessary.

G560 also certifies all gcd fibers. If \(e=(a,r)>1\), then \(e\mid N\), and after dividing the determinant by e the packet is an exact rectangle with j-length \(Ke\), k-length \(K_R\). Its physical point mass is \(QR/e\). Therefore every \(e\ge K^\eta\) is already deterministic \(K^{-\eta}\)-subcritical. Only \(e=K^{o(1)}\) can be hard. The completely trivial second moment on a fixed e-layer is still \(ARK^2\), and a uniform mean-square gain would restore as
\[
\mathfrak D_{R,e}\ll \frac{HQR}{e}K^{-\delta/2}N^{o(1)}.
\]

This route certifies the geometry and threshold only. It does not prove the required affine/semiprime/Möbius dispersion theorem.

**Goldbach remains OPEN.**
