# G953 TRACE

Date: 2026-09-01
Session: `s_34d8c156fd4b396c55a7d895`
Task: `G953 - New nonseparable I30 relative-trace operator theorem`

## Dependency gate

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G953.md`, `CURRENT_FRONTIER.md`, and `synthesis/PARENT_ROUTE_414_I30_wave35_frontier.md`.

Hash/read-only checks were performed on the positive frozen inputs:

- G649 `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`
- G792 `de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1`
- G837 `ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1`
- G838 `8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1`
- G840 `9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef`
- G886 `b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6`
- G887 `09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181`
- G888 `350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a`

No output from unfinished siblings G949--G952 was used.

## Exact algebra carried forward

1. I30 raw/target energy: `P^6 -> P^(11/2-2delta)`.
2. Top common DFI resource: `Q^-1`, with `Q=P^(1/2+o(1))`.
3. Top clean orbital conductor: `C=P^(2+o(1))`; common-k dual length `H=C^(1/2+o(1))=P^(1+o(1))`.
4. G886 correction: on a fixed repaired orbital cell `Delta=Delta_{d;Lambda,Lambda'}` and does not move with `r,r'` merely from the character/cusp repair.
5. G888 complete-discriminant Bessel is retained only on the clean balanced semiprime fixed-C corridor.

## New derivation

### Weighted fiber theorem

For actual post-DFI squared coefficients `w_z`, define

`W=sum_z w_z`,
`omega=max_delta sum_{z:Delta_z=delta} w_z`,
`D_eff=W/omega`.

Then the sampled weighted discriminant energy is at most `omega` times the complete discriminant energy. Using G888 gives

`sum_z w_z |S_b(Delta_z)|^2 << omega*C*P^o(1)*||b||^2`.

Against pointwise Cauchy `H*W*||b||^2`, the relative factor is

`C/(H*D_eff)`.

This is stronger/more appropriate than raw fiber cardinality because it permits arbitrary nonnegative weights from the exact preceding DFI transform.

### Combined normalization

If G837/G887 contributes `W <= Q^-1+o(1) * W_raw`, the same final energy is bounded relatively by

`Q^-1 * C/(H*D_eff)`.

Matching Route414 `Q^-1*C^-eta` requires

`D_eff >= C^(1+eta)/H`.

At top scales this is `D_eff >= P^(1+2eta)`.

### Sharp obstruction after G886

The physical d family has only `P^(1+o(1))` states. Since `r,r'` do not move Delta on a fixed repaired cell, d-only support has `D_eff <= P^(1+o(1)) = C/H`. Hence the weighted Bessel factor is at best `P^o(1)`, with no fixed transverse saving.

Therefore the pre-G886 exploratory count `q^2 * P ~ C` cannot be used as discriminant-state count after the repair.

### Arbitrary moving-vector saturation

If each state may choose its own h-vector, choose `b_z(h)=conj chi_C(h^2-Delta_z)` on a root-free interval. Then the character trace exactly saturates Cauchy. Hence no abstract Hilbert/operator theorem with arbitrary moving h-vectors can have a fixed `C^-eta` norm saving. This can be tensored with the exact phase-line saturation from G840.

## Successor theorem target

On a fixed clean conductor block, after the full common q/r transform and before final positivity, prove either:

- coherent h-blocks with weighted effective discriminant support `D_eff >= P^(1+2delta+epsilon)`; or
- a direct moving-vector weighted Gram theorem exploiting special arithmetic covariance; or
- a cross-conductor/two-spectrum relative-trace theorem if the extra transverse label moves C.

Since d alone contributes at most P, an additional coherent effective support of at least `P^(2delta+epsilon)` is required in the first mechanism.

## External theorem policy

No new external theorem was used positively. New G953 claims are finite Gram/Hilbert algebra plus a weighted consequence of frozen G888. No web source claim is needed.

## Diagnostics

`CHECKER.py` tests finite semiprime complete Gram bounds, weighted sampling, exact moving-vector saturation, and the exponent ledger.

## Final classification

`PASS_WITH_REPAIR / SHARP OBSTRUCTION`.

The requested unconditional `Q^-1` times additional transverse fixed power is not proved for the actual repaired packet. The task instead returns the sharpest exact weighted theorem and demonstrates why d-only post-G886 transversality cannot close the wall.

I30 OPEN. Goldbach OPEN.

## Final validation

- CHECKER.py: PASS (2026-09-01).
- git diff --check on outputs/G953: PASS.
- forbidden Lean/false-closure grep: PASS.
- secret scan on outputs/G953/*: PASS, zero findings.
- scope: all G953-created artifacts are under outputs/G953; no push performed.

