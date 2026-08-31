# G641 TRACE

Date: 2026-08-31
Durable child: `goldbach-g641-260831`
Logical session: `s_d7cbebf11916072e4a8515da`

## 0. Scope

Assigned task: direct M1 determinant-fibre spectral attack with the exact common-k selector.
Owned project write scope: only `outputs/G641/`.
Fixed adversarial even target `N` throughout. No target averaging is used. No Lean/lake command is run. No push is performed.

## 1. Starting certified packet

Read the research protocol and Wave27 task/manifest. The analytic starting point is hostile-certified Route289 together with the hostile-certified M1 geometry behind Routes244/248/254/277.

Use

- `Q=N^(1/2)`, `A=Q/K`;
- high determinant quotient `R=Q K^(-o(1))` and `K_R=RK/Q=K^(1-o(1))`;
- only hard determinant-gcd fibres `e=(a,r)=K^(o(1))`;
- large row separation `|Delta|=K^(1-o(1))`;
- low shared physical/conductor gcd and huge lcm;
- own-unit and cross-unit support;
- no shared physical semiprime prime;
- exact centered semiprime coefficients `beta_K^circ` on both sides;
- physical signs `mu(q1)mu(q2)` retained.

The target mean-square scale is `A R K^2 N^(o(1))`; any fixed `K^(-delta)` gain on the surviving component is enough for the M1 component theorem.

## 2. Independent verification of the Route296/G631 selector

After determinant-gcd descent write

`a=e a0`, `r=e r0`, `N=e N0`,

and on one reduced affine state

`q_j=q0+a0 j`, `B_j=B0+c0 j`, `a0 B0-q0 c0=N0`.

For two rows `j1,j2`, let `Delta=j2-j1`, `q_i=q_{j_i}`, `B_i=B_{j_i}` and `g=(q1,q2)`.
The determinant fibre is

`q2 b1-q1 b2=N0 Delta`.

Since `(a0,q1)=1`, `q2-q1=a0 Delta` gives

`g=(q1,q2)=(q1,Delta)=(q2,Delta)`.

Write `q_i=g q_i'`; then `(q1',q2')=1`. Subtracting the `k=0` solution `(B1,B2)` gives

`q2'(b1-B1)=q1'(b2-B2)`.

Hence there is one unique integer `u` with

`b1=B1+q1' u`, `b2=B2+q2' u`.

The original physical common-k pair is exactly

`u=g k`, i.e. `u=0 mod g`.

The additive projector is exact:

`1_{g|u}=(1/g) sum_{s mod g} e_g(su)`.

This was independently finite-checked on 719,686 affine row pairs, 5,037,802 physical selector points and 12,234,662 additive-projector evaluations. No failure occurred. The computation is diagnostic only; the proof is the divisibility argument above.

## 3. New selector-twist guardrail

A potentially dangerous shortcut would be to say that `g` is small and hence each projector mode is automatically a low-conductor twist of one semiprime variable. That is false.

First, `q_i'=q_i/g` need not be coprime to `g`. The finite audit produced 114,410 examples with `(q_i',g)>1`, e.g. `(q1,q2,g,q1',q2')=(4,6,2,2,3)`. Therefore one cannot generally invert `q_i' modulo g` to transfer the projector phase.

There is however an exact transfer identity which does not require inversion. On the determinant fibre,

`e_g(su)=e_{q1}(s(b1-B1))=e_{q2}(s(b2-B2))`.

For a nonzero `s mod g`, the additive conductor in the `b_i` coordinate is at least

`q_i/(q_i,s) >= q_i/g`.

On the live M1 core `q_i` is a near-`Q` quantity up to the already harmless determinant-gcd subpower factors, while `g` is low/shared and can be restricted to `K^(o(1))` at fixed-power resolution. Thus the transferred nonzero projector mode has conductor `Q K^(-o(1))`, not a genuinely small conductor.

This is a structural reason the common-k selector does not by itself make the semiprime problem accessible to a low-level spectral large sieve.

## 4. Primary/current theorem interfaces tested

### 4.1 Blomer-Milicevic residue-class Kuznetsov

Primary Corollary 2 controls complete Kloosterman sums whose modulus lies in one residue class modulo a progression modulus. With `theta=7/64`, its nontrivial progression range for fixed Kloosterman arguments is only `q_prog << X^(3/16-eps)`. The original affine M1 modulus step is `a0~Q/K`, at least `Q^(5/6-o(1))` in the hostile range, so ordinary progression Kuznetsov is far outside range.

The common-u coordinate does have the small residue modulus `g`, but `u` is not itself the Kloosterman modulus in the source theorem. After transferring a nonzero projector mode to a semiprime linear form, its additive conductor is near `q_i`, as Section 3 shows. Thus the small `g` observation does not create a literal source match.

### 4.2 Assing-Blomer-Li Theorem `thm-dr`

The primary theorem is a quintilinear Kloosterman-fraction estimate with two smooth variables `c,d` and one general sequence `b_{n,r,s}`. It can spectralize one reciprocal/Kloosterman family. G641's hard fibre has two centered semiprime linear forms plus two exterior Mobius signs coupled by the determinant/common-u geometry. No literal assignment keeps all four arithmetic structures and the selector inside the source theorem. Treating the second semiprime factor as part of the smooth source weight is illegal.

### 4.3 Bettin-Chandee determinant corollary

The primary determinant corollary is thematically closest:

`m1 n2-m2 n1=Delta`.

But its four slots consist of two smooth derivative-controlled weights `f(m1),g(m2)` and only two arbitrary coefficient sequences `alpha_{n1},beta_{n2}`. After opening the M1 determinant

`q2 p1 t1-q1 p2 t2=N0 Delta`,

there are four genuinely arithmetic structures that must survive the decisive step: `mu(q1)`, `mu(q2)`, and the two prime-times-prime centered semiprime structures. No permutation of the determinant variables places all four into the two arbitrary source slots. In addition, the common-k selector is a coupled relation, not a product of two smooth weights.

Hence Corollary 1 is a genuine determinant near-match but not a source-legal theorem for the G641 packet.

### 4.4 Blomer-Pascadi 2026 fixed-modulus bilinear Kloosterman theorem

The primary theorem gives strong savings for two arbitrary coefficient arrays against complete Kloosterman sums at one fixed modulus `c`. The G641 determinant fibre has varying affine `q1,q2`, two linked semiprime forms, and the outer common-u selector. No exact transform found here converts this into one fixed `c` with two ordinary independent arrays while retaining the physical signs and both semiprime convolutions.

## 5. Why the obvious compressions are not acceptable

1. Dropping the selector and summing all `u` thickens one physical k-line by `g`. At fixed-power resolution `g` may be subpower, so this can be harmless only after a theorem with an explicit fixed saving is already available; it is not itself that theorem and it erases the exact physical one-count state.
2. Replacing `beta_K^circ(B_i+q_i'u)` by arbitrary `L2` coefficients removes the only surviving product structure on the semiprime side. Current fixed-modulus two-array theorems then still do not absorb the varying determinant family and exterior Mobius covariance.
3. Taking absolute values over `(q1,q2)` before the decisive step discards `mu(q1)mu(q2)`. A local fibre saving would be sufficient if one could prove it, but it is a strictly stronger theorem than the global M1 target and is not supplied by the audited sources.
4. The normalized additive projector does not itself cost a factor `g`: if a future theorem is uniform in every `s mod g`, `(1/g) sum_s` restores with no polynomial loss. The real issue is theorem compatibility with the nonzero `u`-twists, not projector cardinality.

## 6. Exact theorem-facing object

For one live outer state put

`L_i(u)=B_i+q_i' u`

and let `I` be the determinant-fibre interval induced by the two physical semiprime windows. Its length is `~g K_R`; the physical points are exactly `u in I, g|u` and have cardinality `~K_R`.

Define the twist covariance

`C_s(X)=sum_{u in I} W_X(u) e_g(su) beta_K^circ(L_1(u)) conjugate(beta_K^circ(L_2(u)))`,

where `X` denotes the complete inherited state (determinant-gcd layer, conductor state, smooth windows and all exact unit/cross-unit/no-shared-prime restrictions).

Then the exact physical fibre is

`C_phys(X)=(1/g) sum_{s mod g} C_s(X)`.

After restoring the live outer variables, the M1 core is schematically but exactly of the form

`S_fib=sum_{X live} mu(q1)mu(q2) W_out(X) C_phys(X)`.

The natural trivial scale is `A R K^2 N^(o(1))`.

## 7. Shortest missing estimate

The shortest sufficient theorem that does not throw away any remaining arithmetic structure is therefore:

> **Determinant-fibre signed covariance theorem.** There exists a fixed `delta>0` such that, uniformly on the hostile-certified large-separation / low-gcd / high-lcm / cross-unit / no-shared-prime M1 core and uniformly through the small common-gcd projector,
>
> `| sum_{X live} mu(q1)mu(q2) W_out(X) (1/g) sum_{s mod g} C_s(X) |`
>
> `<< A R K^(2-delta) N^(o(1)).`

This is exactly the inherited M1 mean-square target written in the common-u coordinate. It is weaker and safer than demanding pointwise cancellation on every individual fibre.

A stronger but simpler sufficient local theorem would be

`C_phys(X) << K_R K^(-delta) N^(o(1))`

uniformly in every outer state. That would close the component without using the exterior Mobius signs, but no audited theorem proves it and it is not the minimal target.

A trace/Kuznetsov implementation of the minimal target must therefore be a genuinely determinant-relative/two-structure transform: it has to retain the two semiprime convolutions and the exterior `mu(q1)mu(q2)` covariance, while tolerating the exact `u mod g` projector. Ordinary one-level Kuznetsov, fixed-modulus bilinear Kloosterman, and the current determinant corollary each lose at least one of these required coordinates.

## 8. Status

No current audited theorem yields a fixed `K^-delta` on the complete G641 core. The new contribution is a source-level negative certificate plus two exact theorem-design guardrails:

- the physical common-k selector is independently verified and may be inserted by the normalized additive projector with no automatic `g` loss if twist-uniformity is available;
- a nonzero small-g projector twist becomes a near-full-conductor additive twist when transferred to either semiprime linear form, so "small g" is not itself a low-conductor spectral breakthrough.

Whole M1 remains OPEN. Goldbach remains OPEN.


## 9. Reproducibility / terminal-work note

A large in-memory diagnostic run before artifact writing checked 719,686 affine row pairs, 5,037,802 physical selector points and 12,234,662 projector evaluations, with 114,410 examples where one reduced slope `q_i'` was not invertible modulo `g`. It completed successfully; it is evidence only.

The first artifact `CHECKER.py` reproduced the same identities on that large scale but additionally looped over every projector phase and exceeded a 90-second task timeout. It was replaced before freeze by a fast deterministic checker with the same algebraic assertions. The final checker completed in about one second and recorded:

- 13,344 affine row pairs;
- 66,720 physical-selector checks;
- 120,096 additive-projector checks;
- 150,534 phase-transfer checks;
- 2,138 noninvertible reduced-slope examples;
- terminal line `ALL G641 FINITE CHECKS PASSED`.

The finite checker is diagnostic only. The exact selector, projector, and phase-transfer identities are proved in RESULT Sections 2--3.

The mathematical conclusion is negative with a sharpened theorem interface: no audited current spectral theorem yields a fixed `K^-delta`, and the exact missing estimate is the determinant-fibre signed covariance target retaining both centered semiprime structures, exterior `mu(q1)mu(q2)`, fixed target, and the normalized common-u projector.

## 10. Final RESULT freeze

RESULT.md frozen read-only before digest.
SHA-256: `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506`.
RESULT.sha256 written from the frozen digest. No subsequent RESULT.md edits permitted.

## 11. Terminal validation record

Frozen RESULT read-only validation passed with SHA-256 `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506`; `RESULT.sha256` matches. Exact task-owned file set is `CHECKER.py`, `CHECKER.txt`, `RESULT.md`, `RESULT.sha256`, `SOURCE_MANIFEST.txt`, `TRACE.md`. UTF-8/content/checker/scope checks passed. Equivalent repository secret scan was clean. Final editable-file `git diff --check` is rerun after this record. No Lean/lake and no push.
