# G950 TRACE

Date: 2026-09-01
Task: attach the actual repaired I30 h-weight to G888 discriminant Bessel.
Durable child: `goldbach-g950-260901`
Logical session: `s_8a31c5c9115a35054d0c1276`

## 1. Dependency gate

Read task `tasks/G950.md`, prompt, Wave36 manifest and `00_RESEARCH_PROTOCOL.md`.

Frozen/hash-valid inputs used positively:

- G582 — first physical Poisson / exact `W_{a,b}(k)` provenance.
- G616, G624 — sparse `k` and large `(A,k)` exceptional-set deletions.
- G649 — coefficient-preserving DFI block with common `q,r,d,k` and smooth transform fiber `xi`.
- G684 — exact repaired character/cusp identity, width `w_chi`, matched material dilation and Bessel-scale invariance.
- G743, G748, G749 — repaired normalization/common-q chronology.
- G792 — common-base one-count and nonseparable positive pair trace; physical energy diagonal in common `k` after transverse Parseval.
- G837 — q-coherent Hilbert-valued Bessel after legal product-character `r` transform.
- G838 — exact common-`k` quadratic-discriminant transform.
- G886 — repaired discriminant map: `r,r'` are scalar coefficients, fixed-cusp root restrictions, coherent cusp recombination, width cancellation.
- G887 — exact combination of q-Bessel with downstream discriminant vector; top residual target `P^{-2delta}`.
- G888 — complete-discriminant Bessel lemma and sampled-discriminant power ledger.

G949 had no output directory at the initial gate and again during G950 completion; it was not used.

No target averaging. I30 is already downstream of inherited positivity; no erased physical Mobius/kappa/root-number sign was reused.

## 2. First pass: identify the unresolved interface

G888 requires common or low-complexity `h` coefficients across the discriminant family. G838 only wrote a schematic `widehat W(hK/C)` and did not certify that the **actual** physical `W` remains coherent after DFI and repaired cusp normalization.

The initial concern was that `V^pm_{d,k,q,xi}` or repaired cusp labels might create arbitrary `h` coding.

## 3. Exact physical k-weight provenance

G582 gives, for `L=ab`, the exact reciprocity/Poisson identity

`sum_C Phi(C/P) e_L(B Cbar) = (P/L) sum_k widehat Phi(kP/L) S(B,k;L)`

once the smooth Archimedean reciprocity phase is folded into the compact dyadic profile `Phi`.

Therefore the literal material coefficient is

`W_z(k)=widehat Phi_z(k/K_z)`, `K_z=L/P~P`.

G582 explicitly states that the reciprocity Archimedean factor has only inherited `P^{o(1)}` smooth variation. The physical dyadic localizers are compact smooth profiles.

## 4. Energy chronology and double Fourier transform

The physical energy is diagonal in the same common material `k`. Consequently one pair/orbit state carries

`Omega_z(k)=W_{1,z}(k) conjugate(W_{2,z}(k))`.

On a common `K_0~P`, write

`W_i(K_0 t)=widehat Phi_i(lambda_i t)`, `lambda_i~1`.

Fourier transform in the normalized material frequency gives, up to Fourier sign,

`B_z = (lambda_1^{-1} Phi_1(. / lambda_1)) * (lambda_2^{-1} tilde Phi_2(. / lambda_2))`.

This is the key G950 identity. Since both physical `Phi_i` have fixed compact support, `B_z` has fixed compact support and uniform fixed-order `P^{o(1)}` derivative bounds.

The finite diagnostic later checked the discrete analogue: inverse DFT of `DFT(phi)*conjugate(DFT(psi))` equals the cyclic correlation of `phi,psi` to numerical roundoff.

## 5. Repaired cusp/width audit

G684: `k -> w_chi k` is accompanied by `c -> sqrt(w_chi)c`, leaving the Bessel argument unchanged.

G886/G887 sharpen:

- material Fourier denominator returns to ordinary `M=sc`; no `Mw_chi` inflation;
- `r,r'` occur only in Gauss/product-character scalars on a fixed repaired orbit;
- fixed cusp numerator gives an affine restricted root selector;
- coherent complete cusp recombination restores the full quadratic-discriminant kernel.

Conclusion: cusp arithmetic must remain in the character/discriminant kernel; it is not an independent `h` weight. Shape-level `h` coherence survives the repair.

## 6. Sparse-trim repair

G649's hostile hard region records `|k|>P^{3/4-eta}` and small frequency gcd collars. Encoding these restrictions as hard indicators inside `W(k)` would artificially create a rough profile and invalidate the clean Fourier-convolution structure.

Frozen G616/G624 independently prove that any selected `k` set of cardinality at most `P^{3/4-eta}` is subcritical, including the small-`|k|` and large-`(A,k)` exceptional sets.

Therefore the source-legal chronology is:

1. delete sparse exceptional `k` sets by G616/G624;
2. retain the full smooth physical Poisson weight on the theorem-facing common-`k` trace;
3. perform the G838/G888 discriminant transform.

No sharp artificial mask is inserted into the smooth weight.

## 7. Literal h-vector

On one clean top `O x O` orbital state `z`, after coherent cusp recombination,

`T_z^full = K_0 sum_h b_z(h) chi_{C_z}(h^2-Delta_z)`

with

`b_z(h)=B_z(h/H_z)`, `H_z=C_z/K_0~P`.

Because `B_z` has fixed compact support, the actual `h` interval has length `O(P)`, exactly inside the G888 hypothesis. There is no long tail requiring a new completion theorem.

## 8. Low-complexity theorem

Fix one conductor and one dyadic `H_z~H_0`. Put `theta_z=H_0/H_z~1` and `F_z(x)=B_z(theta_z x)`.

For every fixed derivative order `J`,

`||F_z^(J)||_infty <= P^{o(1)}`

uniformly in `q,d,xi` and coherent repaired labels.

For arbitrary fixed `epsilon,A>0`:

- partition the fixed normalized support into `M=ceil(P^{epsilon/2})` intervals;
- use Taylor polynomials of fixed degree `J-1` on each interval;
- choose `J=J(A,epsilon)` so that `P^{o(1)} M^{-J}` is power-small even after the `O(P)` discrete `h` points are counted.

This gives a common state-independent subspace of dimension `<=P^epsilon` and `l2` error `<=P^{-A}`.

No regularity in the state variable itself is assumed. The states may move adversarially with `q,d`; only their exact physical `h` profiles are confined to the common smooth class.

## 9. Moving-vector G888 extension

G888 is equivalent to the Gram-operator bound

`||(1/C) sum_Delta v_Delta v_Delta^*|| <= P^{o(1)}`,

where `v_Delta(h)=chi_C(h^2-Delta)`.

If all state vectors lie in a common `R`-dimensional subspace `V`, `||b_z||<=B`, and each discriminant has at most `mu` states, then

`sum_z |<b_z,v_Delta_z>|^2 <= mu B^2 sum_Delta ||P_V v_Delta||^2`

`<= mu C R P^{o(1)} B^2`.

This proves the robust moving-vector discriminant Bessel theorem. The G950 approximation has `R<=P^epsilon`; power-small approximation errors are negligible after choosing `A` beyond the fixed restoration budget.

## 10. Power ledger

Pointwise Cauchy on a norm-dyadic state family has energy `|Z| H B^2`.

G950/G888 gives `mu C R P^{o(1)} B^2`.

Relative factor:

`mu C R/(|Z|H) P^{o(1)}`.

At top `C=P^2`, `H=P`, if effective discriminant distinctness is

`|Z|/mu >= P^(1+2delta+eta)`

and `R<=P^epsilon` with `epsilon<eta`, then the relative factor is

`P^(-2delta-(eta-epsilon)+o(1))`,

strictly stronger than the needed `P^{-2delta}`.

A fully transverse family `|Z|/mu~P^2` gives `P^{-1+epsilon}`, far more than required for `delta<1/4`.

## 11. Remaining obstruction

G950 does not prove the physical distinctness hypothesis.

Frozen G886/G887 make the bookkeeping stricter than G888's initial heuristic: `r,r'` do **not** move the repaired discriminant on a fixed orbital cell, so they cannot be counted as discriminant entropy after the G837/G887 product-character transform consumes them.

The remaining theorem must use genuine moving `d`/orbital/conductor data and handle moving `C`. This is a discriminant/conductor transversality problem, not a weight-coherence problem.

## 12. Finite diagnostics

A temporary Python diagnostic checked:

- double-Fourier/correlation identity, max numerical error `<2e-14`;
- G888 prime correlation formula for `p=5,7,11`, exact max error `0`;
- exponent examples `(delta,eta,epsilon)=(0.20,0.08,0.03)` and `(0.24,0.04,0.01)` beat the required `-2delta` exponent.

A permanent `outputs/G950/CHECKER.py` reproduces these tests.

## 13. External-source status

No new external theorem is invoked positively in G950. Primary/current generalized-cusp source checks are inherited through frozen G684/G886/G887. G950's new content is elementary Fourier algebra, smooth approximation, and a finite-dimensional Hilbert-space consequence of frozen G888.

No Lean/lake. No push. Writes only under `outputs/G950`.
