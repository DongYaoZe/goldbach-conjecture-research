# G744 TRACE — I30 moving Schur-product Rankin–Selberg Gram large-sieve attack

Date: 2026-09-01
Logical LWS session: `s_aba7a9bf9890710a98020ce9`
Goal plan: `0bc31682755a478aa000165341519bfc`

## 0. Durable binding note

A new logical Goal session was started before substantive work. An initial legacy-date guess

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g744-260830 --session-id s_aba7a9bf9890710a98020ce9
```

returned `unknown child dispatch: goldbach-g744-260830`. I did not invent a replacement. A read-only `lws status --json` registry inspection then showed the actual pre-registered child id is `goldbach-g744-260831`, under the Wave-32 dispatch. The correct bind succeeded:

```text
goldbach-g744-260831 session=s_aba7a9bf9890710a98020ce9
```

No sibling output was modified.

## 1. Task / protocol read

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G744.md`, SHA-256 `ee2e1261a3fce4fec849f6a90fbf1ce3956925470e0599430af51b67c9063ffa`.

Constraints retained: fixed adversarial even target; no target averaging; no post-positive-norm sign reuse; preserve exact one-count; primary sources for positive literature use; no Lean/lake; no push; only `outputs/G744` is writable.

## 2. Certified / repaired ancestry read

Read:

- Route319, SHA `1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f`.
- Route344, SHA `21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941`.
- Route366, SHA `de60b9f415c5b500d6523fcc2d2c3e61edd58fd0c2392e1ad8feab0d00a47a8b`.
- G649, SHA `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`.
- G665, SHA `59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34`.
- G713, SHA `721b65e86d28c971678a49fa76334901e983c80bb377e1e4eab6ebc745e36098`.
- hostile audit G717, SHA `7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063`.

Key certified coordinates retained:

- physical energy `E_phys << P^(6+o(1))`;
- sufficient target `P^(11/2-2 delta+o(1))`;
- true physical missing gain `P^(1/2+2 delta)`;
- same-level / same-`b` diagonal `P^(5+o(1))`, subcritical for fixed `delta<1/4`;
- repaired character/cusp positive separation can create an artificial factor as large as `P^(1+o(1))`; this is not part of the physical deficit and must not be charged as intrinsic energy.

G717 typing repair retained: with different moving sets `I,J`, the pair-family Gram is literally `G_+ tensor G_-`; equivalently, after lifting both kernels to `I x J`, it is their Schur product. Unqualified `G_+ circ G_-` is ill-typed unless the common pair indexing is made explicit.

## 3. Primary-source audit

### Pascadi–Thorner

Used local primary TeX `outputs/G713/sources/V4_PascadiThorner_LargeSieve.tex`, SHA `4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb` through the frozen G713/G717 audit. Positive use is only the two-moving PSD Rankin–Selberg inequality. Their power-saving large sieve remains one moving family with a fixed partner and does not estimate the I30 pair Gram.

### Drappeau

Used local primary TeX `outputs/G56/drappeau_src/divtm-siegel.tex`, SHA `871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763` through the hostile G717 source audit. On the repaired character-wise cusp data, the large-sieve cusp factor gives `mu(a)=1/(S w_chi)`; with Fourier length `N ~ w_chi K`, the explicit `w_chi` cancels in the printed `N`-dependent factor, but the theorem is still for a fixed source cusp and does not jointly sum the coherent `(chi,u)` packet.

### Humphries–Yang 2026

Re-opened local primary TeX `outputs/G713/sources/hy2606/GL_2x_GL_2.tex`, SHA `1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca`.

Directly inspected Theorem `thmA`, Corollary `cor4.2`, and Theorem `thm4.4`. Theorem A is a regularized spectral reciprocity identity between twisted cusp/Eisenstein moments and dual constant/cusp/Eisenstein/residual moments for fixed automorphic input data. The amplification is built by Hecke translates indexed by an auxiliary prime set and coefficients `alpha_v`; it does not state a quadratic large sieve for two independently moving Route344 families with common `q,r,d,k`, character-wise levels, moving generalized cusps, and unequal `w_+ k,w_- k`.

Classification: primary-source theorem-shape mismatch, not a criticism of possible future adaptation.

### Hu–Petrow–Young 2026 generalized PBK

Checked the published Cambridge primary article, Forum Math. Sigma 14 (2026), e27, DOI `10.1017/fms.2026.10176`, and arXiv `2411.05672` on 2026-09-01. It develops a generalized one-PGL2 PBK/relative-trace formula with specified nonarchimedean local components and projection-type local operators. Theorem 1.23 gives the optimal one-family large sieve

`sum_{pi in F} |sum_{n<=X} a_n lambda_pi(n)|^2 << (|F|+X)(XqT)^eps ||a||_2^2`.

This confirms that sophisticated operator-valued local selection is available inside one PGL2 family, but it does not itself couple two independently moving spectra along a common Fourier index.

## 4. New abstract common-k Schur/Bessel lemma

Let `u_k in H_+`, `v_k in H_-` and define Gram matrices

`A_{kl}=<u_l,u_k>`, `B_{kl}=<v_l,v_k>`.

For the tensor feature `h_k=u_k tensor v_k`, the common-`k` Gram is `A circ B`. For finitely supported scalars `a_k`,

`|| sum_k a_k h_k ||^2 = a^*(A circ B)a`.

If `B` is PSD, choose a Gram factorization `B_{kl}=sum_j conjugate(b_{jk}) b_{jl}` and diagonal matrices `D_j=diag(b_{jk})`. Then

`A circ B = sum_j D_j^* A D_j`.

Hence

`||A circ B|| <= ||A|| max_k B_{kk}`,

and symmetrically

`||A circ B|| <= ||B|| max_k A_{kk}`.

Thus

`||A circ B|| <= min( ||A|| D_-, ||B|| D_+ )`,

where `D_+=sup_k ||u_k||^2`, `D_-=sup_k ||v_k||^2`.

This is a proved finite-dimensional/Hilbert-space lemma (by truncation for infinite sequences). It improves the naive product `||A||||B||` only if at least one side has a power-size gap between its full frame norm and its largest single-`k` column mass. Existing fixed-cusp one-family large sieves do not certify the needed gap `>=P^(1/2+2delta)` on the repaired I30 packet. Therefore “make Kuznetsov vector-valued” is not by itself a power-saving theorem.

## 5. Pair-family trace formula architecture

A product of two independent PBK/Kuznetsov formulas on `G x G` with a product test function simply reproduces the separated one-family constants. To retain common `k`, the natural relative-period geometry is diagonal/skew-diagonal in the unipotent variables.

If one has Fourier indices `n_+,n_-`, integrating the product along

`x -> (n(w_- x), n(w_+ x))`

selects

`n_+ w_- = n_- w_+`.

Writing `g=gcd(w_+,w_-)`, `w_+=g a`, `w_-=g b`, `(a,b)=1`, this relation gives `n_+=a t`, `n_-=b t`. The desired Route344 indices `n_+=w_+ k`, `n_-=w_- k` correspond to the subprogression `t=gk`. Therefore for `g>1` the bare skew-diagonal period admits extra proportional pairs and requires an additional congruence/projector enforcing `g|t`; this cannot be dropped without violating one-count.

Since `w_chi` itself varies with the coherent character packet, a global pair trace would need a coherent finite superposition/matrix of such local skew periods, not a positive Cauchy split over `(chi,u)`.

Classification: candidate architecture + exact Fourier-selection guardrail; no current source theorem attached.

## 6. Matrix-valued amplification / interpolation audit

- A separable amplifier `A_+ tensor A_-` factors and cannot create new common-`k` covariance; it reproduces separate-spectrum control.
- G713/G717's `p^2` rank obstruction means a genuinely pair-sensitive local channel must retain the rank-richer tensor feature space; it cannot be collapsed to one ordinary standard-RS rank-2 channel.
- HPY demonstrates powerful local projection operators for a one-PGL2 trace formula, but not a nonseparable pair-family amplifier.
- Interpolating only between already-critical coefficient-blind operator bounds cannot manufacture a new fixed power: log-convex/geometric interpolation stays between the endpoint exponents. A useful interpolation scheme therefore needs a genuinely better endpoint, e.g. a proved column-delocalization bound in the Schur/Bessel lemma.

## 7. New DFI low-rank matrix structure

From the exact G649 DFI separation,

`e_q(rF)=e_q(-rd)e_q(r s_+ c_+)e_q(-r s_- c_-)`.

After any legal one-side transform, suppressing the coherent local packet and smooth transform variables, write one-side spectral vectors `a^+_{q,r,d}` and `a^-_{q,r,d}`. After fixing every auxiliary Fourier/Mellin separation parameter (whose transform norm must still be charged), for fixed `q,d` the corresponding pair-coefficient **fiber** has the algebraic form

`Omega_{q,d,xi} = sum_{r mod q}^* e_q(-rd) a^+_{q,r,d,xi} (a^-_{q,r,d,xi})^*`.

Therefore

`rank(Omega_{q,d,xi}) <= phi(q) <= q`.

The full operator is an integral/superposition of these fibers, so G744 does **not** claim a global rank-`q` bound after integrating out `xi`. The fibered `q`-channel structure is nevertheless a restriction that a generic Cartesian-family large sieve ignores. At the DFI top scale `q<=P^(1/2+o(1))`, the rank bound sits exactly at the square-root scale relevant to the physical deficit.

However, summing over `d` does not yield free additive orthogonality in `r`: the one-side vectors materially depend on `d` through the Kloosterman numerator `A \bar d`, the delta/Bessel weights, localizers, and repaired cusp/character data. Thus one cannot replace the `d`-sum by `r=r'` without a new theorem.

Even an ideal top-scale `q` gain is only `P^(1/2+o(1))`; the target asks `P^(1/2+2delta)`, so a positive fixed extra power is still needed. Smaller-q cells also require compensation. The low-rank observation is therefore a sharpened theorem interface, not a closure.

## 8. Sharpened successor theorem

The most structured surviving target is not a generic pair-family large sieve. It is a **DFI-conditioned, coherent character–cusp, common-k matrix large sieve / pair relative trace theorem** controlling sums schematically of the form

`sum_{d,k} | sum_q q^{-1} sum_{r mod q}^* e_q(-rd) <a^+_{q,r,d},U^+_{w_+ k}> <a^-_{q,r,d},U^-_{w_- k}> |^2`,

where the notation suppresses but must retain the exact coherent `(chi_+,u_+;chi_-,u_-)` Gauss/cusp packet, moving levels, all spectral types, both balanced physical arrays, localizers/gcd restrictions, and the fixed adversarial target.

Required bound remains

`<< P^(11/2-2delta+o(1))`.

No audited current theorem supplies it.

## 9. Diagnostic

A finite diagnostic `checker.py` was added. The first NumPy version failed because NumPy is not installed; no package was installed or environment changed. It was replaced by a dependency-free standard-library checker. Final output in `checker.txt`:

```text
G744 CHECKER PASS
500 random 2-column Schur-multiplier inequalities checked
one-column sharpness checked
toy two-r-channel 3x3 determinant vanishes
```

This is diagnostic only; the Schur inequality and fiber-rank statements are proved algebraically in the final result.

## 10. Current conclusion before final write

- New proved lemma: common-k Schur product admits the `full-frame x max-column` operator bound above.
- New structural refinement: fixed `(q,d)` DFI pair coefficient matrix has rank at most `phi(q)`.
- New candidate architecture: skew-diagonal unipotent pair period, with an explicit gcd/one-count projector requirement.
- Negative audit: vectorization alone, product PBK, current HY reciprocity, separable amplification, and interpolation of only critical endpoints do not produce the required fixed power.
- I30 remains OPEN; Goldbach remains OPEN.

## 11. Final sealing and durable completion

- Scope validation: `git status --short -- outputs/G744` showed only the untracked G744 directory; `git diff --check -- outputs/G744` returned clean.
- Secret scan over `outputs/G744/**` returned zero findings.
- `RESULT.md` was frozen read-only before hashing.
- Frozen RESULT SHA-256: `10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640`.
- `RESULT.sha256` records that exact hash.
- Official LWS completion command succeeded for `goldbach-g744-260831` with completion reference `sha256:10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640:outputs/G744/RESULT.md`.
- LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, `generation=0`, `protocol_revision=1`.
- No Lean/lake command was run. No push was performed. Goldbach remains OPEN.
