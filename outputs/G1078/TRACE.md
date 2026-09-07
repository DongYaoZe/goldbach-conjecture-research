# G1078 TRACE — hostile audit of G1018 all-sector Ramanujan bypass

Date: 2026-09-02
Logical session: `s_2011d746e7fba53a697dec55`
Durable child: `goldbach-g1078-260901`

## T0 — assignment and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1078.md`.  Fixed one adversarial sufficiently large even target `N`; no target averaging.  No Lean/lake.  No push/reset/clean.  Writes confined to `outputs/G1078`.

Started durable Goal session `s_2011d746e7fba53a697dec55`.  Initial guessed dispatch suffix `260902` was rejected as unknown; the registered durable child is `goldbach-g1078-260901`, which was then bound successfully.

## T1 — dependency gate

Read the three task-required frozen results directly:

- G1018 hash `dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f`;
- hostile G1016 hash `89455220c28f216b87849f4989eb9f89be303fac41f4b4f117ffdd3ace7181fa`;
- G736 hash `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`.

All three were read-only and matched their RESULT hash sidecars.

No new external theorem is used positively.  G736's already-audited Heath-Brown delta identity is inherited as frozen project input only.

## T2 — exact part of G1018

For fixed independently unfolded outer state, retained

`E_i = X_i - q_i r0`, `X_i=a0 b_i-N0`.

Checked G1018's finite Fourier/Ramanujan transform.  The identity

`T_{c1,c2}(X1,X2) = sum_x W(x/R) c_{c1}(X1-q1 x)c_{c2}(X2-q2 x)`

is an exact local transform of the complete circle packet.  It is legal before two-delta recombination because no positivity or physical support substitution is required to derive it.

Promote this local transform and its double-divisor/lcm reparameterization.

## T3 — decisive hostile correction at x=r0

Evaluated the exact transformed term at the distinguished common quotient `x=r0` **without** imposing the physical equations:

`W(r0/R)c_{c1}(E1)c_{c2}(E2)`.

This equals `W(r0/R) phi(c1)phi(c2)` only if `E1=E2=0`.

G736's transformed outer state is intentionally unfolded before either physical equation is imposed.  Thus most outer states are off shell.  The physical one-count is recovered only after the complete two delta expansions recombine.

Conclusion: G1018's universal positive identity-shell interpretation silently specializes to physical support after deriving a pre-recombination transform.

## T4 — Q^4 baseline audit

For a genuinely physical on-shell state, there are `~Q^2` circle pairs and the `x=r0` coefficient has natural `~Q^2` size, so raw circle identity mass `Q^4 N^{o(1)}` is a correct on-shell normalization.

It is not a positive/L1 baseline for the independently unfolded state space.  For off-shell state, the term is a product of Ramanujan sums at nonzero errors and can be much smaller; more importantly, complete off-shell cancellation belongs to the full delta recombination and is destroyed by shellwise absolute values.

This is the exact analogue of G1016's finding that G736's maintained physical `ARK^2` scale is not an inherited shellwise positive envelope.

## T5 — offidentity gcd calculation

On already physical support, with `t=r0-x != 0`, checked the elementary chain

`|c_c(qt)| <= (c,qt)`

and

`sum_{c~Q}(c,M) << Q tau(M)`.

Thus for one fixed physical outer state the all-circle offidentity sum is `<< RQ^2 N^{o(1)}`, giving local ratio `R/Q^2 = Q^{-1+o(1)}` against its on-shell identity circle mass.

This local estimate passes.

The promotion to an aggregate physical M1 component does not pass.  Once the offidentity piece is isolated before two-delta recombination and bounded absolutely, the exact common one-count/delta density cannot be quoted automatically.  One needs a separate transfer theorem on the full unfolded outer state space.

## T6 — one-count chronology classification

No literal reuse of a physical Möbius, kappa, root-number, Buchstab, or centered-semiprime sign was found in the exact local transform.

The failure is instead selector chronology: the physical support/cardinality is invoked after positivity on a subpiece not independently supported on `E1=E2=0`.

Thus the answer to the one-count question is negative: G1018's `Q^{-1}` offidentity positivity does not by itself preserve the exact physical one-count.

## T7 — successor theorem

Stated the weakest safe repair directly on G736's full unfolded all-sector state space: bound the aggregate Ramanujan remainder with `x != r0` by `ARK^{2-delta}N^{o(1)}` while retaining both normalized delta expansions, common one-count, both physical Möbius factors, both true centered-semiprime coefficients, gcd/mask data, and all still-live kappa/root-number factors until the gain is produced.

A stronger alternative would be a positive transfer/L1 theorem which explicitly recovers the full two-delta density for the separated Ramanujan remainder.  No such theorem is currently frozen.

## T8 — final hostile classification

PASS / promote:

- all-sector finite Fourier/Ramanujan transform;
- double-divisor/lcm local algebra;
- on-shell identity coefficient `phi(c1)phi(c2)` with explicit `E1=E2=0` scope;
- fixed-physical-state offidentity gcd estimate and local `Q^{-1}` ratio.

FAIL / reject promotion:

- `Q^4` identity mass as a pre-recombination positive baseline;
- automatic transfer of local `Q^{-1}` to a physical M1 component deletion;
- automatic preservation of the common physical one-count after offidentity positivity;
- claim that the only remaining all-sector M1 gate is already the local-density four-structure covariance.

Final verdict: **REPAIR / FAIL claimed all-sector physical closure.**  The non-favorable sectors are algebraically unified but not yet physically deleted.  M1 and binary Goldbach remain OPEN.

## T9 — freeze and durable completion

Final validation: `git diff --check -- outputs/G1078` clean; Local Shell secret scan returned zero findings. RESULT SHA-256 `1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d` was written to `RESULT.sha256`, re-read/matched, and `RESULT.md` was set read-only. LWS `child-complete goldbach-g1078-260901` returned `durable_task_status=completed` and `legacy_task_state=COMPLETED` with the same completion reference. No RESULT edit occurred after hashing.
