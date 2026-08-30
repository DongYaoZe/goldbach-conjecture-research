# G133 TRACE — hostile audit of generalized physical alpha-invariance

Date: 2026-08-29  
Durable child: `goldbach-g133-260829`  
Logical session: `s_81dfd0d3b7be1ab2cff0713b`  
Active run: `r_b52e5ee8de4867412227d6c2`

## Scope and write fence

Task: independently audit Route072's claimed arbitrary-logarithmic invariance of the **whole physical high-divisor scalar** between fixed-power cutoffs `alpha_i=N^eta_i`, using only direct annulus support plus legal whole Route011 blocks and not the tautological low-side identity.

User write fence: only `outputs/G133`. The project protocol normally also asks for `audit/ACTIVITY.jsonl`, but the narrower task write fence was obeyed; the complete task trace is kept here instead. No Lean/lake command was run. No push was performed.

## Durable-session setup

1. Started a new Local Shell MCP logical session:
   - session: `s_81dfd0d3b7be1ab2cff0713b`
   - run: `r_b52e5ee8de4867412227d6c2`
2. Bound it from `D:\Documents\tools\localshell-web-supervisor` with:

   `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g133-260829 --session-id s_81dfd0d3b7be1ab2cff0713b`

   The command returned `goldbach-g133-260829 session=s_81dfd0d3b7be1ab2cff0713b`.
3. Started a durable Goal plan and used it through the audit.

## Sources read

Primary task/protocol:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G133.md`

Parent routes:

- `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- `synthesis/PARENT_ROUTE_044_low_divisor_F4_BV_endpoint.md` (not used in the proof; its displayed theorem-interface claim is withdrawn in that file)
- `synthesis/PARENT_ROUTE_062_general_small_prime_boundary_identity.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`
- `synthesis/PARENT_ROUTE_072_physical_alpha_invariance_and_grouping_target.md`

Independent audits/results:

- `outputs/G44/RESULT.md`
- `outputs/G97/RESULT.md`
- `outputs/G98/RESULT.md`
- `outputs/G108/RESULT.md`
- `outputs/G118/RESULT.md`
- `outputs/G119/RESULT.md`
- `outputs/G120/RESULT.md`
- `outputs/G130/RESULT.md`

Primary literature source read locally:

- `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

I checked in the Huang--Li TeX the exact Möbius high/low split, the squarefree replacement, Lemma 1 (Goldston--Yildirim coefficient sums), Lemma 2 (`serieslemma`) and its proof, the finite-`b` coefficient completion, and the high-side complementary-variable formulas. The important source hypothesis for the coefficient sums is `log N << log R`; at `R=N^eta` this is valid for fixed `eta>0` but the constants are not uniform as `eta->0`.

## Hostile checks performed

### A. Exact annulus sign and endpoints

Starting from

`P(alpha) = - sum_{d>alpha} mu(d) log d sum_{k<N/d} mu^2(dk) Lambda(N-dk)`,

I subtracted the two cutoffs directly. The exact difference is

`P(alpha2)-P(alpha1) = + sum_{alpha1<d<=alpha2} mu(d) log d sum_{k<N/d} mu^2(dk) Lambda(N-dk)`.

Checks:

- sign is plus, not minus;
- lower endpoint is strict;
- upper endpoint is closed;
- complementary endpoint remains strict `k<N/d`;
- no use of `S1(alpha2)-S1(alpha1)`.

### B. Primitive/nonprimitive convention

For the primitive Route006 convention, `(k,N)=1` remains inside the annulus. The complete physical scalar differs by the cutoff-dependent nonprimitive packet. G119/G120 establish that the latter is globally arbitrary-logarithmically negligible, while G44 removes it blockwise before BV. Therefore no pointwise equality between primitive and unrestricted physical coefficients was assumed.

### C. Low-k multiplicity and logarithmic weights

With `K0=sqrt(N)(log N)^R`, direct incidence counting gives

`|T_low| <= alpha2 K0 (log N)^2 = N^(1/2+eta2)(log N)^(R+2)`.

I deliberately did not group by `m`, because that can visually introduce a divisor multiplicity. In the original `(d,k)` double sum each incidence is already counted once, so no extra `tau(m)` is missing. Even adding an `N^{o(1)}` divisor bound would leave the fixed-power conclusion unchanged.

For every fixed `eta2<1/2`, the gap `1/2-eta2` supplies a genuine power saving that beats every fixed logarithm.

### D. Does Route011 control the whole physical block?

Yes. This was checked against G44 and the repaired Route011 text, not inferred from the centered theorem.

G44 separately proves:

- whole mean block small;
- whole physical block `P_H` small.

The first Route011 draft had a real AP-main defect: it dropped `(d,N)=1,(c,N)=1` after noncoprime removal. G44 repaired it. The corrected weighted partial sum `V_N(R)` tends to `-S(N)`, and the constant cancels between the two physical interval endpoints. This repaired argument is precisely what makes `P_H` itself small.

### E. Partial top blocks

I checked the dangerous case `alpha<D=N/H<2alpha`. G44's corrected main is

`N{V_N(D)-V_N(alpha)} - H{U_N(D)-U_N(alpha)}`,

so the two singular-series constants cancel even in the partial top block. G97/G98 confirm the same argument for every fixed `0<eta<1/2`.

Thus a block clipped by either `K_i=(N-1)/alpha_i` is legal; no full-block assumption was smuggled in.

### F. Common dyadic blocks and unequal top ranges

Using the same dyadic family for both cutoffs gives exactly

`T_H=P_H(alpha2)-P_H(alpha1)`.

There are only `O(log N)` blocks. Asking Route011 for a few spare powers of `log N` absorbs this loss.

Since `K2<K1`, blocks in `[K2,K1)` have `P_H(alpha2)=0`; their annulus contribution is `-P_H(alpha1)`, itself a legal whole physical block. A block straddling `K2` is merely a partial top block, already covered above. Therefore no macroscopic top mismatch survives.

### G. Uniformity in eta

Pairwise fixed-exponent statement survives. The notation should preferably be

`O_{A,eta1,eta2}(N/log^A N)`.

Two distinct margins obstruct uniformity on the entire open triangle:

- low-k support needs a uniform gap below `eta2=1/2`;
- Huang--Li coefficient lemmas at `R>=N^eta` need a uniform positive lower bound on `eta` if their constants are to be uniform.

Hence the strongest clean uniform statement from existing audits is: for any fixed `delta>0`, uniformly over

`delta <= eta1 < eta2 <= 1/2-delta`, 

one has `O_{A,delta}(N/log^A N)`. No lower bound on `eta2-eta1` is required.

### H. Sectorwise misuse search

G108 and G118 were used adversarially against an overinterpretation of the result. Route011 is whole-block only; factor-restricted packets can have order `N` even with BV-sized moduli. Thus the global physical annulus theorem cannot be applied to semiprime-, least-prime-, transition-, or Omega-restricted subpackets. This does not refute Route072; it defines its exact scope.

## Exact finite checker

Created only under the G133 write fence:

- `outputs/G133/annulus_exact_check.py`
- `outputs/G133/annulus_exact_check.txt`

The checker uses exact formal coefficients in the basis `log(r) log(p)` rather than floating point. It verifies direct physical cutoff subtraction, primitive restoration, common-block subtraction, and low-plus-dyadic reconstruction.

The first run failed at `N=20`, but inspection showed the cause was Python `Counter.__sub__`, which discards negative counts. This was a **test harness representation bug**, not a mathematical counterexample. I replaced it with explicit signed subtraction.

Corrected output:

`PASS 2256 exact annulus / primitive-restoration / common-dyadic cases`

The failed first-run traceback was overwritten in the text capture when the corrected command was rerun, but the failure and cause are recorded here as required by hostile-audit practice.

## Final verdict reached before hashing

- exact physical annulus: survives;
- low-k fixed-power bound: survives for every fixed `eta2<1/2`;
- separate whole-physical Route011 use: legal and explicitly repaired/audited;
- common dyadic summation: only logarithmic loss;
- partial top blocks/top-range mismatch: no macroscopic survivor;
- tautological `S1` subtraction: not used;
- pairwise Route072 claim: survives;
- whole-open-interval exponent uniformity: not certified;
- compact eta-uniformity: certified;
- Goldbach: open.

`RESULT.md` final SHA-256 after verification:

`4f947757a5d6fc1c7871e76a7e90d1cf921837473d8ea4a522101cbf9bee8488`
