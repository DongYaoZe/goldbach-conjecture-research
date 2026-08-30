# G91 TRACE — hostile algebraic audit of Route056 composite-sector excision

Date: 2026-08-29
Durable child: `goldbach-g91-260829`
Logical session: `s_0fa7feb4a8947591dc6f281d`
Active run: `r_d8a2f1666cc0da709470712f`

Scope discipline: only `outputs/G91` was written. No Lean/lake command was run. No push was performed.

## 0. Task and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G91.md`. G91 asks for an independent sign/cutoff audit of Route056's claim that an arbitrary selected set `B` of squarefree composite reflected complements can be excised from the Route006 low/high physical split because the complete fixed-`m` divisor coefficient is exactly zero.

The audit explicitly checks:

- the Möbius/log sign in both halves;
- prime and prime-power exceptions;
- `(m,N)>1` and the later `(k,N)=1` restriction;
- exact `d<=alpha` versus `d>alpha` boundary;
- the common reflected `Lambda(N-m)` weight;
- raw physical sums versus centered Route006 means/discrepancies;
- deletion before versus after mean decomposition;
- the canonical `Omega=3` formulas `W_low=log(p1p2)`, `W_high=-log(p1p2)`;
- whether a counterexample exists.

## 1. Inputs read

Parent routes read:

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_008_joint_margin.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`
- `synthesis/PARENT_ROUTE_054_low_complement_PNT_average_obstruction.md`
- `synthesis/PARENT_ROUTE_056_composite_sector_excision.md`

Prior hostile audits read:

- `outputs/G70/RESULT.md` and the relevant trace material;
- `outputs/G74/RESULT.md` / `TRACE.md` as needed for the reciprocal physical-versus-centered distinction;
- `outputs/G80/RESULT.md` / `TRACE.md`;
- `outputs/G81/RESULT.md` / `TRACE.md`.

Primary source checked:

- Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811v2. The primary paper supplies the Möbius-inversion low/high decomposition context underlying Route006; G91 does not import any new analytic theorem from it.

## 2. First-principles fixed-`m` derivation

Write

`m=N-n`.

The Route006 low piece has, for fixed `m`, coefficient

`mu^2(m) * sum_{d|m,d<=alpha} mu(d) log(1/d)`

which equals

`mu^2(m) * [- sum_{d|m,d<=alpha} mu(d) log d]`.

Define exactly as Route056

`W_low(m)  = - sum_{d|m,d<=alpha} mu(d) log d`,

`W_high(m) = - sum_{d|m,d> alpha} mu(d) log d`.

Because `d<=alpha` and `d>alpha` are a disjoint exhaustive partition of all positive divisors,

`W_low(m)+W_high(m) = -sum_{d|m} mu(d) log d = Lambda(m)`.

This is the standard von Mangoldt/Möbius identity, valid for every `m>1`.

Therefore:

- if `m` is squarefree composite, `Lambda(m)=0`, hence `W_low+W_high=0`;
- if `m=p` is prime, `W_low+W_high=log p`, so prime complements are not excisable;
- if `m=p^a`, `a>=2`, the *raw unmasked* divisor sum is `log p`, not zero, but `mu^2(m)=0`, so the actual `S1/S2` squarefree-replacement contribution vanishes;
- if `m` is composite and not a prime power, `Lambda(m)=0`, but non-squarefree complements are in any case killed by `mu^2(m)` in `S1/S2`.

Thus Route056 is correctly restricted to squarefree composite `B`; its displayed `W_i` omit `mu^2(m)` only because `mu^2(m)=1` on that sector.

## 3. Reflected von Mangoldt weight

For a selected set `B_N` of squarefree composite complements,

`S_i^B = sum_{m in B_N} Lambda(N-m) W_i(m)`.

The same `Lambda(N-m)` multiplies the low and high fixed-`m` weights. Hence

`S_1^B+S_2^B = sum_{m in B_N} Lambda(N-m)[W_low(m)+W_high(m)] = 0`.

No primality assumption on `N-m` is needed for this identity. If `N-m` is a proper prime power, `Lambda(N-m)` is still merely a common nonnegative scalar factor and cancellation remains exact. Proper prime powers matter only when translating the squarefree-replaced weighted convolution back to genuine prime-prime Goldbach representations.

## 4. gcd audit

The raw fixed-`m` cancellation is independent of `gcd(m,N)`.

A finite diagnostic used `N=24`, `m=15`, so `gcd(m,N)=3` and `N-m=9` has nonzero `Lambda(9)=log 3`. Nevertheless

`Lambda(9)[W_low(15)+W_high(15)] = 0`

exactly.

The qualification appears later in Route006: after the exact triangular high-divisor change of variables, `(k,N)>1` terms are discarded as a separately negligible prime-power/gcd sector, and the centered scalar is then written only over `(k,N)=1`. If one attempts sector excision *after* that discard, the surviving primitive part of `S2^B` need not equal `-S1^B` termwise. The exact procedure is therefore either:

1. excise `B` before the `(k,N)>1` removal; or
2. excise only `B` with `(m,N)=1`; or
3. carry the already-audited nonprimitive error explicitly.

For `(m,N)=1`, every divisor `k|m` is automatically coprime to `N`, so this qualification disappears.

## 5. Strict hyperbola boundary

There is no cutoff gap.

- low side: `d<=alpha`;
- high side: `d>alpha`.

If a divisor equals the real cutoff exactly, it belongs to the low side.

Under `m=kd`, the high condition is exactly

`d=m/k>alpha  <=>  k<m/alpha`,

with a strict inequality. For integral `k` this is exactly `k<=ceil(m/alpha)-1`, matching the repaired triangular Route006 formula.

The global outer cutoff `K=(N-1)/alpha` is also compatible: since `m<=N-1`, every physical `k<m/alpha` satisfies `k<K`.

The finite probe deliberately hit equality. For `m=3*5*17=255`:

- at `alpha=17=p3`, `p3` moves to the low side and the canonical Route056 formula no longer applies;
- at `alpha=15=p1p2`, `p1p2` is low, and again the canonical formula no longer applies.

The total still cancels. The issue is only the claimed split formula, which correctly assumes strict `p1p2>alpha` and `p3>alpha`.

## 6. Canonical Omega=3 formula rederived

Let

`m=p1 p2 p3`, `p1<p2<p3`,

with the Route056 canonical root assumptions

`p1,p2=N^(1/4+o(1))`, `p3=N^(1/2+o(1))`,

`alpha=sqrt(N)/(log N)^L`,

`p1p2>alpha`, `p3>alpha`.

The scale assumptions imply `p1,p2<alpha` eventually. Therefore the low divisors are exactly

`1,p1,p2`.

Since `mu(pi)=-1`,

`W_low = -[-log p1 -log p2] = log(p1p2)`.

The high divisors are

`p1p2, p3, p1p3, p2p3, p1p2p3`.

Their coefficients `-mu(d)log d` are respectively

`-log(p1p2), +log p3, -log(p1p3), -log(p2p3), +log(p1p2p3)`.

Summing gives

`W_high=-log(p1p2)`.

This also decomposes exactly as G70/G80 require:

- mutual-high reciprocal pair `d=p1p2` and `d=p3`: `log[p3/(p1p2)]`;
- remaining low-complement high divisors `p1p3,p2p3,m`: `-log p3`;
- total: `-log(p1p2)`.

Thus Route056 equations (5) and (6) survive the hostile sign audit.

## 7. General low-side price is not sign-definite

The exact sector-excision lemma works for *any* squarefree composite `B`, but the low-side term `S1^B` is not automatically positive for an arbitrary sector.

A concrete example is

`m=30`, `alpha=10`.

Then the probe gives

`W_low(30)=-log 2`, `W_high(30)=+log 2`.

So any parent statement describing `S1^B` as a positive "price" must be restricted to a sector with a proved sign. Route056 does this correctly in the canonical `Omega=3` application, where `W_low=log(p1p2)>0` and `Lambda(N-m)>=0`.

## 8. Centering audit: physical cancellation is not a centered pointwise identity

This is the main qualification.

Let `P=S2` denote the exact high physical sum before centering. Route006 writes schematically

`P = M + E`

(after separately accounting for its standard gcd/error sectors), where `M` is the unpartitioned `1/phi(k)` mean and `E` is the signed discrepancy aggregate.

For a selected physical sector `B`, exact excision gives

`P_B=S2^B=-S1^B`.

But there is no pointwise complementary divisor involution for the mean term: the mean contains a contribution for a given `k` even when `k` does not divide the selected `m`. This is exactly the centering warning already present in G70/G74/Route053.

### Finite counterexample to pointwise centered cancellation

The probe used

`N=266`, `m=255=3*5*17`, `n=11`, `alpha=10`, `K=26.5`, `B={255}`,

with `(m,N)=1` and a genuine reflected prime.

It found

`S1^B = +6.493620775724`,

`S2^B = P_B = -6.493620775724`,

so raw excision is exact.

However the natural `B`-restricted Route006-style mean over `(k,N)=1` is

`M_B = +4.436499217672`,

and the associated discrepancy is

`E_B = P_B-M_B = -10.930119993396`.

Thus neither `M_B` nor `E_B` is zero. This is an explicit finite counterexample to any claim that the fixed-`m` physical zero transports pointwise through centering.

## 9. Delete before or after Route006 mean decomposition?

At the level of the exact total, deletion and centering commute **if the bookkeeping is done consistently**, but there are two distinct legal workflows.

### Workflow A: excise raw physical terms first

Use

`r_tilde = S1^{not B}+S2^{not B}+error`.

Then evaluate

`S1^{not B}=S1-S1^B`.

This is the cleanest formulation of Route056.

### Workflow B: keep the original full mean unchanged

Suppose the original high physical sum is `P=M+E`. Delete only the physical sector `P_B`, but retain the same full unpartitioned mean `M`. Then

`P_{not B}-M = (P-M)-P_B = E+S1^B`.

Therefore if the canonical price satisfies

`S1^B=o(N/log N)`,

then the Route008/010 counterexample deficit of order `N/log N` is changed only by `o(N/log N)`. In that precise sense Route056 can remove the physical `B` sector before the dyadic bad-block pigeonhole while leaving the already-evaluated full mean untouched.

Blockwise one may define

`E_H^{not B}=P_H^{not B}-M_H=E_H-P_{B,H}`,

and the sum over `H` has the same global `+S1^B` shift. A negative total still yields a negative block. The physical part of every such block is `B`-free.

### Invalid shortcut: silently re-center the `B`-free sequence

If instead one defines a new factor-restricted mean `M_{not B}` and a conventional centered discrepancy for the restricted sequence, the old Huang-Li/Route006 mean evaluation does not automatically transfer. The missing mean

`M_B=M-M_{not B}`

can be nonzero or large even when the *physical* identity `P_B=-S1^B` is tiny. The finite example above demonstrates this concretely.

So deletion before/after mean decomposition does not alter the exact sum, but it **does alter what can be called the centered discrepancy**. Route056 is safe only if the mean discipline is explicit: excise physically before centering, or keep the old whole mean unchanged.

## 10. Counterexample search

`outputs/G91/sector_excision_probe.py` performs dependency-free exact/numerical checks.

It verifies for every `2<=m<=400` and several integer/noninteger cutoffs that

`W_low+W_high=Lambda(m)`.

It separately checks squarefree composites, canonical `Omega=3`, equality boundaries, a prime, a proper prime power, a gcd example, and the centering example above.

All assertions pass. No counterexample to the raw squarefree-composite excision identity was found because the identity has an exact proof.

The probe *did* produce two counterexamples to overextensions:

1. proper prime power `m=49`: raw `W_low+W_high=log 7`, not zero; only `mu^2(49)=0` kills it in `S1/S2`;
2. centered `B={255}`: `M_B` and `E_B` are both nonzero, so physical zero is not a centered pointwise zero.

It also found `m=30, alpha=10` with negative `W_low`, refuting any general claim that an arbitrary composite sector has a nonnegative low-side price.

## 11. Final hostile classification

- `-sum_{d|m}mu(d)log d=Lambda(m)`: **proved exact**.
- arbitrary selected squarefree composite `B` satisfies `S1^B+S2^B=0` at the raw physical level: **proved exact**.
- reflected `Lambda(N-m)` spoils cancellation: **refuted**; it is common.
- `gcd(m,N)>1` spoils raw cancellation: **refuted**.
- applying excision after dropping `(k,N)>1` without restoring that error remains exact: **refuted**.
- strict `d<=alpha` / `d>alpha` split has a boundary gap: **refuted**.
- equality `d=alpha` belongs to high: **refuted**; it belongs to low.
- prime complements can be deleted by the same zero: **refuted**.
- proper prime powers have zero raw divisor sum: **refuted**; `mu^2` kills them instead.
- canonical `Omega=3` `W_low=log(p1p2)`: **verified exact under the stated strict root conditions**.
- canonical `Omega=3` `W_high=-log(p1p2)`: **verified exact**.
- general squarefree-composite `W_low` is nonnegative: **refuted**.
- physical sector zero persists pointwise after centered `1/phi(k)` subtraction: **refuted**.
- keeping the original whole mean while deleting physical `B` shifts the global discrepancy by exactly `+S1^B`: **proved algebraically**.
- therefore `S1^B=o(N/log N)` would preserve the Route008/010 `N/log N` counterexample deficit after physical excision: **verified as an algebraic implication**.
- the analytic estimate `S1,B3root=o(N/log N)`: **not proved here; remains the Route056 open target**.
- Goldbach conjecture: **open**.

## 12. Completion

Frozen `RESULT.md` SHA-256:

`8c6458890139b63d85ee09c6c8951b86dab07452f1d16e7c2dba7faf596741fd`

Completion reference:

`sha256:8c6458890139b63d85ee09c6c8951b86dab07452f1d16e7c2dba7faf596741fd`

LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, `legacy_task_state=COMPLETED`.
