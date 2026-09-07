# G917 TRACE

Date: 2026-09-01
Durable child: `goldbach-g917-260901`
Logical session: `s_e658d1d9fedf82add4464892`
Task: exact theorem-facing formula for Stage-A constant mode A0.

## 1. Protocol / durable setup

- Read `00_RESEARCH_PROTOCOL.md` before substantive mathematics.
- Read `tasks/G917.md`.
- Started a new durable Local Shell logical session labelled `G917` before research.
- Confirmed persisted LWS child id `goldbach-g917-260901` and bound it to logical session `s_e658d1d9fedf82add4464892` before substantive work.
- Started a five-step Goal plan: evidence gate; mathematical derivation; external-source gate; write RESULT/TRACE; validate/freeze/hash/durable-complete.
- No STRICT BLIND fence applies to G917.
- No Lean/lake. No push.

## 2. Task and maintained frontier read

`tasks/G917.md` SHA-256:

`69f135bb911afe5c152c2be74a5accd83248652559bdcd17c0b9f2a41e249119`

Task objective: derive the literal A0/resonant scalar after certified Stage-A constant projection and the actual material Poisson coefficient; remove artificial envelope variables; preserve orientation/sign chronology; state the weakest exact fixed-N covariance theorem sufficient for A0.

`CURRENT_FRONTIER.md` identifies the canonical maintained frontier as `synthesis/PARENT_ROUTE_416_wave35_full_maintained_frontier.md`. That frontier says U1 is reduced, modulo Stage-B integration and the candidate centered A1 closure, to the explicit constant/resonant `A0` core.

## 3. Project evidence read and provenance gate

Read the following synthesis notes:

- `synthesis/PARENT_ROUTE_346_candidate_U1_StageA_constant_projection_obstruction.md`
- `synthesis/PARENT_ROUTE_359_hostile_certified_U1_stageA_constant_projection.md`
- `synthesis/PARENT_ROUTE_410_U1_StageAB_wave35_frontier.md`
- `synthesis/PARENT_ROUTE_416_wave35_full_maintained_frontier.md`

Read the following frozen child results materially used:

- G703 strict-blind duplicate of the constant projection;
- G671 sign/root-number chronology;
- G706 exact reciprocal phase collapse and Hermitian `c <-> -c` symmetry;
- G722 fixed-quotient determinant/projective covariance audit;
- G725 centering-gauge/unsplit covariance identity;
- G819 Stage-A continuous delta-shell reduction;
- G820 constant-gauge aggregate scalar;
- G864 actual material Poisson coefficient;
- G583 concrete Poisson normalization/decay for background normalization checks.

G865 was read only as current-context evidence. The maintained frontier still labels it a new single-child candidate for the separate centered A1 closure, so G917 does not use it as a premise.

Hashes/read-only/sidecar status independently rechecked before positive use:

- G703 `4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8`
- G706 `b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611`
- G722 `dd974fd7dd98b652ce62769d7a4b104febececcb9ee7ac1ea096161fa2be0ac7`
- G725 `1bc15264b7c91a3d0edce92ec7f5eaea2ef09d6ea5c32fdf3596ad3871537e15`
- G819 `4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9`
- G820 `09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc`
- G864 `41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028`
- G865 `c7542c09299bc1923147cb3fc7346fd463b79a35dbcc6b8ad796e68a19653cc8` (context only)

All were read-only and had matching `RESULT.sha256` sidecars.

## 4. Exact derivation

### 4.1 Equality geometry

At fixed adversarial even `N`, on a compact strict U1 equality cell:

`Q0=N^(1/2)`, `P=N^beta`, `H=P/Q0`, `R=H^2`, `G=Q0/R`.

The nonzero-shift incidence is

`h2 q1 - h1 q2 = k n`,

with `q_i=r_i p_i`, `n~P` prime, `r_i~R` prime, and bounded nonzero `k`.

Let `e=(h1,h2)`, `h_i=e a_i`, `(a1,a2)=1`, and `k=e c`. Then

`a2 r1 p1 - a1 r2 p2 = c n`.

The orientation was checked carefully: the copy-1 Poisson coefficient belongs to `(h1,q1)=(e a1,r1 p1)` and copy 2 contributes its conjugate at `(h2,q2)=(e a2,r2 p2)`, while the determinant crosses the material coordinates as above.

### 4.2 Actual Poisson coefficient

From direct Poisson summation, already frozen in G864, on one smooth `f`-cell

`sum_{f=r (q)} W(f/F) = (F/q) sum_h hat W(hF/q) e(hr/q)`.

Therefore the literal material coefficient is

`C_i(h;q)=(F_i/q) hat W_i(hF_i/q)`.

Equivalently, if `H_{i,q}=q/F_i`,

`C_i(h;q)=H_{i,q}^{-1} hat W_i(h/H_{i,q})`.

This removes the arbitrary bounded-envelope `c_h` from the final theorem statement. The normalized older convention is recovered by moving the `H_q^{-1}` factors into the measure.

### 4.3 Exact sign chronology

Re-read G671 around the one-count and root-number chronology.

- Original Route125 convolution `kappa=mu*mu` is evaluated at `1`, so `kappa(1)=1`.
- With `q=pr`, `mu(q)=-mu(r)`; on the prime-residual component `r` is prime, hence `mu(r)=-1` and `mu(q)=+1`.
- In the centered factored convention, the Gram Möbius product is `mu(r1)mu(r2)=+1`.
- The normalized root number is retained linearly to reconstruct the reciprocal phase. In the same-character quadratic Gram, `epsilon_n(chi) conj(epsilon_n(chi))=1`; after that point it cannot be reused as a signed resource.

### 4.4 Exact surviving reciprocal phase

From G706 and direct algebra, on the exact incidence:

- the two modular factors cancel;
- the Archimedean factors give

`e(N h1/(q1 n)) conj(e(N h2/(q2 n))) = e(-N k/(q1 q2))`.

After `k=e c` and `q_i=r_i p_i`, the displayed A0 phase is

`e(-N e c/(r1 r2 p1 p2))`.

No hard-prime reciprocal frequency remains.

### 4.5 Exact Stage-A shell measure

Used frozen G819's exact continuous-shell identity:

`int Phi(u+Bt,v+At) dt = intint Phi(p1,p2) delta(A p1-B p2-C) dp1 dp2`.

For A0:

`A=a2 r1`, `B=a1 r2`, `C=c n`.

Defined `dnu_phys` only as shorthand for the fixed project measure consisting of:

- exact prime sums in `n,r1,r2`;
- exact deterministic one-count membership;
- primitive `(a1,a2)=1`;
- parity/conditioned local projectors;
- numerator-gcd descendants and frozen support restrictions;
- original dyadic/smooth cutoffs and Jacobians;
- delta-shell `delta(a2 r1 p1-a1 r2 p2-cn) dp1 dp2`.

The actual Poisson coefficients and reciprocal phase are kept outside this measure explicitly. The theorem is not uniform over arbitrary `dnu`.

### 4.6 Literal A0 scalar

For one bounded physical layer `(e,c)`, derived

`X_{e,c} = sum_j int C_{j,1}(e a1;r1 p1) conj(C_{j,2}(e a2;r2 p2)) e(-N e c/(r1 r2 p1 p2)) dnu_phys_{j,e,c,N}`.

Let `varkappa_E(c)=A_E(c)-1` be the certified constant material projection scalar. Then the complete obstruction is

`A0(N)=sum_{(e,c) in K_N} varkappa_E(c) X_{e,c}(N)`.

The exact swap involution gives

`X_{e,-c}=conj(X_{e,c})`, `varkappa_E(-c)=varkappa_E(c)`.

Hence

`A0(N)=2 sum_{c>0} varkappa_E(c) Re sum_e X_{e,c}(N)`.

This is the sharp aggregate real scalar. A separate theorem for each `c` or `(e,c)` is stronger than required.

### 4.7 Weakest sufficient theorem

The minimal fixed-target successor theorem at this interface is the aggregate estimate

`|A0(N)| << Q0 P L^(-4-delta)`

for some fixed `delta>0`, with the literal `X_{e,c}` formula above.

This theorem is allowed to exploit cancellation across the finite physical quotient/gcd layers, both orientations, residual/hard-prime families, and physical smooth cells. It may not average the Goldbach target, replace the physical Poisson factors by arbitrary bounded coefficients, or reuse signs erased earlier.

No proof of this theorem was found or claimed.

## 5. External theorem gate

No new external analytic theorem is used positively. All promoted new claims are elementary exact assembly of frozen project identities plus ordinary Poisson/coarea algebra already proved in the project. Consequently no new web/primary-source theorem read was required by the G917 positive argument.

## 6. Diagnostics

Created `outputs/G917/CHECKER.py`.

The first version checked the phase identity numerically by evaluating large unreduced rational phases. It produced a false failure caused by floating argument-reduction error at about `2.6e-11`. No mathematical contradiction was found.

The checker was repaired to verify the exponent identity exactly in `fractions.Fraction`; only reduced modulo-one phases are used for the auxiliary numerical comparison.

Final checker output:

```text
G917 CHECKER PASS
poisson normalization cases= 369
phase/incidence cases= 98
constant-evenness cases= 100
real-aggregation cases= 200
max phase numerical error= 0.0
```

The checker verifies:

- `(F/q) hat W(hF/q) = Hq^-1 hat W(h/Hq)`;
- exact rational exponent equality for the covariance phase;
- swap sends the phase to its conjugate;
- finite flat constant projection is even in `c`;
- complete oriented aggregate equals twice the positive-`c` real part.

Finite diagnostics are not used as proof of the infinite theorem.

## 7. Final classification

- exact theorem-facing A0 formula: **PROVED exact reduction**;
- actual Poisson coefficient displayed literally: **PROVED / frozen G864 input**;
- arbitrary envelope variables removed from the theorem statement: **YES**;
- sign/root-number chronology preserved: **YES**;
- complete A0 is one real aggregate: **PROVED exact**;
- weakest sufficient aggregate covariance theorem identified: **YES**;
- fixed-log A0 saving: **OPEN**;
- U1 equality: **OPEN**;
- Goldbach: **OPEN**.

## 8. Completion checklist

Before final completion perform:

- run checker and preserve `checker.txt`;
- trailing-whitespace scan;
- `git diff --check -- outputs/G917`;
- scope check that only `outputs/G917` was written;
- Local Shell `secret_scan` on `outputs/G917/**`;
- make `RESULT.md` read-only;
- write `RESULT.sha256` from final frozen bytes;
- recheck read-only/hash/whitespace/secret status;
- durable-complete `goldbach-g917-260901` with `sha256:<RESULT hash>`;
- finish Goal plan and logical session.

## 9. Final sealing record

Pre-freeze validation:

- checker: PASS;
- trailing whitespace: 0 findings;
- `git diff --check -- outputs/G917`: clean;
- scope status: only `outputs/G917/` is this child's write scope;
- Local Shell secret scan on `outputs/G917/**`: 0 findings.

Final frozen RESULT:

`SHA-256 4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5`

`RESULT.md` was set read-only before the sidecar was written. `RESULT.sha256` records the same hash against `outputs/G917/RESULT.md`.
