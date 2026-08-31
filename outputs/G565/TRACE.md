# G565 TRACE — direct hostile `m=3`, `N=2^j` top-collar divisor-incidence attack

Date: 2026-08-31

## 0. Scope and protocol

Task: `tasks/G565.md`.

Official Wave22 durable child: `goldbach-g565-260831`.

Logical session: `s_ebe62b6c8b564c9c595715e3`.

Hard requirements followed:

- fixed adversarial even target throughout; the hostile family is literally `N=2^j`;
- no target averaging;
- retain `mu(d)` / gcd-descended `mu(d')` until a legal theorem;
- preserve both prime factors `p1,p2` unless a theorem-facing convolution compression is explicitly marked;
- preserve zero/principal/nonunit/prime-diagonal and gcd-descendant ledgers;
- only project writes under `outputs/G565`;
- no Lean/lake;
- no push;
- final RESULT to be frozen read-only, SHA-256 sidecar written, scope/diff/secret checks run, and official durable child completed.

The task is not blind, so no `PROVISIONAL.md` fence is required.

## 1. Durable-id correction

The user shorthand arrived in the historical `260830` conversation pattern. A new Local Shell logical session/Goal plan was created and an initial bind to `goldbach-g565-260830` failed with `unknown child dispatch`.

Before the Wave22 manifest was opened, a formal `child-create` was mistakenly issued under the older Goldbach parent `goldbach-main-260828`, creating an administrative duplicate `goldbach-g565-260830`; it was then bound to the logical session. No browser spawn, prompt replay, project output, or mathematical side effect was created by that record.

The authoritative batch manifest `tasks/BATCH_13_G554_G569_MANIFEST.md` was then read. It states explicitly that G554--G569 are preregistered under parent `goldbach-wave22-260831` with IDs `goldbach-gxxx-260831`. The official G565 assignment is therefore

`goldbach-g565-260831`.

The same logical session was successfully bound to that official durable child. All mathematical output/final completion belongs to the `260831` record. The accidental old-date record is to be terminalized only as a superseded administrative duplicate after the official result is frozen; it is not the research completion authority.

## 2. Sources read

### Protocol/task/manifest

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G565.md`, SHA-256 `a500ef93a5898745998c8f928cf175577cce70523d9d7c271c20da8ee7942614`.
- `tasks/BATCH_13_G554_G569_MANIFEST.md`, SHA-256 `6b195011f0e4390799074936959aa9c671250d191f6e3b70c08e1b002cc45a82`.

### Fixed-small-proper-projector ancestry

- `outputs/G551/RESULT.md`, SHA-256 `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22`.
- `outputs/G551/TRACE.md`, SHA-256 `36798295a5b73c2fd23e03e9ee8380a94aed74f5452d39c8ee6db8819d52f911`.
- blind duplicate `outputs/G558/RESULT.md`, SHA-256 `2ad43398f6e02d9bd68677dc6e42528e69d4acdaed59bf6852b2e5c830f47a2b`.
- hostile audit `outputs/G559/RESULT.md`, SHA-256 `df0f251948f6505a2e79127b1f90a808716574b9da612005de7e8b47e6fcc06b`.
- `outputs/G535/RESULT.md`, SHA-256 `2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8`.
- `outputs/G517/RESULT.md`, SHA-256 `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`.
- `synthesis/PARENT_ROUTE_240_wave21_maintained_live_frontier.md`, SHA-256 `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.

G558 independently certifies the basic G551 Poisson localization. G559 requires repairs that are binding for G565:

1. the live dual family is `k=K N^o(1)` / a polylog near-top collar, not literally one constant-ratio dyadic `k~K` block;
2. principal character does not vanish identically after multiplicative detection but is fixed-power small;
3. exact resonance is absent for every admissible fixed proper quotient;
4. the advertised Dong--Robles--Zeindler improvement used in one G551 comparison is invalidated and is not used by G565.

### Current literature

Current web verification was used because the task asks for the current theorem frontier.

- Thomas Wright, `arXiv:2604.25177`, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.
- Thomas Wright, `arXiv:2608.27732v1`, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, announced 31 Aug 2026. Current public abstract/metadata advertises a nearly-balanced convolution theorem for imbalance `0<delta<1/68`, improving the predecessor `1/112`, at modulus scale described as `Q=X^(1/2+epsilon)`.
- Fouvry--Radziwill, `arXiv:1811.08672`, *Level of distribution of unbalanced convolutions*, as the predecessor cited by Wright and already audited in the project.

The full Wright-II primary text was not locally cached and direct arXiv full fetch was unavailable in this run. Therefore G565 uses only the public abstract-level frontier as a negative range comparison and does not import any unstated hypothesis into a positive theorem.

## 3. Certified starting geometry

Balanced residual-free M2 has

`Q=N^(1/2)`,
`H=N^(beta-1/2+o(1))`,
`P=N^(beta/2+o(1))`,
`U=P^2=QH=N^(beta+o(1))`,
`4/7<beta<7/12`.

At fixed proper quotient `m0=3`,

`D=Q/3`,
`K=D/H`.

After the exact G551/G558 gcd expansion and h-Poisson,

`d=cd'`, `h=c l`,

and squarefreeness gives

`mu(d)mu(c)=mu(d')`.

Every gcd branch has the same dual length `K=D/H`, and the exact incidence is

`d' | N - 3 k p1 p2`

up to the harmless Fourier sign convention.

G559's correct live collar for requested logarithmic accuracy is

`K L^-B(A) <= |k| <= K L^C(A)`, `L=log N`,

with lower frequencies and upper Fourier tails arbitrary-log negligible.

## 4. Special hostile target `N=2^j`

### 4.1 Automatic units

Every critical `d'` is odd and coprime to 3. If a prime divisor of `d'` divided `k`, `p1`, or `p2`, incidence would force that prime to divide `2^j`, impossible. Therefore

`(k p1 p2,d')=1`

holds automatically on every solution.

This cleans the theorem interface; it is not itself a saving.

### 4.2 Modulo 3

`2^j - 3 k p1 p2 = +/-1 mod 3`.

Hence the full difference and every complementary divisor are coprime to 3. Fixing the multiplier 3 removes one local prime only; no N-power follows.

### 4.3 Resonance

`2^j=3 k p1 p2` is impossible exactly. G559 shows the general reason is `(N,m0)=1` on the admissible proper-projector component.

## 5. Exact 2-adic descent

For nonzero live k, put `t=v2(k)` and write `k=2^t k0`, `k0` odd.

Since `|k|=N^(1-beta+o(1))<N^(1/2-o(1))`, one has `t<j` for sufficiently large N.

Then

`2^j - 3 k p1 p2 = 2^t ( 2^(j-t) - 3 k0 p1 p2 )`.

The parenthesis is odd because it is even minus odd. Therefore

`v2(2^j-3 k p1 p2)=t`

exactly.

Since `d'` is odd, incidence is equivalent to

`d' | 2^(j-t) - 3 k0 p1 p2`.

This was finite-checked for sample j,k and odd prime factors, but the proof is elementary and infinite.

## 6. High-2-adic tail is arbitrary-log negligible

The number of k in any live interval/collar divisible by `2^T` is `O(K_*/2^T+1)`.

G551/G559's absolute incidence count is linear in the admitted k-family cardinality. Hence the complete contribution of `v2(k)>=T`, with all gcd layers restored, is

`<< 2^-T Q^2 H L^C + Q H N^o(1)`.

Choosing `2^T >= L^(A+C+10)` yields arbitrary-log smallness `Q^2 H L^-A`.

Thus G565 removes every high-2-adic layer and may restrict to

`v2(k)=O_A(log log N)`.

The odd layer `t=0` is constant-density and remains critical. For bounded/polylog t, the transformed exponent `j-t` and k-length change only polylogarithmically, so there is no fixed-power improvement.

## 7. Complementary divisor test

Write the odd core as

`F0=2^(j-t)-3 k0 p1 p2`.

Physical d' is one squarefree divisor of F0 in a central smooth/dyadic shell. Full Möbius inversion over all divisors of F0 vanishes when `|F0|>1`, but the missing complementary divisors have comparable polynomial size. Completing the divisor lattice therefore moves the critical mass to another central shell rather than to a power-small tail.

For squarefree F0 and complementary `e=F0/d'`,

`mu(e)=mu(F0)mu(d')`.

Pairing d' with e is not uniformly cancelling: it cancels for `mu(F0)=-1` and reinforces for `mu(F0)=+1`. No fixed-target theorem controls this sign on the G565 family.

This is only a no-free-formal-inversion warning, not a lower bound for the physical sum.

## 8. Character/spectral shadow

On the main c=1 layer, character detection gives schematically

`sum_{d~D} mu(d)/phi(d) sum_{chi != chi0} overline{chi(2)}^j chi(3) K_chi P1_chi P2_chi`.

The exact lengths satisfy

`K P^2 = D Q = 3 D^2`.

In D-powers:

`K=D^(2-2beta+o(1))`,
`P=D^(beta+o(1))`.

Thus K has exponent `5/6..6/7`, while each prime has exponent `4/7..7/12`.

Ordinary same-character Cauchy plus multiplicative large sieve is exactly conductor-square critical. On prime-d moduli, `mu(d)=-1` is constant, so no random-Mobius heuristic can be the theorem.

The target-specific factor `overline{chi(2)}^j chi(3)` has unit modulus. Since j is fixed adversarially and cannot be averaged, ordinary moment estimates neither gain nor lose from it.

## 9. Pólya--Vinogradov test

Pointwise square-root completion of the long k-character polynomial gives

`|K_chi| << D^(1/2) log^O(1)D`.

Treating `p1 p2` as a semiprime coefficient sequence, the generic multiplicative large sieve gives semiprime energy `D^2 U N^o(1)`. Cauchy over the remaining family yields

`M_j << D^(3/2) U^(1/2) N^o(1) = D^(3/2+beta+o(1))`.

The target is D^2, so the miss is exactly

`D^(beta-1/2)`.

The exact endpoint deficits checked by rational arithmetic are:

- beta=4/7: `D^(1/14)`;
- beta=23/40: `D^(3/40)`;
- beta=7/12: `D^(1/12)`.

Thus square-root cancellation in k alone is insufficient.

Fourier/Gauss completion of K_chi has dual length `D/K=H`; it essentially reopens the original short-h reciprocal coordinate and gives no free power.

## 10. Nearly-balanced convolution map

Compress semiprime `u=p1p2` only for theorem comparison and absorb the fixed multiplier 3 into k. Let

`X=3 K U=N^(1+o(1))`.

Then

`3K=X^(1/2-delta+o(1))`,
`U=X^(1/2+delta+o(1))`,

with

`delta=beta-1/2 in (1/14,1/12)`.

The congruence is `(3k)u == 2^j mod d` with `d~X^(1/2)`.

Wright II, arXiv:2608.27732v1, current public abstract advertises the corresponding nearly-balanced mean discrepancy only for `delta<1/68`, at a modulus scale described as `X^(1/2+epsilon)`. Since `1/68<1/14`, there is no overlap with G565.

A Wright-II-shaped theorem at square-root moduli extending the imbalance to all `delta<1/12-epsilon` would be a strong sufficient future attachment. It would control the absolute discrepancy and hence be stronger than the signed mu(d) target.

## 11. Mode/component ledger

- zero dual mode: exactly absent (G559);
- resonance: exactly absent;
- principal character: power-small, not identically zero (G559 repair);
- nonunit k,p1,p2: automatically absent on incidence support;
- prime square p1=p2: excluded by physical squarefree M2; if inserted, loses one full P factor and is fixed-power small;
- high v2(k): arbitrary-log negligible by G565;
- odd/bounded-v2 near-top collar: remains critical;
- large proper m: already arbitrary-log negligible by hostile-certified Route237;
- primitive m=1 M2: outside G565 and remains open.

## 12. Final theorem target

For every requested A, retain the complete G559 near-top collar and all gcd branches, and remove only the proved high-v2 tail. A sufficient literal incidence theorem is

`sum_c (H/c) sum_{d'~D/c}^sf mu(d') sum_{p1,p2~P} sum_{k in collar, v2(k)<T_A, d'|2^j-3kp1p2} alpha(...) << Q^2 H L^-A`.

Any fixed-power saving is stronger and sufficient.

Main-layer shadow:

`sum_{d~D}^sf mu(d)/phi(d) sum_{chi != chi0} overline{chi(2)}^j chi(3) K_chi P1_chi P2_chi << D^2 L^-A`.

A theorem only for the c=1 shadow does not automatically restore c>1 descendants; G559's guardrail is binding.

## 13. Exact checks

A dependency-free temporary Python calculation (outside the project output scope) verified:

- K exponent relative to D is `2-2 beta`;
- P exponent relative to D is `beta`;
- closest binary imbalance is `delta=beta-1/2`;
- delta runs from `1/14` to `1/12`;
- Pólya--Vinogradov+generic-semiprime bound exponent is `3/2+beta`, with exact excess `beta-1/2`;
- `1/68<1/14`;
- finite instances of `v2(2^j-3kp1p2)=v2(k)`.

Final checker line: `G565 exact checks PASS`.

These finite checks are algebraic guardrails only.

## 14. Research conclusion before freeze

No current audited theorem gives arbitrary-log or fixed-power deletion of the full hostile `m=3,N=2^j` proper-projector component.

The positive G565 contribution is an exact arithmetic narrowing:

- unit/nonresonant local structure becomes automatic;
- all high 2-adic top-dual frequencies are arbitrary-log negligible;
- only odd/polylog-v2 near-top frequencies survive;
- the remaining same-character covariance is still conductor-square critical;
- the closest newly announced nearly-balanced convolution theorem is quantitatively far outside the needed imbalance.

Goldbach remains OPEN.

## Finalization placeholder

RESULT/TRACE were the only intended pre-freeze project artifacts. Final freeze hash, sidecar, scope validation, diff check, secret scan, official durable completion, accidental old-date-record reconciliation, and Goal/session terminal state are recorded below after execution.

## Administrative continuation cleanup

After the mathematical RESULT was frozen and the official Wave22 durable child had already completed, a continuation turn closed the two bookkeeping items left open by tool-time exhaustion:

- verified `goldbach-g565-260831` is `COMPLETED`, bound to logical session `s_ebe62b6c8b564c9c595715e3`, with the frozen RESULT completion reference;
- verified the accidentally created old-date duplicate `goldbach-g565-260830` had no worker and no child-spawn attempts;
- terminalized that duplicate through the typed `child-complete` transition with the non-mathematical reference `superseded-by:goldbach-g565-260831`;
- no browser spawn/send/replay occurred during this cleanup;
- frozen `RESULT.md` was not modified.
