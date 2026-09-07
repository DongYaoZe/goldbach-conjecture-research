# G912 TRACE — hostile integration of unrestricted Ω=7 strict interior

Date: 2026-09-01
Durable child: `goldbach-g912-260901`
Logical session: `s_43a9cc44adbc90b78df68af1`

## Task objective

Hostilely integrate G857/G858/G860 for the unrestricted squarefree seven-prime residual family. Audit the exact canonical scale partition, subpower factors, entropy, Irving Type-I/II assignment, one-count/sign chronology, and endpoint exclusions. Promote only what survives exact fixed-target hostile checking.

## Protocol constraints obeyed

- Fixed one adversarial sufficiently large even Goldbach target `N`; no target averaging promoted pointwise.
- No Lean/lake.
- No push.
- All writes confined to `outputs/G912/`.
- Physical Möbius/kappa/root-number chronology preserved; no sign reused after a positive norm/absolute-value step.
- External theorem used positively read from a primary source.
- Finite diagnostics treated only as diagnostics.
- Goldbach not claimed solved.

## Durable/session chronology

1. Started logical session `s_43a9cc44adbc90b78df68af1` with objective to execute G912.
2. Started Goal plan with five steps: dependencies, mathematical reconstruction, diagnostics, RESULT/TRACE, validation/freeze/completion.
3. Bound durable child successfully:
   `goldbach-g912-260901 session=s_43a9cc44adbc90b78df68af1`.
4. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G912.md`.
5. Read G857/G858/G860 in full; then interrogated G775/G818 for unrestricted-partition ancestry and hostile pre-repair obstruction.
6. Verified prerequisite RESULT files were read-only and matched their SHA-256 sidecars.
7. Read Irving primary TeX directly at `outputs/G483/sources/irving-src/kloost_paper2.tex`.
8. Checked the current arXiv record for `arXiv:1301.6372` on 2026-09-01: v2 remains the current record (submitted 2013-01-27, revised 2013-01-29); no withdrawal/correction marker affecting the used statements was present.
9. Replayed G857 and G858 diagnostic checkers successfully.
10. Wrote and ran `outputs/G912/CHECKER.py`; all exact rational/finite diagnostics passed.
11. Wrote self-contained `RESULT.md` and this `TRACE.md` plus `SOURCE_HASHES.txt`.
12. Final validation/freeze/hash/durable-completion follows below and is recorded after execution.

## Dependency gate

The following frozen project inputs were positively used and hash-checked:

- G857 RESULT: `04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889`
- G858 RESULT: `62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f`
- G860 RESULT: `48af6d383691d85477691d881a611e46bf0042875b7d05f9fb4b23851e5e32e0`
- G775 RESULT: `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`
- G818 RESULT: `2ae7f5193d800badd6132d4a39e58b899e73d06c9f0031e0d19a399215e1c709`
- Irving primary TeX: `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`

Task/protocol hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- task packet: `6a2b5841234f85a03a46cf01aa0430a586bb6fb5e54dee7c1d688a5764f1401f`

No unfinished sibling was used positively.

## Mathematical reconstruction

### A. Exact unrestricted canonical partition

For squarefree `r` with `Ω(r)=7`, order its seven primes uniquely as

`r = π1⋯π7`, `π1<⋯<π7`,

and set `kj=floor(log2 πj)`. The cell decomposition by the seven dyadic indices is exact and disjoint. For `r∈[R,2R)`,

`log2 R - 7 < k1+⋯+k7 < log2 R + 1`.

The index sum has only `O(1)` possible values; choosing six indices then fixes the seventh. Hence the number of nonempty cells is `O((log R)^6)=O((log N)^6)`.

No lower power bound on the individual `πj` is imposed, so cells with one or several `πj=N^{o(1)}` are included.

### B. Hostile-certified hard-modulus repair

G857 strict-blindly and G858 hostilely independently certify the G815 repair on every compact `K⊂⊂(9/16,4/7)`.

Before Irving, the one-copy Type-II packet can be written schematically as

`Σ_{n,r,s,m} D_h(r,s,m) F_h(n/P,r/R,s/S,m/M) e_n(-Nh overline{rsm})`,

where all discrete arithmetic one-count/Vaughan/gcd/target data are in `D_h`, independent of the running hard modulus `n`; the reciprocal phase remains Irving's kernel; remaining hard-`n` dependence is interval/BV smooth data removed exactly by Abel/Stieltjes summation.

For each Stieltjes rectangle, after `ell=rs`, the theorem-facing pair coefficient depends on `(ell,m)` but not `n`. Type I similarly leaves the long coefficient constant on an interval after Abel transfer.

### C. Composition with unrestricted residual cells

Multiplying the discrete array by the canonical selector `1_{r∈C_k}` cannot recreate hard-modulus dependence because that selector depends only on the residual and its unique prime factorization.

- Type II: after `ell=rs`, the cell selector stays inside an `n`-independent joint pair coefficient.
- Type I: after `ell=rd`, the selector remains on the grouped short side; the complementary long coefficient remains source-admissible constant/interval form.
- Subpower internal primes alter only the discrete residual coefficient, not Irving's aggregate theorem lengths.

Thus the G857/G858 certified interface and the unrestricted canonical partition commute exactly.

### D. Irving primary-source guardrail

Direct TeX inspection confirmed:

- fixed-numerator Type II uses coefficient sequences independent of running modulus;
- after Cauchy in the modulus, the `(m1,m2)` coefficient product is outside the reciprocal modulus sum;
- the Archimedean factor is removed by summation by parts, producing a maximum over arbitrary modulus prefixes, so Stieltjes interval atoms are source-compatible;
- Type I requires the long coefficient `beta_m=1`, which is why the project Abel transfer must recover constant/interval structure;
- fixed-depth divisor-function growth in Vaughan pieces is absorbed into source epsilon loss.

This confirms both the old G747 objection and the legality of the G857/G858 repair.

## Exponent audit

Let

`lambda=2 beta-1`, `nu=3/2-2 beta`, `R=N^lambda`, `G=N^nu`, `RG=N^{1/2}`.

Choose `U=N^eta` with fixed positive `eta` on compact `K⊂⊂(9/16,4/7)`.

### Type II

For the smaller Vaughan factor `s=N^delta`, `eta<=delta<=nu/2`, put `theta=lambda+delta`. The restored exponents are

`E1=beta+1/4+theta/2`,
`E2=beta/2+3/4-theta/4`,

with exact deficits

`1-E1=(nu-theta)/2`,
`1-E2=delta/4`.

Since `theta<=lambda+nu/2`, every compact interior has a uniform positive Type-II margin. No internal residual scale occurs in these formulas.

### Type I

With short factor `d<=N^eta`, group `ell=rd`. The dangerous exponent is

`EI=7 beta/2 - 1 + eta`.

For compact `K⊂⊂(9/16,4/7)`, choose `eta>0` below both Vaughan admissibility and the positive Type-I frontier margin. Then `EI<1` uniformly.

At `eta=0`, `EI=1` exactly at `beta=4/7`; for every fixed `beta>4/7`, `EI-1=(7 beta-4)/2>0`.

## Wording repair found by G912

G860's convenient phrase that all post-separation restoration is fixed polylogarithmic is stronger than needed and not hostile-safe. G858 correctly notes that grouped fixed-depth `(r,s)->ell` representation/divisor growth should safely be charged as `N^{o(1)}` or fixed source `N^epsilon`, not universally `L^{C}`.

This does not damage the strict interior. A fixed positive power margin absorbs

`N^{o(1)} L^{O(1)} × O(L^6)`.

Accordingly G912 promotes the theorem in the robust form

`|U_eq_{Ω(r)=7,K}(N)| <<_K N^{1-c_K}`

for some `c_K>0`, rather than insisting on a uniform explicit fixed-polylog restoration ledger.

## Endpoint audit

The exact `beta=4/7` unrestricted endpoint is not promoted.

The unrestricted seven-prime shell has only the whole-family density

`# {r~R: mu^2(r)=1, Ω(r)=7} << R (log log R)^6 / log R = R L^{-1+o(1)}`

at endpoint scale `R=N^{1/7}`; it does not inherit seven independent prescribed-window inverse-log factors.

The optimistic known endpoint replay with `U=V=L^u` gives

`eI(u)=u+3`, `eII(u)=5-u/4`.

Balancing yields `u=8/5` and common exponent `23/5`, far above what is required for `o(N/L)`.

This is only a no-promotion result for the current positive endpoint architecture, not an impossibility theorem for future coherent cross-scale methods.

## Diagnostics

Replayed G857 checker:

`G857_DIAGNOSTICS_PASS`
`typeI_frontier_beta= 4/7`
`material_weight_exponent= -15/2`

Replayed G858 checker:

`G858_DIAGNOSTICS_PASS`
`typeI_frontier_beta= 4/7`
`material_weight_exponent= -15/2`
`abel_random_cases= 560`

G912 checker output:

`G912_DIAGNOSTICS_PASS`
`typeI_frontier_beta=4/7`
`endpoint_unrestricted_log_optimum_u=8/5`
`endpoint_unrestricted_log_exponent=23/5`
`canonical_entropy_toy=PASS`

These finite calculations diagnose algebra and entropy only; they are not the analytic proof.

## Final mathematical verdict

HOSTILE PASS WITH ONE WORDING REPAIR.

For every compact `K⊂⊂(9/16,4/7)`, the full unrestricted squarefree `Ω(r)=7` maintained equality component is promoted with a fixed power saving, including all canonical cells with subpower residual prime factors.

The exact endpoint `beta=4/7`, `beta=9/16`, later Stage-B moving-Gram problems, whole U1 equality, and binary Goldbach remain open.

## Completion record

Final pre-freeze gates passed after removing two harmless Markdown trailing spaces from RESULT metadata:

- `python outputs/G912/CHECKER.py`: PASS;
- `python -m py_compile outputs/G912/CHECKER.py`: PASS; transient `__pycache__` removed;
- trailing whitespace scan: zero findings;
- `git diff --check -- outputs/G912`: PASS;
- scope status: only `outputs/G912/` is new for this child;
- task-scoped Local Shell secret scan: zero findings.

`RESULT.md` was then frozen read-only.

Frozen SHA-256:

`e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`

`RESULT.sha256` contains the same hash and a post-freeze rehash matched.

LWS durable completion succeeded:

- child: `goldbach-g912-260901`;
- `durable_task_status`: `completed`;
- `generation`: 0;
- `protocol_revision`: 1;
- `legacy_task_state`: `COMPLETED`;
- completion ref: `file:outputs/G912/RESULT.md#sha256=e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`.

A final post-TRACE secret/integrity pass is performed after this update. Goldbach remains OPEN.
