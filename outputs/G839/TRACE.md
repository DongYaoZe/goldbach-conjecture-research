# G839 TRACE — Humphries–Yang style pair reciprocity with coherent DFI phase

Date: 2026-09-01

## Task fence

Target is one fixed adversarial even integer `N`. No averaging over Goldbach targets is introduced.

The I30 object is already downstream of inherited positive second-moment steps. Therefore no physical Mobius, kappa, or root-number sign erased upstream is reused here. The still-live DFI additive phase `e_q(-rd)` is treated as part of the current pair geometry and is preserved until the proposed pair-reciprocity interface. The exact common-base `k` one-count is inherited only from the frozen G792 skew projector, not recreated by a multiplicity argument.

G837 and G838 had no output when checked and were not used. Frozen/hash-valid inputs used were G649, G792, and G793.

## Frozen upstream inputs checked

- `outputs/G649/RESULT.md`, SHA-256 `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`, read-only. This gives the hostile-certified I30 energy ledger
  `E_raw = P^(6+o(1))`, target `P^(11/2-2 delta+o(1))`, hence deficit `P^(1/2+2 delta)`.
- `outputs/G792/RESULT.md`, SHA-256 `de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1`, read-only. This gives the exact norm-one skew projector for common `k` and the nonseparable DFI pair test `q^{-1} sum_r^* e_q(-rd) f_r^+ boxtimes f_r^-`, with positivity introduced only by the pair convolution square.
- `outputs/G793/RESULT.md`, SHA-256 `94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee`, read-only. This proves the complete-bounded Schur obstruction and the phase-erasure obstruction for PSD covers. Therefore an entrywise matrix extension is not counted as a solution.

## Primary-source audit: Humphries–Yang 2026

Local primary source inspected directly:

`outputs/G713/sources/hy2606/GL_2x_GL_2.tex`

SHA-256 `1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca`.

The paper is Peter Humphries and Liyang Yang, *Rankin--Selberg Subconvexity via Spectral Reciprocity*, arXiv:2606.11451. The current arXiv record was checked on 2026-09-01; no withdrawal/correction marker was found.

Direct source facts used:

1. Section 3 starts from fixed scalar automorphic data: unitary Hecke characters, a fixed cuspidal representation `pi'`, two `K`-finite vectors `phi_1,phi_2` in `pi'`, and two scalar Schwartz--Bruhat functions `Phi_1,Phi_2`.
2. The reciprocity is obtained from two expansions of the single scalar inner product
   `<phi_1 E_1(.,s_1), phi_2 E_2(.,bar s_2)>`.
3. Theorem `thmA` is a meromorphic scalar identity between twisted and dual spectral moments.
4. The amplification data use scalar coefficients `alpha_v` and finite scalar Hecke translates.
5. The local calculations do contain additive characters, Whittaker integrals, Fourier transforms, Gauss sums, and unipotent integration. Thus there is genuine local phase flexibility, but the theorem's global input remains separate scalar data rather than an arbitrary operator on a pair auxiliary space.
6. One spectral family in the twisted/dual expansions is moving while the auxiliary `pi'` datum is fixed. The repaired I30 packet has two independently moving character/cusp spectral families.

## Primary-source audit: Yang symmetric reciprocity 2026

Local primary source inspected directly:

`outputs/G305/sources/yang/ScP_for_GL_2.tex`

SHA-256 `3f722a2558e61e9d08f87dc192bd7b2d52772705839568653655d0ff5ca5e350`.

Paper: Liyang Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform Subconvexity*, arXiv:2607.04476. The current arXiv record was checked on 2026-09-01; no withdrawal/correction marker was found.

Direct source facts used:

1. The basic structure is the symmetric `4=2+2` regularization of a product of four Eisenstein-series slots.
2. The automorphic datum consists of compatible Hecke characters and four scalar Schwartz--Bruhat functions `Phi_j`.
3. Theorem `thmA` gives a scalar symmetric reciprocity identity for twisted fourth moments plus explicit correction terms.
4. The source emphasizes nonnegative spectral fourth moments, square-level conductors after amplification, and refined local test functions. This is closer in spirit to I30 than a one-sided scalar moment, but the published theorem still does not accept an arbitrary common-`r` pair operator with two independently moving repaired I30 spectra.

## Construction of the theorem-facing pair test

Let `lambda_+` and `lambda_-` denote complete repaired one-side labels. They include the character, generalized cusp, spectral type, character-wise level, source normalization, local masks, and any auxiliary transform labels. Let `w_+`, `w_-` be their Fourier widths and let `g=(w_+,w_-)`.

For each fixed `(q,r,d,k,lambda_+,lambda_-,xi)` write

`f^+_{q,r,d,k,lambda_+,xi}` and `f^-_{q,r,d,k,lambda_-,xi}`

for the exact one-side test/operator features, with Fourier indices `w_+ k` and `w_- k`. No source normalization is divided out.

Define the coherent pair test schematically by

`F_{q,d,xi}^{pair} = q^{-1} sum_{r mod q}^* e_q(-rd)  boldPi [ direct_sum_{lambda_+,lambda_-} sum_k C_{...} f^+_{...} boxtimes f^-_{...} ]`,

where `boldPi` is the direct-sum G792 skew/common-base projector. This object contains `q,r,d,k`, both repaired label packets, and the exact DFI phase before positivity. It is not a pure tensor in the two spectral sides.

A useful pair reciprocity theorem would have to accept this whole operator/tensor as one datum and transform it before taking a PSD cover or separate one-side norm.

## New exact obstruction: common-r diagonal tensor rank

Restrict to one fixed `q,d,k` and one repaired label slice. Let `R=(Z/qZ)^x`, `m=phi(q)`, and assume the `r` channels are represented independently. The normalized common-r coefficient matrix is

`D_{q,d} = q^{-1} diag(e_q(-rd))_{r in R}`.

Every diagonal entry is nonzero, so

`rank(D_{q,d}) = m`.

Its singular values are all `1/q`, hence

- operator norm `||D||_op = 1/q`;
- Hilbert--Schmidt norm `||D||_HS = sqrt(m)/q`;
- nuclear norm `||D||_* = m/q`.

For every rank-one scalar-test decomposition

`D = sum_{j=1}^J a_j b_j^*`,

rank gives `J >= m`, while nuclear-norm subadditivity gives the stronger coefficient-cost certificate

`sum_j ||a_j||_2 ||b_j||_2 >= ||D||_* = m/q`.

Since `m/q = q^{o(1)}` in the power-counting sense, scalar projective control is power-size `1`, whereas the coherent operator scale is `q^{-1}` and the Hilbert scale is about `q^{-1/2}`.

This is not an artifact of a bad decomposition. The exact cyclic Fourier projection

`1_{r=r'} = q^{-1} sum_{s mod q} e_q(s(r-r'))`

gives

`D(r,r') = q^{-2} sum_{s mod q} e_q((s-d)r) e_q(-s r')`,

which is a legal scalar rank-one decomposition, but its total projective cost is exactly `m/q`, equal to the nuclear norm. Thus introducing an auxiliary Fourier channel `s` merely rewrites the same rank obstruction.

## Consequence for current scalar reciprocity formulas

Finite linearity permits summing many Humphries--Yang or Yang scalar identities exactly. That algebra itself costs nothing. The loss appears when one tries to obtain an estimate from the currently published scalar endpoints: treating the separated terms individually controls the projective/nuclear size `m/q`, not the coherent pair-operator size `1/q`.

Therefore the current scalar identities do not, as black boxes, transfer the full common-`r` DFI gain. To recover cancellation after summing the dual scalar identities one would have to prove a new joint estimate for their correlated sum. That new joint estimate is precisely an operator-valued/pair reciprocity theorem, not an existing scalar theorem applied entrywise.

Local additive/unipotent flexibility does not remove this issue. Superposing `r` translates in two scalar slots creates all cross pairs `(r,r')`. Exact projection to the common diagonal requires the cyclic projector above or an equivalent auxiliary space of rank at least `phi(q)`. Putting `e_q(-rd)` merely in a coefficient and then applying a phase-blind positive cover is forbidden by G793.

The Yang four-slot symmetric formula has the same obstruction after flattening an exact four-way common-r diagonal tensor into one slot versus the other three: the flattening has rank `phi(q)`. Thus the extra scalar slots do not turn the desired diagonal into bounded separation rank.

## Quantitative endpoint

At top DFI scale `Q=P^(1/2+o(1))`, G792 identifies an ideal full common-r channel gain `Q^{-1}=P^(-1/2+o(1))`, after which an additional `P^(-2 delta+o(1))` transverse/common-k gain is still required.

The rank/nuclear certificate shows that scalarization before the estimate can lose the entire `Q^{-1}` channel gain at power scale. Hence current scalar HY/Yang reciprocity cannot by itself reach the I30 target.

A viable successor must establish a coherent estimate on the whole pair datum, schematically

`J_Q^{pair,off} <= Q^{-1} P^{-2 delta+o(1)} J_Q^{sep}`

at top scale (with the corresponding uniform dyadic formulation), while retaining all repaired labels and the fixed target. This is not supplied by either audited primary theorem.

## Finite diagnostic

`checker.py` verifies for every `2 <= q <= 30`:

- the exact cyclic Fourier reconstruction of the normalized diagonal DFI matrix;
- the analytic singular-value ledger encoded in the script;
- equality of the explicit Fourier decomposition's projective cost with `phi(q)/q`.

Output saved in `checker.txt`:

`G839 checker PASS`

Maximum numerical reconstruction error was `5.551115123125783e-17`.

The finite check is diagnostic only; the rank and norm statements above are exact proofs.

## Verdict reached

Direct current-theorem attachment: **FAIL**.

Task-level result: **PASS_WITH_REPAIR** in the sense that the correct pair-nonseparable theorem-facing datum is explicit and a sharp rank/nuclear obstruction pinpoints exactly why current scalar Humphries--Yang/Yang reciprocity cannot harvest the coherent DFI channel. A genuinely operator-valued pair reciprocity theorem remains a viable but unproved successor.

I30 remains OPEN. Goldbach remains OPEN.

## Completion checks

- `checker.py` passed on `q=2..30`.
- provenance hashes for `tasks/G839.md` and `00_RESEARCH_PROTOCOL.md` were rechecked and match RESULT.md.
- trailing-whitespace scan: none.
- `git diff --check -- outputs/G839`: clean (the directory is new/untracked in the shared working tree).
- Local Shell secret scan restricted to `outputs/G839/**/*`: no findings.
- Only `outputs/G839` was written by this child.
