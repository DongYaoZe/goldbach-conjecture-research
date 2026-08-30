# PARENT_ROUTE_142 — universal reduced-anatomy principal-term deletion in the Route125 log-lift

Date: 2026-08-30
Status: **PARENT PROVED LEMMA USING HOSTILE-CERTIFIED G323.A + G349 TENSOR INTERFACE; dedicated hostile integrator still desirable. Goldbach OPEN.**

Route138/G347/G348/G349 hostile-certify Maynard cancellation for the centered discrepancy of a deterministically selected **reduced factorable** modulus anatomy, but the principal estimate below does not use factorability at all in the log-lift box
\[
-\sum_{ab+mf=N}\mu(a)\kappa(m)\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]
Those audits correctly retain the arithmetic principal term. The key additional observation is that, after the same legal smooth Mellin/tensor separation already certified in G349, that principal term contains **no fixed-target additive coupling at all** and factors exactly.

## 1. Exact tensor-mode factorization
For one separated mode, after extracting the one external logarithmic factor, the theorem-facing product coefficients have the form
\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F),
\]
with `|t_m|,|t_f|<=L^C` after a polylogarithmic Mellin truncation and smooth compactly supported `w_m,w_f` with polylog derivative norms. For a reduced modulus `(a,N)=1`, Maynard's principal piece is
\[
P_a=\frac1{\phi(a)}\sum_{(mf,a)=1}\beta_m\alpha_f.
\]
Since `(mf,a)=1` iff `(m,a)=(f,a)=1`, this factors **identically** as
\[
\boxed{
P_a=\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f),
}
\]
where
\[
K_a(M,t):=\sum_{(m,a)=1}\kappa(m)(m/M)^{it}w_m(m/M),
\qquad
F_a(F,t):=\sum_{(f,a)=1}(f/F)^{it}w_f(f/F).
\]
No recombination over the nonfactorable modulus anatomy is needed for this identity.

## 2. Long coprime kappa sum from hostile-certified G323.A
No new zeta/Perron theorem is actually needed. G323.A already proves the following, uniformly for every squarefree `q<=N`: if `X>=exp(C(loglog N)^2)` and `V` is a normalized smooth dyadic weight with derivatives bounded by fixed powers of `L`, then
\[
\sum_r\frac{\mu(qr)}rV(r/X)\ll_J L^{-J}.
\]
Replacing `V(x)` by `xV(x)` gives immediately
\[
\boxed{
\sum_r\mu(qr)V(r/X)\ll_J X L^{-J}.
}
\tag{142.1}
\]
Since `q` is squarefree, this is the same (up to the unit factor `mu(q)`) as a smooth Möbius sum restricted by `(r,q)=1`.

Apply (142.1) to `K_a`. Open
\[
\kappa(m)=\sum_{uv=m}\mu(u)\mu(v)
\]
and partition the hyperbola smoothly into the two regions `u<=v` and `v<u` (plus a bounded-overlap smooth transition). In the first region `u<=sqrt(2M)`. For each fixed live `u` with `(u,a)=1`, the `v` variable has dyadic scale `X\asymp M/u>=c\sqrt M`; its weight, including `(uv/M)^{it}`, has normalized derivatives `L^{O(1)}` provided the Mellin modes are truncated at `|t|<=L^C`. Such a polylogarithmic truncation is legal: repeated integration by parts in the already-certified G349 smooth tensor separation makes the omitted Mellin tail `O_J(L^{-J})` after choosing the fixed cutoff exponent and number of derivatives sufficiently large.

Because Route138 has `M>=N^{2/5+delta_0}`, every such long variable obeys
\[
X\gg N^{1/5+delta_0/2}\gg \exp(C_J(\log\log N)^2).
\]
Thus (142.1), with `q=a`, gives for fixed `u`
\[
\sum_{v}\mu(v)1_{(v,a)=1}W_u(v)
\ll_J \frac{M}{u}L^{-J-10}.
\]
Summing `|mu(u)|` over `u<=sqrt(2M)` loses only
\[
\sum_{u<=sqrt{2M}}\frac1u\ll L.
\]
The symmetric region is identical; the smooth transition costs another fixed logarithmic factor. Hence, uniformly for every squarefree `a<=N` and every retained polylog Mellin mode,
\[
\boxed{
K_a(M,t)\ll_J M L^{-J}.
}
\tag{142.2}
\]
This proof automatically retains all prime-square values of `kappa`; it never writes a false multiplicative identity for `kappa(am)`.

The second factor needs no cancellation:
\[
|F_a(F,t)|\ll F.
\]
Therefore
\[
\boxed{
|P_a|\ll_J \frac{MF}{\phi(a)}L^{-J}.
}
\tag{142.3}
\]
## 3. Sum over an arbitrary reduced modulus subfamily
On one dyadic modulus block `a~A`, let `mathcal A` be **any** subset of the squarefree reduced moduli `(a,N)=1`. Even taking absolute values,
\[
\sum_{a\sim A}\frac1{\phi(a)}\ll (\log N)^{O(1)}.
\]
Since `MF=N^{1+o(1)}` on a macroscopic additive-share box, summing the principal terms over `mathcal A` in the tensor cell yields
\[
\boxed{
\sum_{a\in\mathcal A}|P_a|
\ll_J N L^{-J}
\]
for every fixed `J`. The polylogarithmically many tensor/Mellin/dyadic cells are absorbed by requesting spare powers in G323.A.

## 4. Consequence if hostile-certified
The principal estimate applies to **every reduced modulus anatomy**, factorable or not. Hence any future theorem that controls the centered discrepancy on a reduced subfamily may delete that subfamily immediately; no global principal recombination is needed on the reduced side. In particular, combining it with hostile-certified Route138 gives complete deletion of the deterministically selected reduced factorable anatomy throughout the fixed-margin Maynard polygon.

This still does **not** solve the Route125 exterior box. The remaining tasks are:
1. reduced nonfactorable **discrepancy/anatomy only**; its principal is already covered here;
2. nonreduced `(a,N)>1` gcd layers;
3. transition collars / theorem boundaries.

The important distinction from Route128/135 is that no sectorwise use of the complete-box zero mode is made here. The selected principal is estimated directly from the factorized `kappa` sum.

## Audit requirements
- verify the smooth Mellin tensor principal really has the exact product form above, including the external `log b/log(mf)` normalization;
- verify the smooth hyperbola partition and the uniform G323.A application to the long Möbius factor, including the polylogarithmic Mellin twist;
- verify the coprimality bookkeeping in the G323.A step and all outer harmonic-family losses;
- check `sum_{a~A}1/phi(a)` and all selected-factor/dyadic multiplicities;
- ensure no hidden dependence on the fixed target survives in `K_a` or `F_a` after tensor separation.

Goldbach remains OPEN.




