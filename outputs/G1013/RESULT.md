# G1013 RESULT — hostile audit of G950 h-weight coherence

Date: 2026-09-01
Durable child: `goldbach-g1013-260901`
Logical session: `s_0383cb0c57964f1b6b424c54`

## Verdict

\[
\boxed{
\textbf{HOSTILE PASS WITH A PACKET-LEVEL / NONCOMMUTATION GUARDRAIL.}
}
\]

G1013 independently audits the four claims assigned in `tasks/G1013.md` and finds no fatal weight-coherence obstruction in G950. The exact convolution formula is correct; the common `P^\epsilon`-rank approximation is valid once the discrete `\ell^2` counting factor is written explicitly; the hostile sparse `k` trims can legally remain separate fixed-power errors; and the repaired character/width data do not introduce a new arbitrary Archimedean `h` profile.

However, one phrase must be stated more carefully than a literal “repaired labels never create `h` dependence.” **A fixed cusp numerator does create an arithmetic restricted-root selector in `h`.** The smooth low-rank theorem is therefore valid only at the coherent repaired **packet level**, where those cusp selectors are retained inside the arithmetic root/discriminant kernel and the full cusp packet is recombined before the discriminant Bessel step. Premature positive separation of cusp labels does not preserve the clean low-rank interface.

Thus G950 should be promoted only in the following precise form:

> after auxiliary smooth DFI separation has been recombined to the physical material weight, sparse certified `k` exceptions have been paid separately, and the repaired cusp packet has been kept coherent, the common-`k` Archimedean coefficient belongs to a common `P^\epsilon`-dimensional smooth class to arbitrary power accuracy. Individual cusp arithmetic may depend on `h`, but it belongs to the discriminant kernel, not to the smooth coefficient vector.

The actual discriminant transversality/bounded-fiber theorem remains OPEN. I30 remains OPEN. Binary Goldbach remains OPEN.

---

## 1. Provenance guardrail

At G1013's dependency gate, `outputs/G950/RESULT.md` was writable and no `outputs/G950/RESULT.sha256` existed. Its observed SHA-256 was

```text
9bd48bee632b1ad35bacb2fc77de6b00a7dde1f70c4ca0aa31d72db88d27d305
```

Accordingly G950 was treated as the **audit target/provisional proposition**, not as certified evidence. G1013 reconstructed the argument independently from frozen/hash-valid G582, G616, G624, G649, G684, G838, G886, G887 and G888, plus Drappeau's primary generalized-cusp TeX. Full hashes are in `SOURCE_MANIFEST.txt`.

No target averaging is used. No physical Möbius/`kappa`/root-number sign erased by an inherited positive norm is reused.

---

## 2. Exact first-Poisson weight and convolution — PASS

Frozen G582 gives the physical Poisson coefficient

\[
W_z(k)=\widehat\Phi_z(k/K_z),
\qquad K_z\asymp P,
\tag{2.1}
\]

where `Phi_z` is the compact smooth physical dyadic profile after the harmless smooth reciprocity factor is absorbed.

After the inherited common-`k` Parseval step, one pair state has

\[
\Omega_z(k)=W_{1,z}(k)\overline{W_{2,z}(k)}.
\tag{2.2}
\]

Choose `K_0\asymp K_{i,z}` and write

\[
W_{i,z}(K_0t)=\widehat\Phi_{i,z}(\lambda_{i,z}t),
\qquad \lambda_{i,z}=K_0/K_{i,z}\asymp1.
\]

With

\[
\widetilde\Phi(x)=\overline{\Phi(-x)},
\]

standard Fourier scaling and `\widehat{f*g}=\widehat f\,\widehat g` give exactly, up to the global Fourier-sign convention,

\[
\boxed{
B_z(x)
=\widehat{\Omega_z(K_0\,\cdot)}(x)
=
\left(\lambda_{1,z}^{-1}\Phi_{1,z}(\cdot/\lambda_{1,z})\right)
*
\left(\lambda_{2,z}^{-1}\widetilde\Phi_{2,z}(\cdot/\lambda_{2,z})\right)(x).
}
\tag{2.3}
\]

Hence G950's convolution formula is correct.

Because both factors are `C_c^\infty`, supported in fixed normalized compact sets, and `\lambda_i\asymp1`, there is one fixed interval `I_*` with

\[
\operatorname{supp}B_z\subset I_*,
\tag{2.4}
\]

and for each fixed integer `J`,

\[
\boxed{\|B_z^{(J)}\|_\infty\ll_J P^{o(1)}}
\tag{2.5}
\]

uniformly on one legal block.

On a clean full-conductor orbit, the second Poisson scale is

\[
H_z=C_z/K_0\asymp P,
\]

and the full-conductor trace has smooth coefficient

\[
\boxed{
b_z(h)=B_z(h/H_z).}
\tag{2.6}
\]

Thus the actual `h` length is `O(P)` and there is no uncontrolled Fourier tail.

---

## 3. Auxiliary DFI separation — PASS only after recombination

Frozen G649 introduces a Fourier/Mellin parameter `xi` only to separate a smooth delta weight. It explicitly requires the transform norm to be charged. The `xi` fibers are therefore representation pieces, not independent physical material weights.

G1013 does **not** assert that every artificial `xi` fiber individually satisfies (2.3). The source-legal chronology is instead:

\[
\boxed{
\text{recombine the auxiliary smooth separation to the physical }W_z(k)
\quad\Longrightarrow\quad
\text{perform the common-}k\text{ Fourier transform.}}
\tag{3.1}
\]

This recovers the literal physical formula (2.3) without inventing a regularity theorem for arbitrary `xi` fibers.

---

## 4. Common P^epsilon-dimensional approximation — PASS

Fix arbitrary constants `epsilon,A>0`, one conductor block, and `H_z\asymp H_0`. Define

\[
F_z(x)=B_z((H_0/H_z)x).
\]

The family has one fixed compact support and for every fixed `J`,

\[
\|F_z^{(J)}\|_\infty\ll_J P^{o(1)}.
\]

Partition the normalized support into

\[
M=\lceil P^{\epsilon/2}\rceil
\]

intervals and use degree-`J-1` Taylor polynomials on each interval. The pointwise error is

\[
P^{-\epsilon J/2+o(1)}.
\]

Since there are `P^{1+o(1)}` discrete `h` points, the actual discrete `\ell^2` error is

\[
\boxed{
\|b_z-b_z^\parallel\|_2
\ll P^{1/2-\epsilon J/2+o(1)}.}
\tag{4.1}
\]

Choose the fixed degree so that

\[
J>\frac{2A+1}{\epsilon}+2.
\tag{4.2}
\]

Then for sufficiently large `P`,

\[
\|b_z-b_z^\parallel\|_2\ll P^{-A}.
\]

The common piecewise-polynomial space has

\[
\dim V_{\epsilon,A}\le JM
\ll_{A,\epsilon}P^{\epsilon/2}\ll P^\epsilon.
\]

Therefore

\[
\boxed{
 b_z=b_z^\parallel+b_z^\perp,
\quad b_z^\parallel\in V_{\epsilon,A},
\quad \dim V_{\epsilon,A}\ll P^\epsilon,
\quad \|b_z^\perp\|_2\ll P^{-A}.}
\tag{4.3}
\]

This proof requires no smoothness in the state variable itself. The profiles may vary adversarially with `d`, orbital data and conductor cells. Only uniform smoothness in the normalized `h` coordinate is used.

**Hostile finding:** G950's common-low-rank lemma is valid. The missing discrete `H_0^{1/2}` factor does not break the claim; it only changes the fixed Taylor degree required in (4.2).

---

## 5. Sparse k trims — PASS with a scope restriction

Frozen G616/G624 prove for every selected legal frequency set `E`

\[
\mathcal M_E\ll P^{2+o(1)}|E|.
\tag{5.1}
\]

Hence any `|E|\le P^{3/4-\eta}` is already subcritical:

\[
\mathcal M_E\ll P^{11/4-\eta+o(1)}.
\tag{5.2}
\]

This covers the small-`|k|` trim and the large-`(A,k)` exceptional set.

At the linear trace level,

\[
\sum_{k\notin E}W(k)F(k)
=
\sum_kW(k)F(k)-\sum_{k\in E}W(k)F(k).
\tag{5.3}
\]

Therefore one can estimate the first term with the full smooth physical profile and pay the second with (5.1), rather than inserting the discontinuous mask `1_{k\notin E}` into `W`.

This is mathematically legitimate and preserves the convolution structure.

**Guardrail:** the maneuver applies only to exceptional slices that already have an independent certified global bound. It does not permit arbitrary pair-dependent, cusp-dependent or state-dependent masks to be dropped from the hard theorem.

---

## 6. Repaired character/width labels — no new smooth h roughness

G1013 directly checked Drappeau's primary source formulas for scaling matrices, singular cusps, generalized Kloosterman sums, the same-cusp arithmetic conditions and Kuznetsov normalization.

Frozen G684's exact repaired packet is

\[
 e_v(\alpha c_0)S(m,k;Sc_0)
=
\sum_{\chi\bmod v}A_v(\chi;\alpha)
\sum_{u\bmod g_\chi}^{*}
S^{(Sd_\chi,\chi^*)}_{\infty,u/S}
(m,w_\chi k;S\sqrt{w_\chi}c_0),
\tag{6.1}
\]

with `g_chi=(S,d_chi)` and `w_chi=d_chi/g_chi`.

Although source-normalized Kuznetsov carries a scalar `sqrt(w_chi)`, the Bessel argument is exactly unchanged:

\[
\boxed{
\frac{4\pi\sqrt{m w_\chi k}}{S\sqrt{w_\chi}c_0}
=
\frac{4\pi\sqrt{mk}}{Sc_0}.}
\tag{6.2}
\]

Frozen G886 further proves that the material Fourier denominator is exactly

\[
\boxed{M=Sc_0=sc,}
\tag{6.3}
\]

not a width-inflated modulus. Also, `r,r'` live only in scalar Gauss/product-character coefficients on a fixed repaired orbit; they do not alter the smooth `h` shape.

Thus neither `r,r'` nor `w_chi` creates an additional arbitrary material-frequency scale.

---

## 7. Critical hostile correction: individual cusp labels do create arithmetic h selectors

For a fixed repaired cusp numerator, G886 gives the exact common-`k` transform

\[
\boxed{
\widehat{\mathcal O}_{M,g,a}(h)
=
\sum_{y\bmod M}^{*}
1_{y\equiv a\;(g)}
 c_M(A\bar y+By+h).}
\tag{7.1}
\]

This is genuine `h` dependence. At primes dividing the cusp modulus `g`, it is an affine restricted-root/Ramanujan selector, not the unrestricted quadratic-character factor.

Therefore the strongest literal labelwise statement

\[
\text{“repaired cusp labels do not create any }h\text{ dependence”}
\]

is **false**.

But this does not refute G950's actual useful architecture. G886 proves that summing the complete cusp numerator packet coherently restores the unrestricted unit-root count and hence the clean quadratic-discriminant kernel. Thus the correct division of labor is

\[
\boxed{
\begin{array}{c}
\text{Archimedean physical }h\text{ coefficient }b_z(h):\text{ smooth, common low-rank},\\
\text{cusp/character restrictions}:\text{ arithmetic }h\text{ kernel, kept coherent and recombined}.
\end{array}}
\tag{7.2}
\]

If one prematurely applies triangle inequality/Cauchy or a positive spectral split to individual cusp numerators and then absorbs (7.1) into the coefficient vector, the G950 low-rank theorem no longer applies. This is the required **noncommutation guardrail**.

---

## 8. “Discriminant-independent weight” is too strong; low-rank is the correct claim

Even after coherent cusp recombination, `b_z` may vary with the same state `z` that determines `Delta_z`. For example, both may depend on `d`, an orbital cell or a conductor block. G950 does not need literal statistical or algebraic independence.

What is proved is stronger in the direction actually needed by G888:

\[
\boxed{
\text{however }z\mapsto b_z\text{ and }z\mapsto\Delta_z\text{ are correlated, all }b_z
\text{ lie to power accuracy in one common }P^\epsilon\text{-dimensional space.}}
\tag{8.1}
\]

So repaired labels do not create **arbitrary discriminant-indexed coding** in the smooth coefficient. That is the precise statement that survives hostile audit.

---

## 9. Moving-vector discriminant Bessel consequence — PASS

Frozen G888 gives the normalized Gram bound for

\[
v_\Delta(h)=\chi_C(h^2-\Delta):
\qquad
\left\|\frac1C\sum_{\Delta\bmod C}v_\Delta v_\Delta^*\right\|
\ll P^{o(1)}.
\tag{9.1}
\]

If the physical vectors lie in a common `R`-dimensional space `V`, have `\ell^2` norm at most `B`, and the discriminant map has maximum fiber multiplicity `mu`, then

\[
\boxed{
\sum_z|\langle b_z,v_{\Delta_z}\rangle|^2
\ll \mu C R P^{o(1)}B^2.}
\tag{9.2}
\]

With (4.3), one may take `R\le P^\epsilon`; the approximation error is power-small after choosing `A` beyond the fixed restoration budget.

At top scale `C=P^{2+o(1)}`, `H=P^{1+o(1)}`, the relative factor against pointwise Cauchy is

\[
\frac{\mu C R}{|Z|H}P^{o(1)}.
\]

Thus effective discriminant distinctness

\[
\boxed{
|Z|/\mu\ge P^{1+2\delta+\eta},
\qquad \epsilon<\eta,}
\tag{9.3}
\]

would supply more than the residual `P^{-2\delta}` top-scale gain.

G1013 verifies the **weight side** of this implication. It does not prove (9.3).

---

## 10. Remaining theorem and final classification

Frozen G886/G887 show that `r,r'` do not move the discriminant on a fixed repaired cell; those variables are already scalar product-character resources in the coherent `q/r` transform. Hence they cannot be counted again as discriminant entropy.

The live successor problem is therefore genuinely geometric:

> prove sufficient discriminant/conductor transversality from the surviving moving `d`/orbital variables, with coherent cusp recombination and the common low-rank smooth `h` space retained.

A bounded-fiber theorem of the form (9.3), or a joint moving-conductor analogue of G888 with equivalent power, remains sufficient.

| Claim | G1013 verdict |
|---|---|
| G950 exact convolution profile | **PASS / proved exact** |
| compact support and uniform fixed-order derivatives | **PASS** |
| common `P^epsilon`-rank approximation | **PASS / proved with explicit discrete `l2` ledger** |
| auxiliary DFI `xi` fibers individually equal physical weight | **NOT CLAIMED; recombine first** |
| certified sparse `k` trims may be paid separately | **PASS** |
| arbitrary hard masks may be dropped | **NO** |
| `r,r'` create repaired smooth `h` coding | **NO** |
| width `w_chi` inflates material `h` scale | **NO** |
| fixed cusp numerator creates no `h` dependence | **FALSE; restricted arithmetic root selector remains** |
| coherent cusp packet restores clean discriminant kernel | **PASS / frozen exact ancestry + primary-source-compatible** |
| packet-level smooth coefficient remains common low-rank | **PASS** |
| smooth coefficient literally independent of discriminant/state | **NOT REQUIRED / too strong** |
| actual discriminant bounded-fiber/transversality estimate | **OPEN** |
| moving-conductor pooling theorem | **OPEN** |
| I30 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

G950's central insight survives hostile review: the physical two-stage Fourier geometry itself does **not** generate an arbitrary moving `h` vector. The first physical Poisson weight is a Fourier transform of a compact smooth profile, and the common-`k` product transforms back to a compact smooth convolution. Uniform fixed-order smoothness then gives a common `P^\epsilon`-dimensional discrete `\ell^2` approximation to arbitrary power accuracy.

The one correction is conceptual but important. Repaired cusp labels can carry arithmetic `h` dependence. That dependence must remain in the coherent arithmetic root/discriminant packet; it cannot be positively separated and then relabeled as part of the smooth vector. With that chronology enforced, G950's low-rank interface is valid.

The bottleneck is therefore no longer weight coherence. It is the still-open physical discriminant/conductor transversality theorem.

\[
\boxed{\textbf{I30 remains OPEN. Binary Goldbach remains OPEN.}}
\]
