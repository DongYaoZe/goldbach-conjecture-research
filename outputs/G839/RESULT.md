# G839 RESULT — Humphries–Yang style pair reciprocity with coherent DFI phase

Date: 2026-09-01

## Verdict

\[
\boxed{\textbf{PASS\_WITH\_REPAIR: exact coherent pair datum + sharp scalar-reciprocity rank obstruction; I30 still OPEN}}
\]

G839 does **not** prove the missing I30 power saving. It does two things that materially sharpen the route.

First, it gives the precise theorem-facing reciprocity datum that avoids G793's phase-erasure defect: the common DFI variables `q,r,d`, the physical base frequency `k`, both repaired character/cusp packets, and the exact common-`k` one-count are kept inside **one nonseparable pair test before positivity**.

Second, it proves an exact rank/nuclear-norm obstruction showing why the currently published Humphries–Yang and Yang scalar reciprocity identities cannot be turned into the needed pair estimate merely by finite linearity, local scalar test-function flexibility, Fourier projection, or entrywise/matrix extension.

On one fixed `q,d,k` and repaired-label slice, the common-`r` tensor is

\[
D_{q,d}=\frac1q\operatorname{diag}\big(e_q(-rd)\big)_{r\in(\mathbb Z/q\mathbb Z)^\times}.
\tag{0.1}
\]

Writing \(m=\varphi(q)\), one has exactly

\[
\boxed{
\operatorname{rank}D_{q,d}=m,
\qquad
\|D_{q,d}\|_{\rm op}=q^{-1},
\qquad
\|D_{q,d}\|_{\rm HS}=\frac{\sqrt m}{q},
\qquad
\|D_{q,d}\|_*=\frac{m}{q}.
}
\tag{0.2}
\]

Consequently every scalar rank-one decomposition

\[
D_{q,d}=\sum_{j=1}^{J}a_jb_j^*
\]

satisfies

\[
\boxed{
J\ge \varphi(q),
\qquad
\sum_j\|a_j\|_2\|b_j\|_2\ge \frac{\varphi(q)}q=q^{o(1)}.
}
\tag{0.3}
\]

Thus scalar/projective control sees power-size `1`, while a genuinely coherent operator endpoint can see the `q^{-1}` channel scale. At the top DFI range `q~Q=P^(1/2+o(1))`, scalarization can therefore erase exactly the full `P^(-1/2)` DFI-channel gain which G792 identified as the largest plausible first half of the missing I30 saving.

The exact cyclic Fourier repair does not help:

\[
\boxed{
D_{q,d}(r,r')
=
\frac1{q^2}\sum_{s\bmod q}
 e_q((s-d)r)e_q(-sr').
}
\tag{0.4}
\]

It is merely a `q`-channel scalar decomposition whose total projective cost is exactly \(\varphi(q)/q\), i.e. the nuclear norm in (0.2).

Hence the current scalar reciprocity formulas can be summed **algebraically** without loss, but their published scalar estimates do not yield the required coherent bound. Any attempt to retain cancellation across the transformed scalar summands must prove a new joint estimate on that sum; that is already the missing **pair/operator-valued reciprocity theorem**.

The physical I30 ledger remains

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\tag{0.5}
\]

so the analytic deficit remains

\[
\boxed{P^{1/2+2\delta}}.
\tag{0.6}
\]

At `Q=P^(1/2+o(1))`, even an ideal coherent common-`r` gain `Q^{-1}` still leaves a required transverse/common-`k` gain `P^(-2 delta+o(1))`. No audited current theorem supplies that endpoint.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Fixed-target and chronology fences

Throughout, `N` is one fixed adversarial even integer. No averaging over targets is used as a positive substitute.

The I30 core is already downstream of inherited positive second-moment operations. Accordingly:

- no Mobius sign erased upstream is reused;
- no `kappa` sign erased upstream is reused;
- no root-number sign erased upstream is reused;
- the still-live additive DFI factor `e_q(-rd)` is retained as current geometric data;
- the physical common-base `k` is counted once through the frozen G792 projector, not through a later multiplicity restoration.

Frozen/hash-valid inputs used here are G649, G792 and G793. G837 and G838 had no output at the time of the audit and were not used even provisionally.

---

## 2. The required nonseparable pair test

Let

\[
\lambda_+=(\chi_+,\mathfrak a_+,\text{spectral type},\text{local data},\ldots),
\qquad
\lambda_-=(\chi_-,\mathfrak a_-,\text{spectral type},\text{local data},\ldots)
\]

denote the **complete repaired one-side labels**. These labels include, rather than suppress,

- exact Gauss-character coefficients;
- character-wise levels `S_+ d_{chi_+}` and `S_- d_{chi_-}`;
- moving generalized cusp labels;
- source widths `w_{chi_+}`, `w_{chi_-}`;
- exact source normalizations such as the inherited `sqrt(w_chi)` factors;
- Maaß, holomorphic and Eisenstein sectors;
- localizers and inherited gcd restrictions.

Write

\[
f^+_{q,r,d,k,\lambda_+,\xi},
\qquad
f^-_{q,r,d,k,\lambda_-,\xi}
\]

for the exact one-side test/operator features in one auxiliary transform fiber `xi`. Their material Fourier indices are, respectively,

\[
w_{\chi_+}k,
\qquad
w_{\chi_-}k.
\]

For \(g_\lambda=(w_{\chi_+},w_{\chi_-})\), let `Pi_{g_lambda}` be the exact norm-one skew/common-base projector constructed in frozen G792, and let

\[
\boldsymbol\Pi=\bigoplus_{\lambda_+,\lambda_-}\Pi_{g_\lambda}.
\]

The correct reciprocity input is then the pair tensor/operator

\[
\boxed{
\mathscr F^{\rm pair}_{q,d,\xi}
=
\frac1q\sum_{r\bmod q}^{*}e_q(-rd)\,
\boldsymbol\Pi
\left[
\bigoplus_{\lambda_+,\lambda_-}
\sum_k C_{q,r,d,k,\lambda_+,\lambda_-,\xi}
\,f^+_{q,r,d,k,\lambda_+,\xi}\boxtimes
f^-_{q,r,d,k,\lambda_-,\xi}
\right].
}
\tag{2.1}
\]

Here `C` denotes the remaining exact inherited scalar weight; it is not replaced by its absolute value.

Equation (2.1) has the properties G839 required:

1. `q,r,d,k` are all inside the same kernel;
2. the two repaired character/cusp packets remain inside the same kernel;
3. the DFI phase is present before positivity;
4. the physical base `k` is counted once;
5. the datum is not a pure tensor between the plus and minus spectral sides.

A true pair reciprocity theorem would transform (2.1) as **one datum** and only afterwards introduce whatever positivity is needed for an estimate.

This is the essential repair demanded by G793.

---

## 3. Exact common-`r` rank/norm theorem

The obstruction to current scalar reciprocity already appears after restricting (2.1) to one fixed `q,d,k`, one auxiliary fiber, and one repaired label pair. Thus adding the other labels cannot remove it.

Let

\[
R_q=(\mathbb Z/q\mathbb Z)^\times,
\qquad m=|R_q|=\varphi(q),
\]

and let \((e_r)_{r\in R_q}\) be an orthonormal channel basis. Define

\[
D_{q,d}
=
\frac1q\sum_{r\in R_q}e_q(-rd)e_re_r^*.
\tag{3.1}
\]

### Theorem 3.1

For every `q>=2` and every `d`,

\[
\operatorname{rank}D_{q,d}=\varphi(q),
\tag{3.2}
\]

and all nonzero singular values are exactly `1/q`. Hence

\[
\boxed{
\|D_{q,d}\|_{\rm op}=\frac1q,
\quad
\|D_{q,d}\|_{\rm HS}=\frac{\sqrt{\varphi(q)}}q,
\quad
\|D_{q,d}\|_*=\frac{\varphi(q)}q.
}
\tag{3.3}
\]

Moreover, if

\[
D_{q,d}=\sum_{j=1}^{J}a_jb_j^*
\tag{3.4}
\]

is any decomposition into scalar rank-one tensors, then

\[
\boxed{
J\ge\varphi(q),
\qquad
\sum_{j=1}^{J}\|a_j\|_2\|b_j\|_2
\ge\frac{\varphi(q)}q.
}
\tag{3.5}
\]

### Proof

Every diagonal entry in (3.1) has modulus `1/q`, so the matrix has exactly `m` nonzero diagonal entries and therefore rank `m`. Since it is diagonal normal, its singular values are the absolute values of the diagonal entries, namely `1/q`. This gives (3.3).

A sum of `J` rank-one matrices has rank at most `J`, so (3.4) implies `J>=m`.

For the second inequality, the nuclear norm is subadditive and the nuclear norm of a rank-one matrix `ab^*` is `||a||_2 ||b||_2`. Thus

\[
\frac{m}{q}=\|D_{q,d}\|_*
\le
\sum_j\|a_jb_j^*\|_*
=
\sum_j\|a_j\|_2\|b_j\|_2.
\]

This proves (3.5). \(\square\)

**Classification:** `proved_lemma`.

### Power meaning

Uniformly in `q`,

\[
\frac{\varphi(q)}q=q^{o(1)}
\]

for the power ledger. Therefore a scalar/projective estimate on the exact diagonal is power-size `1`, whereas an operator-sensitive pair estimate can retain the `q^{-1}` scale and a Hilbert-space estimate can at least see the `q^{-1/2+o(1)}` scale.

This is the quantitative distinction that an entrywise reciprocity loses.

---

## 4. Fourier projection is exactly the same obstruction

One natural attempt is to impose the common `r` diagonal by an auxiliary cyclic Fourier variable. Orthogonality gives

\[
\mathbf 1_{r=r'}
=
\frac1q\sum_{s\bmod q}e_q(s(r-r')).
\tag{4.1}
\]

Therefore

\[
\boxed{
D_{q,d}(r,r')
=
\frac1{q^2}\sum_{s\bmod q}
 e_q((s-d)r)e_q(-sr').
}
\tag{4.2}
\]

This looks like a family of scalar separable tests and is exactly the natural repair one would try inside local additive/unipotent data.

But each of the `q` rank-one terms in (4.2) may be normalized with both vectors having norm `sqrt(m)/q`. Hence their total projective cost is

\[
q\left(\frac{\sqrt m}{q}\right)^2
=\frac mq
=\|D_{q,d}\|_*.
\tag{4.3}
\]

So cyclic Fourier projection is **optimal as a scalar decomposition and still power-neutral**. It does not compress the pair channel.

**Classification:** `proved_lemma`.

---

## 5. Humphries–Yang 2026: what the current theorem actually accepts

Primary source inspected directly:

`outputs/G713/sources/hy2606/GL_2x_GL_2.tex`, SHA-256
`1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca`.

The source is Peter Humphries and Liyang Yang, *Rankin--Selberg Subconvexity via Spectral Reciprocity*, arXiv:2606.11451. The current arXiv record was checked on 2026-09-01 and showed no withdrawal/correction marker.

The relevant primary-source facts are:

- Section 3 fixes unitary Hecke characters, one cuspidal representation `pi'`, two `K`-finite scalar vectors `phi_1,phi_2` in `pi'`, and scalar Schwartz--Bruhat functions `Phi_1,Phi_2`.
- The regularized reciprocity comes from two expansions of
  \[
  \langle \phi_1E_1(\cdot,s_1),\phi_2E_2(\cdot,\overline{s_2})\rangle.
  \]
- Theorem `thmA` is a scalar meromorphic reciprocity identity.
- Section 4's amplifier consists of scalar Hecke translates with scalar coefficients `alpha_v`.
- The local theory is flexible: the proof uses additive characters, Fourier transforms, unipotent integrals, Whittaker functions and Gauss sums.

That local flexibility is real, but it does not change the global input category. The current theorem does **not** state an identity or norm estimate for an arbitrary operator on an auxiliary common-`r` pair space, nor for two independently moving repaired I30 spectra.

### Exact interface test

One can certainly insert `r`-dependent scalar translates/test functions and sum the resulting reciprocity identities. But if the exact common-`r` selector is constructed from separated scalar slots, Theorem 3.1 forces separation rank at least `phi(q)`, and every termwise scalar estimate sees the projective cost at least `phi(q)/q`.

Finite linearity itself is harmless. The decisive point is this:

\[
\boxed{
\text{to retain cancellation after scalar reciprocity, one needs a new bound for the correlated sum of the dual scalar outputs.}
}
\tag{5.1}
\]

Such a bound is no longer a black-box use of Humphries–Yang; it is precisely the new pair/operator-valued reciprocity theorem G839 is seeking.

There is a second mismatch. Humphries–Yang treats `pi'` as fixed data while another automorphic spectrum is expanded. The repaired I30 packet has two independently moving character/cusp families. Restoring the second family externally is not known to be power-neutral at the required endpoint.

**Decision:** current Humphries–Yang is a valuable model for conductor-aware local reciprocity, but it does not presently supply the I30 pair norm.

---

## 6. Yang symmetric `4=2+2` reciprocity is closer, but still scalar-separated

Primary source inspected directly:

`outputs/G305/sources/yang/ScP_for_GL_2.tex`, SHA-256
`3f722a2558e61e9d08f87dc192bd7b2d52772705839568653655d0ff5ca5e350`.

This is Liyang Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*, arXiv:2607.04476. The current arXiv record was checked on 2026-09-01 and showed no withdrawal/correction marker.

Theorem `thmA` is genuinely interesting for I30 because:

- its architecture is symmetric `4=2+2`;
- the resulting spectral fourth moment is nonnegative;
- amplification produces square-level conductors;
- the paper exploits refined local test functions in a relative-trace framework.

However, the automorphic datum still consists of four **separate scalar** Schwartz--Bruhat functions `Phi_j` and compatible characters. It is not an arbitrary nonseparable pair operator.

An exact four-way common-`r` diagonal tensor has the same rank obstruction: flatten it as the first `r` slot versus the other three. Its nonzero rows have disjoint support, so the flattening rank is `phi(q)`. Thus adding scalar slots does not make the common diagonal bounded separation rank.

A successful Yang-style implementation would therefore have to enlarge the theorem's test category itself so that a common-`r` projector lives inside one local/global operator before the spectral positivity step.

**Decision:** promising design language, no current positive I30 attachment.

---

## 7. Why additive/unipotent local data do not by themselves solve the problem

Both audited sources contain genuine additive Fourier structure. This suggests trying to encode `e_q(-rd)` as a local unipotent translate or an additive character in a Schwartz test function.

There are three cases.

1. **Put the phase on only one scalar side.** Then the other spectrum does not carry the same `r`, so the physical common-`r` condition has been lost.
2. **Superpose `r` on both scalar sides.** Expansion creates all cross pairs `(r,r')`; exact recovery of the diagonal requires the Fourier projector (4.1), hence the full rank/projective cost of Theorem 3.1.
3. **Apply positivity/PSD covering first.** G793 proves that a phase living only in scalar cover coefficients is erased exactly, after which common-`r` cancellation may not be reused.

Therefore additive local flexibility becomes useful only if the reciprocity identity itself is upgraded to act on a pair-valued local test space in which the diagonal projector is an operator, not a later scalar sum.

---

## 8. Quantitative implication for the I30 wall

Frozen G649 gives

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}.
\]

Thus the deficit is

\[
P^{1/2+2\delta}.
\tag{8.1}
\]

Frozen G792 shows that at the top DFI scale

\[
Q=P^{1/2+o(1)},
\]

even an ideal full common-`r` channel saving `Q^{-1}` accounts only for

\[
P^{-1/2+o(1)},
\]

leaving the further transverse/common-`k` factor

\[
P^{-2\delta+o(1)}.
\tag{8.2}
\]

Theorem 3.1 now explains exactly why a scalar reciprocity decomposition is inadequate: its natural projective norm is larger than the coherent operator norm by

\[
\frac{\varphi(q)/q}{1/q}=\varphi(q)=q^{1-o(1)}.
\tag{8.3}
\]

At `q~P^(1/2)`, this can erase the entire `P^(1/2)` first-stage channel gain before one even confronts (8.2).

So the required successor is not merely “apply spectral reciprocity before Cauchy.” It must prove a **pair-nonseparable operator endpoint**.

A top-scale sufficient form is schematically

\[
\boxed{
J_{Q}^{\rm pair,off}
\ll
Q^{-1}P^{-2\delta+o(1)}J_Q^{\rm sep},
\qquad Q=P^{1/2+o(1)},
}
\tag{8.4}
\]

with a corresponding uniform dyadic statement away from the top scale, and with every source/restoration factor already included.

No theorem audited in G839 proves (8.4).

---

## 9. What a viable Humphries–Yang-style successor must change

A viable new theorem may still be inspired by the two audited reciprocity frameworks, but it must change the test category in a concrete way.

It must accept a local/global datum whose finite-place component contains, as an operator,

\[
\frac1q\sum_{r\bmod q}^{*}e_q(-rd)P_r^+\boxtimes P_r^-
\tag{9.1}
\]

rather than accepting the `P_r^+` and `P_r^-` only after scalar separation. The same datum must carry the blockwise skew projector that enforces the physical common base `k` for the moving widths.

The desired reciprocity transform must then control the image in an operator/Hilbert norm sensitive to the coherent diagonal, not solely through the projective/nuclear norm of a separated expansion.

Finally, the theorem must be uniform over the repaired character-wise levels, generalized cusps and all three spectral types, and it must keep fixed `N` throughout.

This is a precise theorem specification, not a theorem currently available in the literature checked here.

---

## 10. Decision table

| Question | G839 decision |
|---|---|
| construct a kernel containing `q,r,d,k` and repaired labels before positivity | **YES — (2.1), using frozen G792 one-count projector** |
| kernel is genuinely pair-nonseparable | **YES** |
| DFI phase survives into the proposed reciprocity input | **YES** |
| physical Mobius/kappa/root-number signs are illegally reused | **NO** |
| current HY local test functions have additive/Fourier flexibility | **YES / primary source** |
| current HY theorem accepts an arbitrary pair operator | **NO** |
| current HY theorem moves both repaired I30 spectra simultaneously | **NO** |
| exact common-`r` scalar separation rank can be `O(1)` | **NO; at least `phi(q)`** |
| cyclic Fourier projection compresses this rank at power scale | **NO; projective cost exactly `phi(q)/q`** |
| finite linearity of scalar reciprocity itself is invalid | **NO; algebraic summation is legal** |
| published scalar estimates retain coherent cancellation across that sum | **NO theorem identified** |
| G793 matrix/Schur extension repairs the loss | **NO** |
| Yang symmetric 4-slot reciprocity already supplies pair operator input | **NO** |
| scalar entrywise HY/Yang attachment closes I30 | **FAIL** |
| task produced a sharper viable successor theorem specification | **YES / PASS_WITH_REPAIR** |
| missing `P^(1/2+2delta)` obtained | **NO** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 11. Finite diagnostic

`outputs/G839/checker.py` is dependency-free. For every `2<=q<=30` it checks the exact identity (4.2) on all unit residues and all `d`, together with the singular-value/projective-cost ledger encoded analytically in the script.

Saved output:

```text
G839 checker PASS
q range: 2..30
max Fourier diagonal reconstruction error: 5.551115123125783e-17
verified: rank/singular-value/projective-cost formulas analytically encoded
```

The finite computation is diagnostic only. The rank and norm claims are proved exactly in Sections 3–4.

---

## 12. Provenance

Project inputs inspected directly:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
e4c7a922654b765879a7a366e4ab2d7836fdd7ba3f3446bcbfd728671bb24cfe  tasks/G839.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
```

Primary sources inspected directly:

```text
1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca  outputs/G713/sources/hy2606/GL_2x_GL_2.tex
3f722a2558e61e9d08f87dc192bd7b2d52772705839568653655d0ff5ca5e350  outputs/G305/sources/yang/ScP_for_GL_2.tex
```

Current arXiv records for `2606.11451` and `2607.04476` were checked on 2026-09-01; no withdrawal/correction marker was found. No withdrawn/corrected theorem is used positively.

No target averaging. No Lean/lake. No push. G839 writes only under `outputs/G839`.

---

## Bottom line

The Humphries–Yang idea is not dead, but the usable version is now much more specific than “apply reciprocity before Cauchy.”

The exact I30 common-`r` phase is a rank-`phi(q)` diagonal pair operator. Its coherent operator scale is `q^{-1}`, while every separated scalar realization has projective cost at least `phi(q)/q`, and the obvious cyclic Fourier realization attains that lower bound exactly. Therefore scalarizing the pair datum can throw away the entire `q`-power that the DFI channel was supposed to contribute.

Current Humphries–Yang and Yang reciprocity formulas are scalar identities with flexible local data; they do not provide the missing joint operator estimate. To use them successfully one must first prove a new reciprocity theorem whose **input itself** is the nonseparable common-`r`, common-`k`, repaired-label operator (2.1), and whose analytic endpoint sees an operator/Hilbert norm before positivity.

Even such a theorem must still recover the extra top-scale `P^(2 delta)` transverse/common-`k` gain after ideal DFI-channel orthogonality.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
