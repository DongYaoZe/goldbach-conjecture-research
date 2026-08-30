# Parent Route 092 — polylog product endpoints are negligible before factor localization

Date: 2026-08-29
Status: **double hostile-certified by G172 and G173 after the centered-atom and endpoint-geometry repairs.** Complete fixed-polylog product collars are arbitrarily-logarithmically negligible, and Route088 extends to retained additive shares \(\ge\log^{-K}N\) with only polylogarithmic losses on every compact fixed-power-saving BC exponent region. No Goldbach closure is claimed.

## 1. Exact endpoint packet and the centered-atom repair

In Route086,
\[
T_N=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d),
\qquad G_N(1)=\mathfrak S(N),\quad G_N(d)=\log d\ (d>1).
\]
Put \(x=ab\), \(y=cd=N-x\). Then
\[
\sum_{ab=x}\mu(a)\log b=\Lambda(x),
\]
and on the ordinary \(d>1\) part
\[
\sum_{cd=y,d>1}\mu(c)\log d=\Lambda(y).
\]
Thus the ordinary endpoint packet \(x\le X\) is exactly
\[
E_X^{\rm ord}(N)=\sum_{x\le X}\Lambda(x)\Lambda(N-x).
\]

For the **full** Route086 coordinate one must also retain
\[
\sum_{cd=y}\mu(c)G_N(d)
=\Lambda(y)+\mathfrak S(N)\mu(y),
\]
so the exact product-coordinate summand is
\[
\boxed{
\Lambda(x)\bigl(\Lambda(N-x)+\mathfrak S(N)\mu(N-x)\bigr).
}
\]
G172 shows that the centered portion lying inside either small-product collar is itself removable by support size. Only the macroscopic/interior centered atom remains unresolved.

This recombination must happen before factorwise localization, in accordance with Route083/G162.

## 2. Crude endpoint bounds

Let \(L=\log N\), \(X=N/L^K\). For the ordinary part,
\[
|E_X^{\rm ord}(N)|
\le L\psi(X)\ll XL=rac{N}{L^{K-1}}.
\]
The symmetric \(y\le X\) collar satisfies the same estimate.

For the centered contribution, G172 uses a crude uniform polylogarithmic estimate \(\mathfrak S(N)\ll L^2\). Consequently the two centered collars together are
\[
\ll XL^3=rac{N}{L^{K-3}}.
\]
Therefore for every requested fixed \(A>0\), the **complete Route086** product collars
\[
\{x\le N/L^K\}\cup\{y\le N/L^K\}
\]
are \(O(N/L^A)\) once a fixed \(K\ge A+3\) is chosen.

No distribution theorem, parity input, or cancellation is used. Floors, proper prime powers, and smooth product-cutoff transitions are absorbed by the same support estimate. For fixed \(K\), the two collars are eventually disjoint; overlap would in any case be harmless for an upper bound.

## 3. Polylogarithically thin additive shares in Route088

After physical endpoint deletion one may restrict to
\[
\frac{N}{L^K}\le AB,CD\le N-\frac{N}{L^K}.
\]
Write
\[
AB\asymp\lambda N,
\qquad CD\asymp\rho N,
\qquad P=\lambda\rho,
\]
so \(\lambda,\rho\ge L^{-K}\).

G172 rederives the true simultaneous-support length after \(g=(a,c)\):
\[
L_{\rm eff}\asymp \frac{PN}{C},
\qquad
H_0\asymp \frac{AC}{gPN}.
\]
With the Route088 Bettin--Chandee variables, the conductor becomes
\[
1+\frac{|\vartheta|H_0}{MN_1}
\asymp 1+P^{-1}.
\]
Hence all deterioration from shrinking additive shares is only polylogarithmic.

More precisely, in the long-frequency regime G172 obtains the additional share factors
\[
P^{-7/20}
\quad\text{and}\quad
P^{-1/2}
\]
in the two BC terms. Under \(P\ge L^{-2K}\), these are \(L^{O_K(1)}\). The G165 short-frequency repair and smooth Fourier/Mellin separation likewise lose only \(L^{O_K(1)}\).

Thus every compact exponent region with fixed BC power margin
\[
\max(E_1,E_2)\le1-\delta,
\qquad \delta>0\text{ fixed},
\]
retains its same \(N\)-power saving for any fixed \(K\). Choose the BC epsilon small relative to \(\delta\); all fixed polylogarithmic losses are then absorbed. This includes the central \(N^{39/40+\varepsilon}\) region and compact subregions of \(2/5<\alpha,\gamma<3/5\) on the root line.

## 4. Scope discipline

This route does **not** claim:

1. that a fixed small factor such as \(d=3\) is individually negligible;
2. that the macroscopic/interior \(d=1\) centered atom is eliminated;
3. that BC covers exponent transition collars where its fixed power margin tends to zero;
4. that partial arithmetic subsectors may be discarded before complete shell cancellation;
5. that \(K=K(N)\to\infty\) is allowed.

Route091/093 have since certified global zero-mode recombination and the shell-vs-cumulative rule, so zero modes are no longer an independent obstruction for complete smooth certified shells.

## 5. Parent implication

After G172, the honest remaining list should no longer include ordinary additive-product endpoints. What remains is narrower:

- BC exponent-transition collars where the power margin collapses;
- strict high-high off-zero geometry beyond the certified BC region;
- fixed/small-factor strips not contained in complete macroscopic shells;
- the macroscopic/interior \(d=1\) centered atom and its fixed-target coupling.

G172 and G173 independently certify this repaired statement. Small additive product shares are therefore removed from the serious obstruction list.

Goldbach remains open.
