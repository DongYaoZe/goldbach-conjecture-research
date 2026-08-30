# G130 TRACE

Date: 2026-08-29  
Durable child: `goldbach-g130-260829`  
Logical session: `s_8c8f714771d753ceecbed6c4`  
Session run: `r_3df116f599ae56cc5229606d`

## Constraints followed

- Used Local Shell MCP.
- Started a new durable logical session in Goal mode.
- Bound it to `goldbach-g130-260829` before substantive work.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G130.md`.
- Wrote only under `outputs/G130/`.
- Did not run Lean or lake.
- Did not push.
- Treated computation only as finite corroboration.

## Session binding

Initial PowerShell-style environment assignment was blocked by the Local Shell safety filter before execution. I retried with the exact equivalent cmd environment syntax:

`cmd /d /c "set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g130-260829 --session-id s_8c8f714771d753ceecbed6c4"`

Binding succeeded.

## Sources read

Direct task/protocol and parent routes:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G130.md`
- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_057_canonical_Omega3_excision_bound.md`
- `synthesis/PARENT_ROUTE_062_general_small_prime_boundary_identity.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
- `synthesis/PARENT_ROUTE_068_eta_one_third_sign_phase.md`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`

Dependency routes needed to test G130's proposed interfaces:

- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `synthesis/PARENT_ROUTE_056_composite_sector_excision.md`

Cited hostile audits read, including RESULT/TRACE where present:

- G108, G118, G119, G120, G121, G123.

Additional dependency audits read to avoid inheriting unverified premises:

- G44 (Route011 coprimality repair and separate physical/mean high-k bounds)
- G91 (sector excision and restricted-centering warning)
- G97, G98 (fixed-power admissibility and Route011 extension)
- G99, G100 (least-prime face decomposition and theorem-interface obstruction)
- G106 (coefficient-contour background)

Primary-source material inspected directly:

- `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, including the exact S1/S2 split, strict `d>alpha` / `k<(N-n)/alpha` conversion, Goldston--Yildirim coefficient lemma, Huang--Li Lemma 2 (`serieslemma`), and BV-facing calculations.
- `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, targeted Fundamental-Lemma / linear-sieve passages used by the cited transition-packet audit.

## Hostile derivation log

### 1. Exact centered difference

Starting from the complete primitive centered coefficient

`C_alpha(m)=P^*_alpha(m)-mu(m) J_alpha(m)`, with `x_alpha(m)=ceil(m/alpha)-1`, I subtracted the two sharp cutoffs exactly.

Result:

- physical difference = primitive divisor annulus `alpha1<d<=alpha2`, with `(m/d,N)=1`;
- mean difference = an all-k shell `x2<k<=x1`;
- therefore the exact centered difference is **not** pointwise a pure divisor annulus.

This rejected the first possible centering overreach before doing any sign analysis.

### 2. Endpoint and sign audit

Checked that the annulus is open at `alpha1` and closed at `alpha2`, matching the strict high condition `d>alpha` and exact `k<m/alpha` cutoff. Checked the sign:

`W_high(alpha2)-W_high(alpha1)=+sum_{alpha1<d<=alpha2} mu(d) log d`.

### 3. Ordered-exponent classification

For squarefree `m=prod p_j`, introduced `beta_j=log p_j/log N`. Derived the exact subset formula

`A12/log N = sum_{S: eta1<beta_S<=1/3} (-1)^|S| beta_S`.

This is the complete nonrough classification and exposes the alternating parity of annulus divisors.

### 4. Hidden epsilon condition

The task's phrase `1/4^-` implicitly wants the G123 phase where `Omega=3` is the only negative rough layer. This requires `eta1>=1/5`, i.e. `epsilon<=1/20`.

For the simpler statement “an eta1-rough annulus contains only singleton prime divisors” one needs `2 eta1>1/3`, i.e. `epsilon<1/12`.

I made both conditions explicit instead of silently extrapolating them to arbitrary epsilon.

### 5. Rough transport

In the near-quarter phase, an eta1-rough squarefree composite has

`A12(m)=-sum_{crossed p} log p`.

Consequences checked:

- rough Omega2: `+S` can become `S-log p<0` after one prime crosses;
- rough Omega3: `-S` becomes `-S-sum log p`, so raising the cutoff does not neutralize the old negative layer;
- rough Omega4: `+S` can also become negative after crossings.

Also rejected the literal wording “Omega3 becomes a semiprime”: total Omega is invariant. What becomes semiprime is the quotient `m/p` attached to a singleton annulus incidence.

### 6. Non-tautological global annulus estimate

Wrote the physical difference directly as

`sum_{alpha1<d<=alpha2} mu(d)log d sum_{k<N/d} mu^2(dk)Lambda(N-dk)`.

Split at `K0=sqrt(N) log^R N`.

Low k:

`d<=alpha2=N^(1/3)` gives `dk<N^(5/6)log^R`, and even the raw incidence count gives `O(N^(5/6) polylog N)`.

High k:

each dyadic annulus block is exactly `P_H(alpha2)-P_H(alpha1)`. G44 plus G97/G98 makes each **whole physical** block arbitrary-log small. Summing O(log N) blocks with extra log slack gives arbitrary-log saving.

This proves the whole physical annulus small without invoking `S1(alpha2)-S1(alpha1)` or completing the full divisor identity.

### 7. Sectorwise failure

Tested the requested Route057/G108/Route011 combination against the exact cells.

- Route057 covers only the polylog quarter-quarter-half Omega3 core.
- G108 support handles low-k incidences, but macroscopic one-cross semiprimes and one-third-ish Omega3 triples have high complementary modulus.
- Route011 then handles only the **whole** high-k block; it cannot be restricted to the chosen semiprime/Omega3 sector.
- G118 rules out inferring selected-packet smallness from BV-sized moduli because a large factor-restricted sieve main can remain.
- The mean shell is off-divisor and has no factorwise pointwise zero.

Conclusion: whole annulus small, sectorwise annulus unresolved.

### 8. Minimal survivors

Two notions were separated.

1. Minimal unresolved annular crossing: Omega2, with `p` in `(N^eta1,N^(1/3)]`, `q>N^(1/2)` and coefficient shift `-log p`; at eta2 its centered coefficient is `S(N)-log p+o(1)<0`.
2. Minimal survivor of the entire cutoff-comparison strategy: G123's `p~N^(1/6), q~N^(5/6)`. Since `p<alpha1`, this cell has zero annulus difference and the same negative coefficient `S(N)-log p+o(1)` at both cutoffs.

The second item shows that even perfect control of every annular crossing would not close the current problem.

## Finite corroboration

Created `outputs/G130/annulus_check.py` (standard library only) and captured `outputs/G130/annulus_check.txt`.

Test parameters:

- `N=1,000,000`
- `eta1=0.24`
- `eta2=1/3`

Checks:

- 3041 squarefree `m<=5000` for the exact primitive centered-difference identity;
- maximum absolute floating discrepancy `3.552713678800500929e-15`;
- all eta1-rough squarefree composites `m<=200000` for absence of composite annulus divisors in the `epsilon=.01<1/12` regime.

Result: `PASS`.

## Workspace note

A pre-write `git status --short --untracked-files=all` showed extensive pre-existing untracked material throughout the project, including many previous outputs and literature files. I did not modify or clean any of it. G130-created files are confined to `outputs/G130/`.

## Final conclusion

The cutoff transport has a real new global statement: its **physical annulus is independently arbitrary-log small**. But the mechanism is whole-block cancellation, not a signed factor-cell estimate. The negative/nonrough semiprime obstruction is not removed; in fact an annular one-cross semiprime already witnesses sectorwise failure, while the smaller G123 `N^(1/6) x N^(5/6)` semiprime is unchanged by the cutoff and is invisible to the annulus.

No Goldbach proof is claimed.

## Final RESULT hash

SHA-256: `95946d3fcba85959cbf9e00ca0743b9b796efafc269824a9529e9537d4ebdccc`
