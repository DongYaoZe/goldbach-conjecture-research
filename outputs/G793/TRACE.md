# G793 TRACE — I30 matrix-valued Schur-product spectral reciprocity

Date: 2026-09-01  
Durable child: `goldbach-g793-260901`  
Logical session: `s_c6ec66dadbd801254a4f0201`

## 0. Durable binding

Before substantive work, a Local Shell logical session was started. Read-only LWS status inspection found the pre-registered dispatch

```text
goldbach-g793-260901
objective: G793 ? I30 matrix-valued Schur-product spectral reciprocity
state: QUEUED
```

The session was then bound successfully:

```text
goldbach-g793-260901 session=s_c6ec66dadbd801254a4f0201
```

No sibling output was modified.

## 1. Protocol / task / frontier reads

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G793.md`, SHA-256 `c127771f3875501a28a96177656ccd1696bb79f4b0ca81c1e14cff8b16d3f9d5`.
- `CURRENT_FRONTIER.md`, which points to the maintained Wave32 frontier and states Goldbach remains OPEN.
- `synthesis/PARENT_ROUTE_377_candidate_I30_normalization_closed_pair_Gram.md`, SHA-256 `56ff952dc891e37e071c7e2c010d565942900427557531d497b496d8feff76c0`.

The task was already present; no new task packet was created. The unique write scope is `outputs/G793`.

## 2. Relevant ancestry read

Read directly:

- `outputs/G743/RESULT.md`, SHA `95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a`.
- `outputs/G744/RESULT.md`, SHA `10c340c0294a32fd87b646ea4720c50cbed43b5ef0937beea7c0306e9de6c640`.
- `outputs/G713/RESULT.md`, SHA `721b65e86d28c971678a49fa76334901e983c80bb377e1e4eab6ebc745e36098`.
- `outputs/G717/RESULT.md`, SHA `7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063`.
- the hostile-certified physical I30 interface in `outputs/G649/RESULT.md`, SHA `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`.

Retained quantitative target:

```text
E_raw    = P^(6+o(1))
E_target = P^(11/2-2 delta+o(1))
missing  = P^(1/2+2 delta)
```

G743 closes the repaired normalization debt at the exact paired interface but does not prove the analytic covariance. G744 isolates the common-k Schur Gram and a fixed-transform-fiber DFI rank bound `rank Omega <= phi(q)`.

## 3. Primary-source checks

### Pascadi–Thorner

Opened local primary TeX

`outputs/G713/sources/V4_PascadiThorner_LargeSieve.tex`  
SHA `4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb`.

Directly inspected the section defining positive semidefinite covers, the cover-Cauchy lemma, the closure lemma under pointwise products, and the Rankin–Selberg cover proposition. The definition has the form

```text
a(x,y)  = sum_j d_j u_j(x) conjugate(u_j(y)), |d_j|<=1
a+(x,y) = sum_j     u_j(x) conjugate(u_j(y))
```

This exact definition is used positively in G793's phase-erasure lemma.

### Humphries–Yang

Opened local primary TeX

`outputs/G713/sources/hy2606/GL_2x_GL_2.tex`  
SHA `1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca`.

Directly inspected Theorem `thmA` and the surrounding amplification setup. The printed theorem is a meromorphic spectral reciprocity identity for fixed automorphic input data; the later amplifier is constructed from scalar Hecke translates and scalar coefficients. It does not state the moving I30 pair-family quadratic operator norm.

Fresh arXiv metadata for Humphries–Yang, Hu–Petrow–Young, and Pascadi–Thorner were also checked as a recency sanity check. No web-only theorem is used positively in the final proof.

## 4. New complete Schur-multiplier theorem

For a PSD common-k Gram `B`, define `Phi_B(X)=B circ X`. For block-matrix amplification size `m`, choose a Gram factorization

`B_kl = sum_j conjugate(b_jk) b_jl`

and block diagonal matrices

`D_j = diag(b_jk I_m)_k`.

Then

`Phi_B^(m)(X) = sum_j D_j^* X D_j`.

Defining `Vx=sum_j e_j tensor D_j x` gives

`Phi_B^(m)(X)=V^*(I tensor X)V`

and

`V^*V = diag(B_kk I_m)`.

Therefore

`||Phi_B^(m)|| <= max_k B_kk`.

Choosing the coordinate projection `E_kk tensor I_m` at a maximal diagonal entry gives equality. Hence for every `m`

`||Phi_B^(m)|| = max_k B_kk`, so the completely bounded norm is exactly the same constant.

This strictly strengthens G744's scalar Schur/Bessel bound: auxiliary matrix dimension and vector-valued packaging have no hidden uniform gain.

Classification: proved lemma.

## 5. New PSD-cover phase-erasure lemma

From the primary Pascadi–Thorner definition, if phases `z_j` with `|z_j|=1` are placed only in the cover coefficients,

`a_z = sum_j z_j u_j u_j^*`,

then the canonical positive cover is

`a+ = sum_j u_j u_j^*`,

independent of every phase.

For I30, if `j=r mod q` and `z_r=e_q(-rd)`, the positive cover is independent of `d` and carries no common-r Fourier cancellation.

This gives an exact guardrail for G743: its common-r/product-character compensation must be realized before such a phase-blind cover, or the DFI phase must be geometrized inside a genuinely nonseparable trace kernel.

Classification: proved directly from the primary definition.

## 6. Stronger low-rank countermodel

To test whether the G744 fiber rank restriction itself forces an operator saving, set

`a_r^+=a_r^-=e_r`

for an orthonormal basis indexed by all units `r mod q`. Then

`Omega_d = diag(e_q(-rd))_r`.

This uses every available channel, has rank `phi(q)`, and has operator norm exactly one. Its phase-blind positive cover is the identity, also norm one. Thus low fiber rank plus complete channel occupancy still does not force any saving after positivity erases the phases.

Classification: exact finite-dimensional obstruction model. It is not claimed to reproduce the full arithmetic packet.

## 7. Route decisions

- Vector-valued Kuznetsov: packaging only; no new power by itself.
- Matrix-valued Schur amplification: exact no-go as an independent source of saving by the complete norm theorem.
- Pascadi–Thorner PSD cover: useful algebraically, but phase-blind; common-r cancellation cannot be reused after covering.
- Humphries–Yang: highly relevant methodology, but current theorem does not accept/output the moving I30 pair operator norm.
- Matrix interpolation: cannot create a power below all critical endpoints; the Schur multiplier has no hidden better matrix endpoint.
- Genuine nonseparable pair trace / pair reciprocity before positivity: not ruled out and remains the principal surviving direction.

## 8. Diagnostic

Created dependency-free `checker.py` and persisted output in `checker.txt`.

Final output:

```text
G793 CHECKER PASS
Kraus block identities checked= 540
max Kraus numerical error= 1.2560739669470201e-15
sharp block-coordinate saturations checked= 18
phase-erasure Ramanujan cases checked= 26
full-channel unitary fibers checked= 23
```

The checker verifies the block Kraus identity, sharp coordinate saturation, prime-modulus phase dependence before cover, and the full-channel unitary fiber model. Finite checks are diagnostic only.

## 9. Final result before sealing

The task's required alternative is met by the second branch: G793 proves a sharper operator-norm obstruction rather than a pair-family power saving.

Main new theorem:

```text
For every PSD B, the Schur multiplier X -> B circ X has
exact norm max diag(B) at every matrix amplification level.
```

Main arithmetic guardrail:

```text
A Pascadi–Thorner positive cover deletes unit-modulus DFI phases
if they occur only in the cover coefficients.
```

Therefore the remaining route must be genuinely nonseparable and must carry the DFI `r,d` phase and common `k` geometry before positivity.

I30 remains OPEN. Goldbach remains OPEN.

## 10. Final sealing and durable completion

- Scope validation: `git status --short -- outputs/G793` showed only `?? outputs/G793/`; `git diff --check -- outputs/G793` returned clean.
- Secret scan over `outputs/G793/**` returned zero findings.
- `RESULT.md` was frozen read-only before hashing.
- Frozen RESULT SHA-256: `94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee`.
- `RESULT.sha256` records that exact hash.
- Official LWS completion succeeded for `goldbach-g793-260901` with completion reference `sha256:94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee:outputs/G793/RESULT.md`.
- LWS returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, `generation=0`, `protocol_revision=1`.
- No Lean/lake command was run. No push was performed. Goldbach remains OPEN.
