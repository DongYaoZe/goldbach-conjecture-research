# G842 TRACE

Date: 2026-09-01  
Logical session: `s_fae086d27f04251c94d95dcd`

## Assignment

Task: `G842 — M1 nonseparable four-structure relative trace`.

Required target: build a transform for the low-excess pre-determinant M1 packet retaining both exterior Möbius coefficients and both centered semiprime coefficients simultaneously; use G736/G787 dual-resonance variables; avoid tensor positive norms; seek any fixed `K^{-delta}` gain.

Hard fences retained throughout:

- fixed adversarial even `N`; no target averaging;
- no sign reuse after positivity;
- one-count/common-quotient chronology retained;
- no Lean/lake;
- no push;
- writes only under `outputs/G842`;
- Goldbach remains open absent a complete independently audited proof.

## Evidence read

1. `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
2. `tasks/G842.md`, SHA-256 `fa868bdb36b3769ddbd3300591e8c91c4627daaf1f4bdb48e89905618d81f380`.
3. Frozen `outputs/G736/RESULT.md`, SHA-256 `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`.
4. Frozen `outputs/G787/RESULT.md`, SHA-256 `96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b`.
5. Frozen `outputs/G710/RESULT.md`, SHA-256 `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`.
6. Frozen `outputs/G738/RESULT.md`, SHA-256 `21d599ec4cfd706e3fc5e9e79f8f9111f3f0a5c0aaf2ad074b4de365c611b334`.

The four inherited RESULT hashes above were checked directly against their `RESULT.sha256` files before finalization.
7. G788/G786/G790/G792 were inspected only as architectural comparison. No positive theorem from those outputs is imported into G842.

No unfinished sibling result was promoted.

## Step 1 — Start from the exact G736 favorable dual kernel

Frozen input:

`nu = h1 q1 c2 - h2 q2 c1 + m c1 c2`, with favorable conditions

`(q1 c2,c1)=(q2 c1,c2)=1`,

and reciprocal phase

`e_{c1}(nu X1 inverse(q1 c2)) e_{c2}(nu X2 inverse(q2 c1))`,

where `Xi=a0 bi-N0`.

All four physical arithmetic structures remain live:

`mu(q1) mu(q2) beta_K^circ(b1) conjugate(beta_K^circ(b2))`.

## Step 2 — Correct the favorable-sector zero-mode diagnosis

Observation:

`nu mod c1 = h1 q1 c2`, and every factor on the right is a unit modulo `c1` on the favorable sector. Hence `(nu,c1)=1`.

Similarly

`nu mod c2 = -h2 q2 c1`, hence `(nu,c2)=1`.

The favorable conditions also force `(c1,c2)=1`. Therefore

`(nu,c1 c2)=1`.

Consequence: `nu=0` is impossible on the favorable-coprime packet. This corrects only G787's zero-mode diagnosis; G787's tensor Parseval/no-gain result remains valid for the architecture it studies.

Status: proved exact algebra.

## Step 3 — Build one relative quotient coordinate

Set `C=c1 c2`. Define `rho mod C` by CRT:

`rho = X1 inverse(q1) mod c1`,

`rho = X2 inverse(q2) mod c2`.

Direct CRT calculation gives

`e_{c1}(nu X1 inverse(q1 c2)) e_{c2}(nu X2 inverse(q2 c1)) = e_C(nu rho)`.

Thus the two reciprocal phases are not intrinsically tensor-valued on the favorable sector. They are two CRT components of one additive relative character.

Status: proved exact algebra.

## Step 4 — Identify the complete primitive frequency, without Kloosterman tensorization

Frozen G736 congruences give

`h1 = nu inverse(q1 c2) mod c1`,

`h2 = -nu inverse(q2 c1) mod c2`.

For every integer `nu` coprime to `C`, these determine unique primitive `h1,h2`, and then the defining resonance equation determines a unique integer `m`.

Thus `(h1,h2,m)` is in bijection with integers `nu` satisfying `(nu,C)=1`.

The full common-quotient Poisson packet becomes

`T_C(rho)=R sum_{(nu,C)=1} W_hat(R nu/C) e_C(nu rho)`.

No tensor positive norm has been used.

Status: proved exact transform.

## Step 5 — Coherent primitive inversion / geometric relative trace

Open `1_{(nu,C)=1}` by Möbius inversion and apply ordinary one-dimensional Poisson to the complete `nu` sum. Obtained exactly

`T_C(rho)=C sum_{d|C} mu(d)/d sum_k W((rho-k C/d)/R)`.

This is a signed divisor-shell relative trace. The shell sum is kept coherent.

No external theorem is used.

Status: proved exact transform.

## Step 6 — Extract a fixed `K` power before spending outer signs

Let `V=C/R`. On the natural G736 scale, `C~Q^2`, `R~Q`, hence `V~Q` up to subpowers.

For a compact fixed-complexity physical `r0` cell, the number of `k` values in one `d` shell is

`O(1+Rd/C)=O(1+d/V)`.

Therefore for `1<=Y<=V`,

`|T_C^{d>=Y}(rho)| <= C C^{o(1)} (Y^{-1}+V^{-1})`.

Take `Y=K^eta`. On a compact strict M1 exponent cell this is

`<= C K^{-eta+o(1)}`.

Only after this pointwise trace gain is obtained are the outer four arithmetic structures bounded by the inherited G736 positive envelope. Hence the high-shell component is

`<= A R K^{2-eta+o(1)}`.

Status: proved fixed-power component deletion on the favorable-coprime packet.

## Step 7 — Locate the true identity obstruction

The `d=1` geometric shell is

`I_C(rho)=C sum_k W((rho-kC)/R)`.

On exact physical support `Ei=0`, `Xi=qi r0`, so the CRT coordinate satisfies

`rho=r0 mod C`.

Thus the `d=1` orbit is exactly the physical common quotient. It has full pointwise size and cannot be removed merely by the relative transform.

Status: proved exact physical identification.

## Step 8 — Find the exact cancellation statement that remains unavailable physically

Because every dual frequency is primitive/nonzero modulo `C`,

`sum_{rho mod C} T_C(rho)=0`.

So on the complete relative quotient space the proper divisor shells cancel the identity shell exactly.

The actual physical coefficient is a sparse four-structure measure in `rho`, not the uniform measure. No fixed-power discrepancy/equidistribution theorem for that measure is proved here.

The sharpened successor is therefore a small-shell four-structure relative-trace theorem, with only `d<K^eta` retained and the `d=1` identity orbit kept coherent with the proper shells.

Status: open theorem target.

## Step 9 — Boundary of the result

The CRT collapse uses the favorable conditions `(q1 c2,c1)=(q2 c1,c2)=1`. Non-favorable circle cells have gcd multiplicities and are not claimed negligible or power-neutral by G842.

Therefore the fixed-power result is a component theorem, not a full M1 deletion.

## Diagnostics

Created `CHECKER.py` to test finite instances of:

- primitive resonance/unit property;
- G736 numerator reconstruction congruences;
- CRT kernel collapse;
- physical `rho=r0 mod C` identity;
- finite periodic primitive-frequency/Ramanujan shell identity;
- mean zero over the complete relative quotient;
- shell support-count inequality.

Recorded run:

```text
G842 EXACT/DIAGNOSTIC CHECKS PASS
unit_resonance_checks 1500
kernel_crt_checks 1500
physical_rho_checks 1500
ramanujan_shell_checks 4004
mean_zero_checks 88
tail_count_checks 25897
finite checks are diagnostic only
```

Finite computation is diagnostic only.

## External-source status

No external analytic theorem is used positively in the new G842 result. The new steps use exact CRT, Möbius inversion, Fourier orthogonality and ordinary Poisson summation, with proofs given in `RESULT.md`. Therefore no new primary-source import was necessary.

## Final status

- exact nonseparable favorable-sector relative trace: PROVED;
- high divisor shells `d>=K^eta`: fixed-power negligible component;
- small-shell/identity four-structure discrepancy: OPEN;
- non-favorable circle restoration: OPEN;
- full M1: OPEN;
- binary Goldbach: OPEN.

## Final validation

- `CHECKER.py`: PASS with 1500 primitive-resonance checks, 1500 CRT kernel checks, 1500 physical-rho checks, 4004 periodic shell checks, 88 mean-zero checks, and 25897 support-count checks.
- inherited G736/G787/G710/G738 `RESULT.sha256` values matched the RESULT hashes used by G842.
- scope check: only `outputs/G842/` is task-owned/untracked for this child; no write outside the task directory was performed.
- secret scan on `outputs/G842/**/*`: zero findings.
- final RESULT will be frozen read-only and hashed after this trace update.

- final frozen RESULT SHA-256: `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`; `RESULT.md` read-only = true.
