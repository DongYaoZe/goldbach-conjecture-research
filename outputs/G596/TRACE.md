# G596 TRACE

Date: 2026-08-31  
Durable child: `goldbach-g596-260831`  
Logical session: `s_8446da1797fb222e75f3becf`

## 1. Bootstrap and write scope

The task was read from `tasks/G596.md`. The durable LWS registry was queried read-only to resolve the exact child id; it is `goldbach-g596-260831` under parent `goldbach-wave24-260831`. It was bound to this logical session with the standard `child-bind-session` command.

A Goal plan was created with bind/read/audit/write/verify steps. No task-specific Local Shell skill existed. All project writes in this child are restricted to `outputs/G596`.

No Lean/lake command was run. No push was performed.

## 2. Task interpretation

G596 asks specifically for the Guo/KMT **bad arithmetic branch** after H4 primitive collapse. The required guardrail is that a possible exceptional real-character main is not an error term merely because it is nonprincipal. The fixed Goldbach target is adversarial, and target averaging is forbidden.

The audit therefore separated:

1. the exact physical primitive gcd collapse;
2. the ratio-Mellin character transform and its exceptional pole;
3. the Guo one-conductor target divisibility criterion after gcd reduction;
4. the finite-group character coefficient coupling the projector exceptional mode to the outer Möbius sign;
5. the fully aligned residual and its second `1/L` pole;
6. exact exceptional-channel deletions versus still-open analytic remainder/mains.

## 3. Sources read

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G596.md`;
- `synthesis/PARENT_ROUTE_250_hostile_certified_repaired_H4_ratio_Mellin_principal_density.md`;
- `synthesis/PARENT_ROUTE_251_hostile_certified_H4_completed_primitive_collapse.md`;
- `synthesis/PARENT_ROUTE_256_candidate_H4_all_tau_exact_primitive_collapse.md`;
- `synthesis/PARENT_ROUTE_208_exact_H4_Route195_integration.md`;
- `synthesis/PARENT_ROUTE_219_H4_critical_outer_convolution_map.md`;
- `synthesis/PARENT_ROUTE_232_H4_I30_wave20_frontier.md`;
- `synthesis/PARENT_ROUTE_260_wave23_maintained_live_frontier.md`;
- `outputs/G538/RESULT.md`;
- `outputs/G552/RESULT.md` and the bad-branch part of its TRACE;
- `outputs/G567/RESULT.md` and its exceptional-pole derivation;
- `outputs/G573/RESULT.md`;
- `outputs/G581/RESULT.md`.

Primary sources read directly from the local caches:

- Jizhou Guo, 2026 v3, `outputs/G520/sources/guo_src/sections/08_progression_fourier.tex`;
- Guo, `sections/09_exceptional_modulus.tex`;
- Klurman--Mangerel--Teräväinen, `outputs/G238/sources/kmt/mainthms.tex`;
- KMT, `outputs/G238/sources/kmt/multiplicative.tex`;
- selected KMT `linnik.tex` lines for the real-character main structure.

The source-facing facts used positively were checked in these primary files: Guo's one global conductor, its target criterion and gcd reduction; KMT's retained real-character main and unique simple real zero. No withdrawn/corrected theorem is used.

## 4. Frozen source hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G596 task: `638FE0648A16D6F5D0187B9B0CA92B451C8C60666A482CFD144E7E1FD80A198D`
- Route250: `7089255C325322FBA4B6A4F85EC207B8D00346C035FCD3800CB95D3894750E34`
- Route251: `AE503D8CA493F83CF214577F5D89D745DD02BAEB8BE0E005405554D3ABE39399`
- Route256: `48AE01A284D0F6942C6AADBF9963BC7D974DA11AF2D985771A0D80EA3128779F`
- G538 RESULT: `E45F211084AEC9C89436DE93130122A0D847E8B8221BFD1CA3E7043F18367BF6`
- G552 RESULT: `405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194`
- G567 RESULT: `BC59B4A21412000C7696251A7DA7852369EF588A53C647623D5AC639F806BF66`
- G573 RESULT: `24EF9A144DABF70E22DE50B2AE74F19892BF15582012B01F2DECC26AED8DFCE3`
- G581 RESULT: `53F559D89FAC9CB988AC73B114D5842632A6363FFE4A38B43F02E96914731229`
- Guo progression section: `F60C71C31635EC954921B32C535076BF0AD96A35FC2EF6A9A4475D18D3DF43FA`
- Guo exceptional section: `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`
- KMT `mainthms.tex`: `48AE4146428EB2B6BCB2C9334FC1744DDE4EB3635893857683980BCB011DEBD6`
- KMT `multiplicative.tex`: `E40AABFFE29A72DE54EE4C898B803C13FD4CDE0F2BEE7CC973D0022FE3BD19F0`

## 5. Re-derivation of the primitive coordinate

Starting from the heavy H4 equation

`kE + Bu n = C`, with `(k,Bu)=1`,

set

`g=(Bu,C)`, `Bu=ga`, `C=gc`.

Then `(a,c)=1`, and `kE=g(c-an)`. Let `M=c-an`.

On nonzero Möbius support, every prime of `g` must enter `E`; if `g` is nonsquarefree, the term is zero. If `(M,g)>1`, a second copy of a prime of `g` is forced into `k`, contradicting `(k,g)=1`. Otherwise write `E=gE'` and obtain term by term

`P_Bu^(tau)(C-Bun)=mu(g) g^(-i tau) P_1^(tau)(M)`

with the two indicator conditions recorded in RESULT (596.1).

This independently rechecks the algebra used by the candidate all-tau Route256 coordinate; it is not a blind duplicate because G581 was read during this task.

## 6. Exact exceptional pole after collapse

For a primitive real character `chi` and `Re(s)>1`, direct multiplication of the two Dirichlet series gives

`sum chi(M) P_1^(tau)(M) M^(-s) = -L'(s-i tau,chi)/L(s+i tau,chi)`.

If `L(beta0,chi)=0` is the possible simple exceptional zero, the denominator vanishes at `s=beta0-i tau`; the residue is

`-L'(beta0-2 i tau,chi)/L'(beta0,chi)`.

At `tau=0` this is exactly `-1`. This verifies that the exceptional pole is not an ordinary-principal density and survives Route250 centering.

## 7. Correct target for the exceptional character

Guo's progression proof performs gcd reduction before the KMT call. Therefore after the physical H4 gcd collapse, the exceptional conductor tests the primitive target `c=C/g`, not the unreduced product `gM`.

Define

`r_g=q0/(q0,c)`.

As in G538, `rho_C=q0/(q0,C)` divides `r_g`. Thus a globally bad target may have individual primitive faces with `r_g>Omega`; those faces are exceptional-free. Full alignment is `r_g=1`, i.e. `q0|c`.

The p-adic equivalence

`q0 | C/(Bu,C)` iff `v_p(C)>=v_p(Bu)+v_p(q0)` for every `p|q0`

was derived directly. It yields the exact restrictions on `v_p(u)` in RESULT (596.17). The squarefree `g` condition supplies an additional zero layer.

## 8. New finite-group character coefficient

On unit `n` residues modulo `q0`, let

`F(n)=chi(c-a n)`.

Expand `F` in multiplicative characters. The coefficient of the same exceptional `chi` is

`kappa = phi(q0)^(-1) sum_{n units} chi(n) chi(c-a n)`.

This coefficient is the exact bridge between the projector exceptional pole and the outer Möbius twist `mu(n)chi(n)`.

For an odd conductor prime `p`, direct quadratic-character summation gives three local cases:

- `p|c`: normalized factor `chi_p(-a)`;
- `p∤c, p|a`: factor `0`;
- `p∤ac`: factor `-chi_p(-a)/(p-1)`.

CRT gives the product over the odd squarefree conductor. Hence any odd residual conductor prime that divides `a` kills the same-exceptional-character channel exactly. Otherwise the odd residual gives `1/phi(r_odd)` attenuation. Full alignment gives the pointwise identity `chi(c-an)=chi(-a)chi(n)` and `|kappa|=1`.

The primitive 2-adic characters modulo 4 and 8 were checked separately. Their normalized local coefficient is bounded by one but partial 2-adic alignment may still have magnitude one, so no generic 2-primary saving was claimed.

## 9. Nonunit layers

If `p|(n,q0)` and `p|c`, then `chi(c-an)=0`. If `p|n` and `p∤c`, the local p-component of `chi(c-an)` is constant after writing `n=pm`, so the remaining character loses the primitive p-factor of the conductor. Thus the full primitive q0 exceptional pole lives on the unit layer only.

This is an exceptional-channel deletion, not a whole H4 estimate.

## 10. Hostile normalization check: no fake 1/q0 gain

A potentially dangerous false simplification was explicitly rejected.

Character orthogonality gives `1/phi(q0)` in a **sum over one reduced residue class**, but that class is spaced by `q0`. The corresponding local physical density is therefore `q0/phi(q0)`, exactly as for the usual prime density in reduced progressions.

Consequently the large lower bound on `q0` from Guo/Siegel does not by itself make the aligned exceptional main small. Using `1/phi(q0)` pointwise would manufacture an illegal `q0^{-1}` saving.

This correction is essential to the final theorem target.

## 11. Outer Möbius sign and second pole

On the fully aligned face `q0|c` and at `tau=0`, the projector exceptional pole has residue `-1` and its character phase is `chi(-a)chi(n)`. The outer signed sequence is therefore `mu(n)chi(n)`.

Its Dirichlet series is exactly `1/L(s,chi)`, so the same exceptional zero `beta0` is a pole. Hence the physical outer Möbius sign is not generic cancellation; it has landed in the same exceptional pretentious direction.

At nonzero tau the scalar projector residue changes, but the same character mode remains. Since the material frequency family contains tau=0, a uniform theorem cannot avoid this branch.

The outer `u` coefficient is also retained before any positive norm. On clean fully aligned unit faces, `kappa=chi(-Bu/g)` can contain `chi(u)`, creating a further `mu(u)chi(u)` structure. H4 allows this family to be short/subpower, so no long-u cancellation was assumed.

## 12. Mandatory double-residue functional

Combining:

- projector exceptional residue `-L'(beta0-2i tau)/L'(beta0)`;
- physical progression density `q0/phi(q0)`;
- same-character coefficient `kappa`;
- outer Möbius exceptional residue `1/L'(beta0)`;

produces the clean-unit double-residue functional recorded as RESULT (596.12):

`-(q0/phi(q0))*kappa*L'(beta0-2itau)/L'(beta0)^2 * integral x^(beta0-1)(c-a x)^(beta0-itau-1) W(x) dx`.

The density exponents are one less than the pole locations; this restores the correct physical H4 scale. Actual `(M,g)=1`, smooth dyadic and finite gcd restrictions introduce explicit local factors/residue splittings but do not move the pole.

The formula is classified as the exact pole-product main on the clean unit model, not as a current-theorem asymptotic for the full localized H4 packet.

## 13. Weakest aligned-branch theorem

The honest successor theorem has two distinct duties:

1. extract the localized double-residue main uniformly for material `|tau|<=log^D N`, with all actual H4 gcd/localizer factors and arbitrary-log remainder;
2. estimate the **signed outer u,g sum of the explicit mains**, or prove exact physical cancellation/recombination with another retained exceptional main.

A theorem for only the centered nonexceptional remainder cannot close the bad branch. A theorem that sets the exceptional mode to zero contradicts the exact pole ledger.

## 14. Diagnostic checks

All checks were in memory and are diagnostic only.

### Odd Jacobi product

A Python exact modular checker tested 3,032 `(q_odd,a,c)` cases for conductors built from primes 3,5,7,11. It verified:

- zero when a residual odd conductor prime divides `a`;
- magnitude `prod_{p|q0,p|c}(p-1)` before normalization otherwise;
- full-alignment coefficient `chi(-a)`.

Representative outputs included:

- q=15, a=1, c=15: normalized kappa `-1`;
- q=15, a=3, c=1: kappa `0`;
- q=15, a=1, c=1: normalized magnitude `1/8`;
- q=105, a=1, c=15: normalized magnitude `1/6`;
- q=105, a=7, c=15: kappa `0`.

### 2-adic factors

Primitive real characters modulo 4 and the two primitive real characters modulo 8 were checked. Full alignment always gave `chi(-a)`. Partial 2-adic alignment can have normalized magnitude one, confirming that no 2-primary attenuation is uniformly available.

### Physical p-adic alignment

Small exhaustive checks verified for odd p:

`p|C/(Bu,C)` iff `v_p(C)>=v_p(Bu)+1`,

which is the conductor-exponent-one case of RESULT (596.16).

## 15. Final mathematical classification before freeze

- exact ratio-twist exceptional pole: **proved algebra/residue**;
- residual target/conductor layering: **proved with direct Guo criterion**;
- same-exceptional-mode Jacobi coefficient: **proved**;
- exact zero on `(a,r_odd)>1`: **proved exceptional-channel component deletion**;
- nonunit full-q0 channel: **proved absent**;
- fully aligned outer Möbius cancellation: **refuted as a generic inference by the `1/L(s,chi)` pole**;
- double-residue main: **exact clean-unit pole product / mandatory theorem main**;
- arbitrary-log signed outer-main estimate: **OPEN**;
- whole H4: **OPEN**;
- Goldbach: **OPEN**.

## 16. Completion metadata

`RESULT.md` is written before freezing. Its final SHA-256, read-only status, scope validation and LWS completion record are appended here after verification. No mathematical content of RESULT is changed after the final hash is frozen.

### Final verification / durable completion

- `RESULT.md` final SHA-256: `3A71E0842C8CB1E529E17D09F20FC9D003AE103B8625B6919BBF18FB883D8BF6`.
- `RESULT.sha256` written with that digest and `RESULT.md` filename.
- `RESULT.md` frozen read-only (`ReadOnly, Archive`).
- UTF-8 validation: RESULT/TRACE have no BOM, no NUL, and no U+FFFD replacement character.
- `git diff --check -- outputs/G596`: clean.
- Local Shell MCP `secret_scan` over `outputs/G596/*`: no findings.
- A transient `lws inspect goldbach-g596-260831 --json` call before completion reported an LSM session-state schema mismatch (`version 2`, CLI expected `1`). No registry mutation was made in response to that diagnostic. A subsequent direct normal `child-complete` call succeeded without workaround.
- Durable completion command returned:
  - `durable_task_status`: `completed`
  - `completion_ref`: `sha256:3A71E0842C8CB1E529E17D09F20FC9D003AE103B8625B6919BBF18FB883D8BF6`
  - `generation`: `0`
  - `protocol_revision`: `1`
  - `legacy_task_state`: `COMPLETED`

No browser mutation was needed. No Lean/lake command was used. No push was performed.
