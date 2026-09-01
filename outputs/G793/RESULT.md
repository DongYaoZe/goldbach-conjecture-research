# G793 RESULT — matrix-valued Schur-product spectral reciprocity for I30

Date: 2026-09-01  
Durable child: `goldbach-g793-260901`  
Logical session: `s_c6ec66dadbd801254a4f0201`

## Verdict

\[
\boxed{\textbf{SHARPER COMPLETE-BOUNDED-NORM / PHASE-ERASURE OBSTRUCTION; I30 STILL OPEN}}
\]

G793 does **not** obtain the missing I30 pair-family power saving. It does, however, prove a sharper operator obstruction than the earlier rank and scalar Schur-product certificates.

The repaired I30 target remains

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\qquad
\boxed{\text{missing gain }P^{1/2+2\delta}}.
\tag{0.1}
\]

The new conclusions are:

1. **Complete Schur-multiplier obstruction.** If `B` is any positive semidefinite common-`k` Gram and
   \[
   \Phi_B(X)=B\circ X,
   \]
   then every matrix amplification of this Schur multiplier has the exact norm
   \[
   \boxed{
   \|\Phi_B\|_{\rm cb}=\max_k B_{kk}.
   }
   \tag{0.2}
   \]
   Equivalently, for every auxiliary matrix size `m`, every block matrix `X=(X_{k\ell})` with `m x m` blocks satisfies
   \[
   \boxed{
   \big\|[B_{k\ell}X_{k\ell}]\big\|
   \le
   \big(\max_k B_{kk}\big)\|X\|,
   }
   \tag{0.3}
   \]
   and the constant is sharp for every `m`.

   Thus **vector-valued Kuznetsov, matrix-valued coefficients, auxiliary finite-rank projectors, and matrix amplification do not improve the Schur step at all unless a genuinely stronger arithmetic endpoint has already made `max B_kk` power-smaller than the relevant full frame norm.** This strictly strengthens G744's scalar PSD inequality.

2. **Pascadi–Thorner phase-erasure obstruction.** In the primary definition of a positive semidefinite cover,
   \[
   a(x,y)=\sum_j d_j u_j(x)\overline{u_j(y)},
   \qquad |d_j|\le1,
   \]
   the cover is
   \[
   a^+(x,y)=\sum_j u_j(x)\overline{u_j(y)}.
   \]
   Therefore any DFI factor such as
   \[
   e_q(-rd)
   \]
   placed only in the coefficients `d_j` is **deleted exactly** by the cover. The common-`r` cancellation that G743 needs for normalization compensation cannot be recovered after such a positive cover.

3. **Low-`r` rank does not rescue a positive cover.** Even a full `phi(q)`-channel fiber can saturate the obstruction without any single-channel concentration. Taking an orthonormal channel family indexed by `r mod q` and
   \[
   \Omega_d=\operatorname{diag}(e_q(-rd))
   \]
   gives a full-rank unitary fiber. Its PSD phase-blind cover is the identity. The operator norm is exactly `1` before and after covering. Hence the G744 bound
   \[
   \operatorname{rank}\Omega_{q,d,\xi}\le\varphi(q)
   \]
   by itself cannot yield a fixed power once the `r` phases have been positivity-erased.

4. **Humphries–Yang is not a black-box escape.** Their 2026 reciprocity theorem is a scalar meromorphic identity for fixed automorphic input data, with a scalar Hecke amplifier. Entrywise or matrix-valued linear extension of that identity does not circumvent (0.2). To help I30, the reciprocity kernel itself would need a new nonseparable pair test that geometrizes the common `r,d,k` variables and the repaired character/cusp packet **before positivity**.

The surviving I30 route is therefore narrower than “matrix-valued spectral reciprocity” in the abstract:

\[
\boxed{
\text{one needs a genuinely nonseparable pair trace / reciprocity theorem that keeps the DFI phase and common-}k\text{ geometry inside the operator before PSD covering.}
}
\tag{0.4}
\]

No audited current theorem supplies this. Goldbach remains OPEN.

---

## 1. Starting interface retained from Route377 / G743 / G744

G743 re-certifies the repaired physical worst-case energy at

\[
\boxed{\mathcal E_{\rm raw}=P^{6+o(1)}}
\tag{1.1}
\]

with sufficient target

\[
\boxed{\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}}.
\tag{1.2}
\]

The worst repaired normalization cell is the locally coprime cell, so there is no automatic overlap credit there. Hence the genuine analytic deficit remains (0.1).

The repaired pair packet must keep:

- fixed adversarial even target `N`;
- common DFI `q,r,d,k`;
- both balanced physical arrays;
- exact Gauss-character coefficients;
- character-wise levels `S_\pm d_{\chi_\pm}`;
- moving generalized cusp labels;
- unequal Fourier dilations `w_{\chi_+}k,w_{\chi_-}k`;
- exact `sqrt(w_chi)` source normalization;
- Maaß, holomorphic and Eisenstein spectra;
- all inherited gcd/localizer restrictions;
- the one-count structure.

G744 then identifies two abstract structures:

1. the common-`k` tensor-column Gram is a Schur product;
2. each fixed auxiliary DFI transform fiber has pair coefficient rank at most `phi(q)`.

G793 asks whether matrix-valued spectral machinery can turn those structures into a genuine power saving.

---

## 2. New theorem: exact completely bounded norm of a PSD Schur multiplier

Let `K` be a finite index set and let

\[
B=(B_{k\ell})_{k,\ell\in K}\ge0.
\]

Define the Schur multiplier

\[
\Phi_B:M_K(\mathbb C)\to M_K(\mathbb C),
\qquad
\Phi_B(X)=B\circ X.
\tag{2.1}
\]

For `m>=1`, let `Phi_B^(m)` act on block matrices

\[
X=(X_{k\ell})_{k,\ell\in K},
\qquad X_{k\ell}\in M_m(\mathbb C),
\]

by

\[
\Phi_B^{(m)}(X)=\big(B_{k\ell}X_{k\ell}\big)_{k,\ell}.
\tag{2.2}
\]

### Theorem 2.1

For every positive semidefinite `B`,

\[
\boxed{
\sup_{m\ge1}\|\Phi_B^{(m)}\|_{\rm op\to op}
=\max_k B_{kk}.
}
\tag{2.3}
\]

In fact, equality holds for each fixed `m`.

### Proof

Choose a Gram factorization

\[
B_{k\ell}=\sum_j \overline{b_{jk}}b_{j\ell}.
\tag{2.4}
\]

For each `j`, define the block-diagonal matrix

\[
D_j=\operatorname{diag}(b_{jk}I_m)_{k\in K}.
\tag{2.5}
\]

Then blockwise

\[
\boxed{
\Phi_B^{(m)}(X)=\sum_j D_j^*XD_j.
}
\tag{2.6}
\]

Thus `Phi_B^(m)` is completely positive. Moreover

\[
\sum_j D_j^*D_j
=
\operatorname{diag}(B_{kk}I_m)_k.
\tag{2.7}
\]

Define

\[
Vx:=\sum_j e_j\otimes D_jx.
\]

Then `V^*V=sum_j D_j^*D_j` and (2.6) is equivalently

\[
\Phi_B^{(m)}(X)=V^*(I\otimes X)V.
\]

Therefore

\[
\|\Phi_B^{(m)}(X)\|
\le
\|V\|^2\|X\|
=
\left\|\sum_jD_j^*D_j\right\|\,\|X\|
=
\big(\max_kB_{kk}\big)\|X\|.
\tag{2.8}
\]

For the reverse inequality, choose `k0` with `B_k0k0=max B_kk` and take

\[
X=E_{k_0k_0}\otimes I_m.
\]

Then `||X||=1` and

\[
\Phi_B^{(m)}(X)=B_{k_0k_0}X,
\]

so

\[
\|\Phi_B^{(m)}\|\ge B_{k_0k_0}.
\]

This proves (2.3). `square`

**Classification:** `proved_lemma`.

### Relation to G744

For scalar PSD `A`, Theorem 2.1 gives

\[
\|A\circ B\|
\le
\|A\|\max_k B_{kk},
\tag{2.9}
\]

which is exactly G744's scalar Schur/Bessel inequality. The new point is that (2.9) is already the **complete** operator bound: no auxiliary matrix dimension can improve its uniform constant.

---

## 3. I30 consequence: matrix-valued Kuznetsov alone is power-neutral

Suppose one side of the repaired spectral transform produces a bounded operator/kernel `X` in the common-`k` coordinate, while the second side enters through a PSD Gram `B`. A Hilbert-valued or matrix-valued Kuznetsov packages auxiliary character, cusp, DFI or spectral labels into matrix entries but leaves the common-`k` interaction as

\[
X\mapsto B\circ X.
\]

Theorem 2.1 says the strongest uniform estimate obtainable from this packaging alone is

\[
\|B\circ X\|
\le D_B\|X\|,
\qquad
D_B:=\max_kB_{kk},
\tag{3.1}
\]

with no gain from matrix size, tensor amplification, finite-rank auxiliary spaces, or vector-valued extension.

Therefore the only way the Schur step yields a fixed power is still the G744 condition that a one-side full-frame norm be power larger than the maximal single-`k` column mass. Schematically, if the one-side frame bound is `B_full`, one needs

\[
\boxed{
\frac{B_{\rm full}}{D_B}
\ge P^{1/2+2\delta-o(1)}
}
\tag{3.2}
\]

on at least one side, or a different genuinely nonseparable mechanism.

No audited one-family theorem supplies (3.2) for the exact repaired moving character/cusp packet.

**Decision:** vector-valued or matrix-valued Kuznetsov is a legal packaging device but **not** an independent source of the I30 power saving.

---

## 4. Pascadi–Thorner cover algebra is exactly phase-blind

The primary Pascadi–Thorner definition of a positive semidefinite cover is

\[
a(x,y)=\sum_j d_j u_j(x)\overline{u_j(y)},
\qquad |d_j|\le1,
\tag{4.1}
\]

with cover

\[
a^+(x,y)=\sum_j u_j(x)\overline{u_j(y)}.
\tag{4.2}
\]

Their basic closure lemma states, in particular, that pointwise products of covered kernels are again covered. This is precisely the algebra needed to retain positive Rankin–Selberg Gram products.

But (4.1)--(4.2) has an exact consequence for I30.

### Lemma 4.1 — phase-erasure

If `|z_j|=1` and

\[
a_z(x,y)=\sum_j z_j u_j(x)\overline{u_j(y)},
\tag{4.3}
\]

then the canonical PSD cover obtained from the same features is

\[
a^+(x,y)=\sum_j u_j(x)\overline{u_j(y)},
\tag{4.4}
\]

which is independent of every phase `z_j`.

In particular, if `j=r mod q` and

\[
z_r=e_q(-rd),
\tag{4.5}
\]

the cover is independent of `d` and contains no `r`-Fourier cancellation.

**Proof:** immediate from the definition. `square`

**Classification:** `proved_lemma` directly from the primary cover definition.

### Why this matters for G743

G743's repaired normalization closure uses the common DFI residue before positivity: product-character orthogonality in the `r`-sum forces a matching physical `d` valuation, and this combines with `q`-cell density to compensate the apparent character/cusp conductor mass.

If a PSD cover is applied **before** that common-`r` mechanism is realized, and the DFI phase is represented only by the coefficients `d_j` of (4.1), then the cover deletes the phase exactly. One may not later reuse the lost `r` orthogonality to recover the G743 compensation.

Thus a legal architecture must do one of two things:

1. realize the G743 common-`r`/physical-`d` compensation before phase-blind PSD covering; or
2. encode `r,d` geometrically inside a nonseparable pair trace/reciprocity operator so that the phase is not merely a cover coefficient.

This is a stricter interface condition than “keep the pair Gram nonseparated.”

---

## 5. Stronger low-rank obstruction: all DFI channels can be occupied and still give no PSD gain

G744 proves that at fixed auxiliary transform fiber

\[
\Omega_{q,d,\xi}
=
\sum_{r\bmod q}^{*}
 e_q(-rd)
 a^+_{q,r,d,\xi}
 (a^-_{q,r,d,\xi})^*,
\qquad
\operatorname{rank}\Omega_{q,d,\xi}\le\varphi(q).
\tag{5.1}
\]

A rank bound alone is not enough to force an operator gain after positivity.

### Example 5.1 — full-channel saturation

Let

\[
H_+=H_-=\mathbb C^{\varphi(q)}
\]

with orthonormal bases `e_r` indexed by the units `r mod q`, and put

\[
a_r^+=a_r^-=e_r.
\]

Then

\[
\Omega_d
=
\sum_{r\bmod q}^{*}e_q(-rd)e_re_r^*
=
\operatorname{diag}(e_q(-rd))_r.
\tag{5.2}
\]

Hence

\[
\operatorname{rank}\Omega_d=\varphi(q),
\qquad
\|\Omega_d\|=1,
\tag{5.3}
\]

and every available `r` channel is occupied. The phase-blind PSD cover is

\[
\Omega^+=\sum_re_re_r^*=I,
\tag{5.4}
\]

with

\[
\|\Omega^+\|=1.
\tag{5.5}
\]

So even maximal use of the low-channel subspace, with no single-channel concentration, does not force an operator saving under the cover.

This example does **not** model the full arithmetic packet. Its role is an obstruction theorem: rank `<=phi(q)` plus non-concentration in the `r` index is insufficient data for a uniform power improvement. Any saving must exploit additional arithmetic dependence on `d,k`, the repaired local packet, or a trace identity preserving the phases.

**Classification:** exact finite-dimensional countermodel.

---

## 6. Matrix amplification and nonseparable amplification

There are two distinct notions of “matrix amplification.”

### 6.1 Auxiliary matrix amplification of a Schur kernel

This means replacing scalar coefficients by matrices and applying

\[
X\mapsto B\circ X
\]

entrywise in the common `k` coordinate. Theorem 2.1 completely settles this case: the norm is exactly `max B_kk` at every matrix size. No new saving is possible.

### 6.2 Genuine nonseparable pair amplification

A useful amplifier would act on the full tensor feature space and mix

\[
(q,r,d,k;\chi_+,u_+;\chi_-,u_-)
\]

before positivity. Such an operator need not factor through a Schur multiplier, so Theorem 2.1 does **not** rule it out.

However, G713/G717 already show that one ordinary standard Rankin–Selberg channel is too small at `p^2`; the pair feature has genuinely larger rank. Therefore a successful nonseparable amplifier must remain pair-valued locally and cannot merely compress back to one standard self-Gram.

G793's conclusion is therefore a dichotomy:

\[
\boxed{
\text{Schur-factorized matrix amplification is ruled out as a new source of power; genuinely pair-nonseparable amplification remains open.}
}
\tag{6.1}
\]

---

## 7. Humphries–Yang reciprocity: exact scope of the current source

Primary source inspected directly:

`outputs/G713/sources/hy2606/GL_2x_GL_2.tex`  
SHA-256 `1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca`.

Theorem `thmA` is a regularized spectral reciprocity identity

\[
\mathcal M_{\rm cusp}^{\rm tw}
+
\mathcal M_{\rm Eis}^{\rm tw}
=
\mathcal M_{\rm const}^{\rm du,\heartsuit}
+
\mathcal M_{\rm cusp}^{\rm du}
+
\mathcal M_{\rm Eis}^{\rm du,\heartsuit}
+
\mathcal M_{\rm Res}^{\rm du,\heartsuit}
\tag{7.1}
\]

for fixed automorphic input data. Their amplification section introduces scalar Hecke translates and scalar coefficients over an auxiliary prime set.

The source gives no theorem whose input is the full moving I30 pair family with:

- two independently moving repaired spectra;
- common `q,r,d,k`;
- moving character-wise levels and generalized cusps;
- unequal `w_+k,w_-k`;
- an arbitrary matrix coefficient on the pair family;
- and an output quadratic norm saving `P^(1/2+2delta)`.

One may certainly take finite linear combinations of the fixed-input identity, but **entrywise linearity is not an operator-norm theorem**. If the resulting matrix organization still couples the two sides only through a PSD Schur multiplier, Theorem 2.1 shows that matrix amplification has no extra uniform norm gain.

Thus a HY-inspired successor would require a genuinely new local/global test function whose reciprocity identity itself carries the nonseparable skew pair period and DFI phase. That is not a black-box corollary of the present source.

**Classification:** primary-source theorem-shape audit; adaptation remains `open`.

---

## 8. Matrix interpolation also cannot manufacture the missing power

Suppose a family of matrix-valued I30 operators has endpoint completely bounded estimates

\[
\|T\|_{cb,E_0\to F_0}\ll P^{a_0+o(1)},
\qquad
\|T\|_{cb,E_1\to F_1}\ll P^{a_1+o(1)}.
\tag{8.1}
\]

Ordinary complex interpolation at each matrix level gives exponent

\[
(1-\theta)a_0+\theta a_1.
\tag{8.2}
\]

Taking the supremum over matrix levels preserves this log-convex bound. Therefore matrix interpolation cannot produce an exponent smaller than both available endpoints.

For a PSD Schur multiplier, Theorem 2.1 already fixes every matrix-level endpoint at the exact scale `max B_kk`; there is no hidden better matrix endpoint to interpolate toward.

Hence interpolation can propagate a saving obtained from another arithmetic estimate, but it cannot create the missing `P^(1/2+2delta)` on its own.

**Classification:** elementary operator-interpolation guardrail.

---

## 9. What remains genuinely possible

The new obstruction does **not** rule out a true pair trace formula. It rules out only architectures whose decisive step factors through phase-blind PSD covering and/or a common-`k` Schur multiplier with no stronger arithmetic endpoint.

A surviving theorem must keep at least the following simultaneously before positivity:

1. common DFI `q,r,d,k`;
2. the phase `e_q(-rd)`;
3. both balanced arrays;
4. the exact repaired character/cusp packet;
5. the G743 product-character normalization mechanism;
6. unequal Fourier dilations with exact base-`k` one-count;
7. all spectral types and localizers;
8. a pair-valued local test space large enough to survive the G713/G717 `p^2` rank obstruction.

The most plausible source-facing architecture remains a skew-diagonal/relative trace on `PGL_2 x PGL_2` with coherent local projectors, but now with one additional non-negotiable condition:

\[
\boxed{
\text{the DFI }r\text{-phase must be geometrized in the trace kernel before any PSD cover.}
}
\tag{9.1}
\]

A theorem of this kind could in principle exploit simultaneous oscillation in `(d,r,k)` and thereby evade Theorem 2.1, because it would no longer be a mere Schur multiplier of one side by the positive Gram of the other.

No audited current theorem proves such an estimate.

---

## 10. Decision table

| Direction | G793 decision |
|---|---|
| Scalar common-`k` Schur bound of G744 | **valid** |
| Matrix-valued extension of the same Schur step gives a better constant | **NO / exact cb norm equals max diagonal** |
| Auxiliary matrix dimension gives a hidden power saving | **NO** |
| Vector-valued Kuznetsov alone closes I30 | **NO** |
| Pascadi–Thorner PSD covers preserve product-Gram positivity | **YES / primary-source valid** |
| PT cover preserves DFI phases placed in cover coefficients | **NO / phases erased exactly** |
| One may reuse common-`r` orthogonality after such phase erasure | **NO** |
| `rank Omega <= phi(q)` alone forces a power saving | **NO / full-channel unitary countermodel** |
| Rank obstruction disappears under matrix amplification | **NO** |
| Humphries–Yang current theorem is the required moving pair norm | **NO / source-shape mismatch** |
| Entrywise matrix extension of HY creates a pair-family norm theorem | **NO** |
| Matrix interpolation of critical endpoints creates a new fixed power | **NO** |
| Truly nonseparable pair trace before positivity is ruled out | **NO / remains open** |
| Missing gain `P^(1/2+2delta)` obtained | **NO** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 11. Diagnostic

`outputs/G793/checker.py` is dependency-free. It checks:

- the Kraus/block identity (2.6) on random small PSD Gram matrices and random complex block matrices;
- sharpness of the block Schur multiplier constant at every tested matrix size;
- the full-`r` phase-diagonal model (5.2), verifying all channels have unit modulus and the phase-blind cover is the identity;
- a finite prime-modulus diagnostic showing that the DFI unit-residue sum depends on `d` before phase erasure, whereas replacing all phases by `1` removes that dependence.

Finite checks are diagnostic only; the operator statements are proved exactly above.

---

## 12. Provenance

Project inputs inspected directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
c127771f3875501a28a96177656ccd1696bb79f4b0ca81c1e14cff8b16d3f9d5  tasks/G793.md
56ff952dc891e37e071c7e2c010d565942900427557531d497b496d8feff76c0  synthesis/PARENT_ROUTE_377_candidate_I30_normalization_closed_pair_Gram.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640  outputs/G744/RESULT.md
721b65e86d28c971678a49fa76334901e983c80bb377e1e4eab6ebc745e36098  outputs/G713/RESULT.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
```

Primary sources directly inspected for positive use:

```text
4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb  outputs/G713/sources/V4_PascadiThorner_LargeSieve.tex
1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca  outputs/G713/sources/hy2606/GL_2x_GL_2.tex
```

Positive primary-source facts used:

- Pascadi–Thorner's exact definition of a positive semidefinite cover and its closure under pointwise products;
- their cover-Cauchy inequality as an algebraic comparison tool;
- Humphries–Yang Theorem `thmA` only for the exact scope of the existing reciprocity identity and the fact that the displayed source theorem is for fixed automorphic input data.

No withdrawn/corrected theorem is used positively. No target averaging is introduced. No Lean/lake command is run. No push is performed. Only `outputs/G793` is modified by this child.

---

## Bottom line

The matrix-valued variant of the common-`k` Schur strategy has no hidden reserve. For a positive semidefinite Gram `B`, Schur multiplication by `B` is a completely positive map whose norm is already exactly its largest diagonal entry at **every** matrix amplification level. Thus matrix coefficients, vector-valued Kuznetsov, and ordinary matrix interpolation cannot by themselves improve G744's scalar bound.

At the same time, Pascadi–Thorner's positive-cover mechanism is explicitly phase-blind: if the DFI factor `e_q(-rd)` is treated only as a cover coefficient, it is deleted before any later norm estimate. This would destroy the very common-`r` mechanism that G743 uses to restore the repaired normalization.

So the successor theorem must be genuinely more arithmetic and more geometric than a matrix-valued repackaging. It must place the DFI phase, common `k`, and repaired character/cusp packet inside a nonseparable pair trace or reciprocity kernel **before positivity**, and then prove the missing

\[
\boxed{P^{1/2+2\delta}}
\]

saving on the worst coprime cells.

That theorem remains open.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
