# PARENT_ROUTE_139 鈥?cube-free `kappa` prime peel and Baker control of the prime-window H5 component

Status: **HOSTILE-CERTIFIED ONLY FOR THE CORRECTED BAKER-ACCESSIBLE UPPER-PRIME COMPONENT by G351/G352/G353/G354; full-prime-window reading REFUTED.** Goldbach remains OPEN.

Route135 closes the complete Route125 lifted smooth box inside the strict Bettin--Chandee polygon. At `A~N^(1/2)` the first live H5 region begins at `M=N^(10/19+o(1))`. This route keeps the same exact logarithmic lift but uses arithmetic structure of `kappa=mu*mu` before treating the inverse-variable coefficient as arbitrary `L^2` data.

## 1. Exact cube-free square-part decomposition
For every `m` with `kappa(m)!=0`, `m` is cube-free and has a unique representation
\[
m=u v^2,
\qquad u,v\ \text{squarefree},\quad (u,v)=1.
\]
Since `kappa(p)=-2`, `kappa(p^2)=1`,
\[
\boxed{\kappa(m)=\kappa(u)=(-2)^{\omega(u)}.}
\]
For squarefree `u>1`, logarithmic differentiation gives the **prime-only** identity
\[
\boxed{
\kappa(u)
=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p .
}
\tag{139.1}
\]
This avoids the prime-square contamination that appears if one uses `kappa log=-2(kappa*Lambda)` without first extracting the square part.

A finite checker verified the two identities for every `2<=m<10000` on `kappa` support.

## 2. Compatibility with the Route125 gcd split
Let
\[
g=(a,m),\quad a=g a_0,\quad m=g m_0,\quad (a_0,m_0)=1.
\]
Because `a` is squarefree and `m` is cube-free, write uniquely
\[
g=h g_1,\qquad m_0=h m_1,
\]
so
\[
m=h^2 g_1 m_1,
\]
and `h,g_1,m_1,a_0` have the required pairwise coprimalities. Writing
\[
m_1=u v^2
\]
then gives
\[
\boxed{\kappa(m)=\kappa(g_1)\kappa(u).}
\]
The Route125 nonzero Poisson phase is
\[
e_{a_0}\!\left((N/g)j\,\overline{h u v^2}\right).
\]
After (139.1), put `u=r p` with `p` prime. For fixed `h,g_1,v,r,j`, all factors other than `p` are invertible modulo `a_0` and are absorbed into the phase numerator. Thus the inner prime variable has the literal Baker form
\[
\sum_{p\sim P\atop p\text{ prime}} W(p/P)e_{a_0}(K\bar p).
\]
Nonprimitive phase numerators must be descended to the primitive modulus; this is a theorem-interface bookkeeping issue for the audits, not permission to ignore gcds.

## 3. Full normalization and exponent ledger
Write power scales
\[
A=N^\alpha,\quad M=N^\beta,
\]
and within one gcd/square-part/prime-peel block write
\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,\quad r=N^\rho,\quad p=N^\tau.
\]
The physical relation is
\[
\tau=\beta-\delta-\eta-2\nu-\rho.
\]
The reduced modulus length is
\[
Q=A/g=N^{\alpha-\delta}.
\]
Route125 Poisson contributes prefactor `~gN/(AM)` and frequency length `~AM/(gN)`; these cancel before the Baker estimate. Summing the complete `a_0` modulus family and the prime `p` family by Baker 2012 Theorem 2, and restoring the full outer `v,r` families (using `sum_{r~R}|kappa(r)|<<R log R`), gives the two power exponents
\[
E_{B,1}
=\frac{11}{10}\alpha+\frac45\beta
-\frac{19}{10}\delta-\frac45\eta-\frac35\nu+\frac15\rho,
\]
\[
E_{B,2}
=\alpha+\frac{11}{12}\beta
-\frac{23}{12}\delta-\frac{11}{12}\eta-\frac56\nu+\frac1{12}\rho.
\]
Hence all gcd-overlap and square-part powers improve the estimate. The worst power layer is the primitive squarefree one `delta=eta=nu=0`.

Baker's theorem requires
\[
Q^{1/2}\lesssim P\lesssim Q.
\]
In the current exterior `beta>alpha`, both displayed exponents increase with `rho`, so the best prime-window block has
\[
P\asymp Q,\qquad R\asymp M/A,
\]
i.e. `rho=beta-alpha` in the primitive layer. Then
\[
\boxed{E_{B,1}=\beta+\frac9{10}\alpha,}
\qquad
\boxed{E_{B,2}=\beta+\frac{11}{12}\alpha.}
\tag{139.2}
\]
Thus this exact prime-peel component is power-saving whenever both are `<1` by fixed margin.

At
\[
\alpha=1/2
\]
the binding inequality is
\[
\boxed{\beta<13/24=0.541666\ldots,}
\]
which crosses the hostile-certified Bettin--Chandee complete-box wall `10/19=0.526315...`.


## Hostile correction from G351--G354
The exponent `beta<13/24` is valid only for the **upper peeled-prime dyadic blocks** for which, after primitive phase descent, Baker's actual prime length remains near the reduced modulus scale and all theorem hypotheses hold with fixed margin. It is false to infer the same bound uniformly over the whole Baker interval `Q^(1/2)<=P<=Q`: after restoring the residual-family ledger, the exponent worsens as `P` shortens, so the lower-prime blocks are not covered. Nonprimitive phase descent can also shrink the theorem modulus and must be tested before applying Baker.

Thus Route139 is a certified **component lemma**, not a whole prime-window theorem and not a complete H5 box deletion. The number `13/24` is nevertheless genuine on its Baker-accessible upper-prime component; G354 independently reconstructs the normalization and boundary. G353 certifies the cube-free/square-part/gcd algebra through repeated-prime layers.
## 4. Scope: this is not yet a complete exterior-box theorem
Identity (139.1) is a sum over **all** prime divisors of `u`. Baker only controls the terms for which the peeled prime lies in
\[
(A/g)^{1/2}\lesssim p\lesssim A/g.
\]
The exact complementary pieces remain:

1. **giant-prime peel:** `p>A/g`, equivalently a small residual `r` on the squarefree core;
2. **all-small-prime peel:** `p<(A/g)^{1/2}`;
3. nonprimitive phase descent and the full fixed-`N` gcd ledger, unless independently certified.

Therefore (139.2) is a candidate deletion for one exact component of the prime-peel expansion, not the claim `M<N^(13/24)` for the whole Route125 box.

The likely strategic use is anatomy completion together with Route138: Maynard controls factorable modulus `a` before Poisson, while Route139 controls an orthogonal inverse-variable prime-factor component for arbitrary modulus family. A complete H5 improvement requires proving that the double complement is negligible or theorem-accessible.

Primary theorem to audit: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2 and its short/smooth interval proof form, as cached/audited in G206.

Goldbach remains OPEN.

