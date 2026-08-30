# G95 TRACE — hostile off-balanced semiprime coverage audit

Date: 2026-08-29  
Durable child: `goldbach-g95-260829`  
Logical session: `s_5e7599f864cad2d07cb0c3a8`  
Run id: `r_1aa0d44d269c3ca81ab484a8`

## 1. Durable session / Goal-mode setup

Started a **new** Local Shell MCP logical session with objective restricted to G95, then started Goal mode.

Bound the durable child exactly as requested from the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g95-260829 --session-id s_5e7599f864cad2d07cb0c3a8
```

Binding stdout:

```text
goldbach-g95-260829 session=s_5e7599f864cad2d07cb0c3a8
```

Exit code: `0`.

No other workspace output path was used for G95 writes.

## 2. Mandatory files read

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G95.md`
- `synthesis/PARENT_ROUTE_019_FI_neutralization_and_trilinear_core.md`
- `synthesis/PARENT_ROUTE_020_universal_semiprime_nu_one_fifth_mismatch.md`
- `synthesis/PARENT_ROUTE_021_uniform_titchmarsh_mobius_modulus_mismatch.md`
- `synthesis/PARENT_ROUTE_022_semiprime_nu_envelope_and_HB_unavoidability.md`
- `synthesis/PARENT_ROUTE_023_cross_j_HB_cancellation.md`
- `synthesis/PARENT_ROUTE_024_pascadi_blomer_kloosterman_interface.md`
- `synthesis/PARENT_ROUTE_025_joint_regrouping_balanced_semiprime_obstruction.md`
- `synthesis/PARENT_ROUTE_026_semiprime_true_order_large_sieve_log_budget.md`
- `synthesis/PARENT_ROUTE_027_family_size_diagonal_barrier.md`
- `synthesis/PARENT_ROUTE_028_balanced_parity_layer_log_scaling.md`
- `synthesis/PARENT_ROUTE_029_tau5_distribution_frontier.md`
- `synthesis/PARENT_ROUTE_030_nguyen_tau5_smooth_modulus_mismatch.md`
- `synthesis/PARENT_ROUTE_031_small_prime_extraction_and_fivefold_rough_tail.md`
- `synthesis/PARENT_ROUTE_032_medium_prime_gap_partition.md`
- `synthesis/PARENT_ROUTE_033_weighted_large_residue_short_prime_typeII.md`
- `synthesis/PARENT_ROUTE_034_route025_full_coverage_by_medium_gap_partition.md`
- `synthesis/PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
- `synthesis/PARENT_ROUTE_036_balanced_semiprime_exact_nu_window_and_new_HB_witnesses.md`
- `synthesis/PARENT_ROUTE_037_medium_gap_extension_to_balanced_j3_j4.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`
- `synthesis/PARENT_ROUTE_054_low_complement_PNT_average_obstruction.md`
- `synthesis/PARENT_ROUTE_055_post_G65_G81_endpoint_map.md`
- `synthesis/PARENT_ROUTE_056_composite_sector_excision.md`
- `synthesis/PARENT_ROUTE_057_canonical_Omega3_excision_bound.md`

Hostile child results read:

- `outputs/G50/RESULT.md` through `outputs/G58/RESULT.md`
- `outputs/G61/RESULT.md`
- `outputs/G62/RESULT.md`
- `outputs/G63/RESULT.md`
- `outputs/G65/RESULT.md`
- `outputs/G70/RESULT.md`
- `outputs/G89/RESULT.md`

The task requested `G61-G65`, but `outputs/G64/` is absent from the workspace output tree.  This was recorded as a missing source rather than guessed or substituted.

## 3. Primary sources checked directly

### Lichtman

Archive:

`literature/lichtman_2309.08522_source.tar`

Read member `primesAPGold2.tex` directly from the tar archive, including the literal statements of:

- `proposition:MainProp`
- `proposition:DoubleDivisor`
- `lemma:Fundamental`

Key literal hypotheses retained in G95:

- MainProp's four inequalities, including the target-size residue factor `a^theta`;
- DoubleDivisor's `N_1,N_2 >= x^{3 epsilon}` and `Q <= (x/M)^{2/3-3 epsilon}` conditions;
- Fundamental lemma's requirement `q x^epsilon <= t` for an actual rough unweighted variable.

### Maynard

Archive:

`literature/maynard_2006.08250_source.tar`

Read member `Uniform.tex` directly from the tar archive, including the literal statements of:

- `lmm:DoubleDivisor`
- `prpstn:MainProp`
- `prpstn:SecondProp`
- `prpstn:Zhang`
- `prpstn:Triple`
- `lmm:ExtendedTypeII`

Key literal hypotheses retained in G95:

- individual DoubleDivisor: `q <= x^{2/3-epsilon}` for the two displayed divisor variables;
- MainProp: `QR=x^{1/2+delta}`, `R <= x^{1/10-3delta}/log^C`, with the stated `N` window;
- Zhang: `Q_1^7 Q_2^12 < x^{4-10epsilon}` and its near-half `N` window;
- Triple: `M < min(R/x^{4delta}log^C, Q^{1/2}/x^{2delta}log^C)`;
- ExtendedTypeII: `Q_2<x^{1/16-...}` and the strict `Q_3` interval.

The cached Bettin--Chandee item `literature/bettin_chandee_1502.00769_source` is stored in an opaque/binary form that the Local Shell text reader and `tar -tf` did not decode.  I therefore did not fabricate a direct textual read of it.  Its use is limited to the already hostile-audited Route033/G55/G56 medium-prime theorem, and G95 does not strengthen that theorem; it only uses its audited **scope limitation** (medium-prime cells, not the simultaneous four-factor all-gap remainder).

## 4. Provenance hashes recorded before finalization

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  .\00_RESEARCH_PROTOCOL.md
72DF84BDB4E01ADB275635BB70A44F25769D35CCCFF85F32C9D79CF7FB889991  .\tasks\G95.md
A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F  .\literature\lichtman_2309.08522_source.tar
C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0  .\literature\maynard_2006.08250_source.tar
D55D241153A52B96A811EB740C431A6ACDE864086A089A279D388B6C02CA08D3  .\synthesis\PARENT_ROUTE_057_canonical_Omega3_excision_bound.md
25BB705106BCD0442CA0A86D9D3B8769CC2D52FEF945D9036CCA2B7F294709D0  .\outputs\G89\RESULT.md
971DC3EE605319C137C47DFF3C16277D24A98DE8B938C0692AD36FB89631EB5A  .\outputs\G58\RESULT.md
E3AA164FBB63D664CB1C317C922C8608079866002D0520F350F21178CE4E1774  .\outputs\G61\RESULT.md
1635704547FE59CEAB83F76AD66D4BF88B6D5C79223182796D3C3447FEE76856  .\outputs\G63\RESULT.md
78C001061883602450E0292D38854985414670A7B799795443D9E875F8B109E8  .\outputs\G65\RESULT.md
```

## 5. Exact variable-side audit

Used Route006's literal dictionary throughout:

```text
m = N-n = d k
d = high divisor (> alpha)
k = complementary divisor / triangular AP modulus
```

For the canonical `Omega=3` complement

```text
m = p1 p2 p3
D = p1 p2
P = p3
```

the two mutual-high ordered terms are distinct:

```text
(d,k)=(D,P): semiprime is on the high-divisor side
(d,k)=(P,D): semiprime is on the AP-modulus side
```

No theorem about semiprime moduli was credited to the first orientation merely by relabeling `d` as a modulus.

## 6. Factor-ratio parameter and explicit hostile interval

Parameter:

```text
sigma = log(p1)/log N
tau   = log(p2)/log N = 1/2 - sigma
sigma <= tau
```

Selected interval:

```text
I = (121/500, 249/1000) = (0.242, 0.249)
```

Then

```text
p2/p1 = N^(1/2-2 sigma+o(1))
1/2-2 sigma in (0.002, 0.016)
```

so `I` is fixed-power off balance and is disjoint from Route057's polylog shell.

It lies inside G89's canonical fixed-power strip because

```text
g = 1/2 - 3/11.49 = 0.238903394... < 0.242.
```

## 7. Exact Lichtman MainProp slot computation

Ran a Local Shell Python exact-rational audit in memory (no workspace file created).  It enumerated every bundled/separated assignment of the two semiprime prime factors among `Q1,Q2,Q3` and intersected all four zero-slack MainProp inequalities at Goldbach residue exponent `rho=1`.

For the prime-side stress geometry `(0.18,0.18,0.32,0.32)`, the relevant proper subproduct exponents and complete zero-slack feasible `sigma` intervals were:

```text
nu = 9/50  = 0.18 : no assignment feasible
nu = 8/25  = 0.32 : only 9/50 < sigma < 769/3200 = 0.2403125
nu = 9/25  = 0.36 : only 7/50 < sigma < 737/3200 = 0.2303125
```

Because `121/500=0.242 > 769/3200`, the whole selected interval is outside every direct MainProp assignment even before source epsilon losses are restored.

This computation was deliberately over-generous about coefficient legality; literal roughness/Siegel--Walfisz requirements can only remove assignments, not add exponent-feasible ones.

## 8. Maynard exponent checks

### Triple

For a root semiprime with factor exponents `sigma` and `tau=1/2-sigma`, optimizing both `Q/R` orientations gives, for `sigma>1/6`,

```text
C_Triple(sigma) = 1/4 - sigma/2.
```

At the endpoints of `I`:

```text
sigma=0.242 -> C_Triple=0.129
sigma=0.249 -> C_Triple=0.1255
```

The four-factor stress cell's best arbitrary residual exponent is `0.18`, so Triple fails with a fixed exponent margin throughout `I`.

### Zhang

For separated semiprime factors the two orientations give exponents

```text
7 tau + 12 sigma = 7/2 + 5 sigma
7 sigma + 12 tau = 6 - 5 sigma.
```

At the interval endpoints the exact audit printed:

```text
sigma=0.242: 4.71 and 4.79
sigma=0.249: 4.745 and 4.755
```

all strictly above the theorem threshold `4`.

### DoubleDivisor

For the four-factor center `(0.18,0.18,0.32,0.32)`, exposing the two largest factors leaves residual exponent `0.36`, so the displayed pair product has exponent `0.64`.  The individual DoubleDivisor root ceiling is therefore

```text
(2/3)*0.64 = 0.426666...
```

below the required modulus exponent `0.5`.  Lichtman's averaged DoubleDivisor has the same basic ceiling and stricter roughness hypotheses.

## 9. Medium-gap / high-order scope checks

Retained the hostile corrections from G58/G61/G63/G65:

- Route033 proves a localized extracted-medium-prime theorem, not an all-gap theorem.
- Route037/G58's `r=4` all-gap bound is only `N/log^(8/5)N`, short of the safe `o(N/log^2N)` local target.
- G61 high-order HB removes `j<=3` but leaves a stable pure four-unweighted-factor layer, including a relative-open non-quarter region.
- G63's cross-layer stable-tail compression has a relative-open long-`Lambda` survivor and does not directly absorb the reflected Route006 coefficient into Triple.
- G65's best separated `tau2 x tau2` all-gap benchmark reaches only `N/log^(9/5)N` physically and still lacks the actual quotient-Mobius transport.

These are theorem-scope statements; the prime-side effective factors were never identified with the complement prime factors `p1,p2,p3`.

## 10. Hostile conclusion reached

The proposed complete splice fails for two independent reasons:

1. **physical budget:** G89 proves Route056/057 cannot be widened uniformly over a fixed-power internal semiprime strip while preserving the Route010 reserve;
2. **analytic coverage:** the listed Maynard/Lichtman/DoubleDivisor/medium-gap mechanisms do not provide a genuinely proved full-sector theorem on the explicit interval `0.242<sigma<0.249`.

Therefore `RESULT.md` reports an explicit open factor-ratio interval rather than a complete coverage proof.

## 11. Safety / scope record

- No Lean command was run.
- No lake command was run.
- No git push was run.
- No reset/rebase/clean was run.
- G95 workspace writes were restricted to `outputs/G95/TRACE.md` and `outputs/G95/RESULT.md`.
- The result does not claim Goldbach or an impossibility theorem; it classifies the current route splice as open/refuted.

## 12. Final RESULT hash

`ACBFAD557FDBA662F149488A84E2426799A21DFA715E218002A127D38CB12966` (SHA-256 of final `outputs/G95/RESULT.md`).
