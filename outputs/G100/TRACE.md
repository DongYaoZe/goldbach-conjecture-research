# G100 TRACE

Date: 2026-08-29  
Durable child: `goldbach-g100-260829`  
Logical session: `s_2406fca7a71804154e79a9f8`  
Active run: `r_573ee673da31ace58f32fd93`

## Scope and invariants

- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- LWS repo: `D:\Documents\tools\localshell-web-supervisor`
- Write scope: **only `outputs/G100`**.
- No Lean/lake.
- No push.
- The workspace already had substantial unrelated dirty/untracked state before G100; it was treated as baseline and was not cleaned, reset, or modified by this child.

## Chronology

1. Started a fresh durable logical session in Goal mode. An initial session-start wording was rejected by the Local Shell safety filter before any repository mutation; a neutral formulation then succeeded. Session id: `s_2406fca7a71804154e79a9f8`.
2. Bound the requested durable child from the LWS repository with:
   ```powershell
   $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g100-260829 --session-id s_2406fca7a71804154e79a9f8
   ```
   Exit code 0.
3. Read `tasks/G100.md`, `00_RESEARCH_PROTOCOL.md`, and the initial `git status --short`. No cleanup/reset was performed.
4. Read the canonical route notes:
   - `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
   - `synthesis/PARENT_ROUTE_033_weighted_large_residue_short_prime_typeII.md`
   - `synthesis/PARENT_ROUTE_050_Omega4_binary_Mobius_kernel.md`
   - `synthesis/PARENT_ROUTE_058_low_k_BV_mirage.md`
   - `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`
5. Read the required prior audits/results: `outputs/G55/RESULT.md`, G56, G60, G63, G65, G87, and G90.
6. `outputs/G99/RESULT.md` was initially unavailable. Read `tasks/G99.md` and independently rederived the least-prime two-face map from Route006.
7. The independent derivation obtained
   \[
   W_{\rm high}(pr)
   =(\log p)\sum_{e\mid r,e>\alpha/p}\mu(e)
   +\sum_{e\mid r,\alpha/p<e\le\alpha}\mu(e)\log e.
   \]
   It also exposed the centered face mismatch: `p|d` has outer modulus `v` and endpoint `N-alpha*v`; `p|k` has outer modulus `p*v` and endpoint `N-alpha*p*v`.
8. Read ABL primary source `literature/assing_blomer_li_2005.13915.tex`, including its Titchmarsh theorem, character-convolution theorem, PrimeAP theorem, Kloosterman theorem `thm-dr`, Type-II proposition, and automorphic shifted-convolution statements.
9. Read `literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex` around the unbalanced-convolution theorem and parameter ranges.
10. Read Maynard III directly from `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`, without extracting files into the repository. Verified the full-prime and Type-II factor inequalities.
11. Read cached primary text `outputs/G38/runbo_li_2602.20917.txt`. Verified Runbo Li Theorem 1.1 uses arbitrary divisor-bounded bilinear modulus weights, conditions `Q1^2 Q2 < x^(1-eps)` and `Q1^7 Q2^12 < x^(4-eps)`, and is stated for a **fixed** nonzero integer residue `a`.
12. Current web/arXiv metadata was checked on 2026-08-29 for Runbo Li 2602.20917, Thomas Wright 2604.25177, Blomer–Pascadi 2607.24311, Zhiyuan Yang 2608.13299, and Zongkun Zheng 2512.22798. Yang's current displayed bounds retain fixed-residue dependence.
13. Created `outputs/G100/side_map_check.py` and ran it. It checked 23,465 finite squarefree least-prime cases symbolically in the independent logarithm basis. Output `side_map_check.txt`: PASS.
14. Created `outputs/G100/interface_check.py` and ran it. Output `interface_check.txt` records:
    - Route033 prime-side post-Cauchy power saving `7/2000` at `nu=.01`, but semantic side fail;
    - Runbo root geometry at `u=.49,p=.01`: `2u+p=.99<1`, `7u+12p=3.55<4`, total exponent cap `.505`;
    - Maynard weak full-prime geometry fails at the long `.49` factor;
    - Wright's short numerical threshold `.01<1/56` passes but lies on the wrong convolution side.
15. Rechecked G99. `outputs/G99/RESULT.md` had appeared with SHA-256 `4B7781C4DDB30C697C06CADC2D24CF630F8AE2B8696643AF894EEE10875F3B2F`. Its exact formulas, squarefree modulus `pugc^2`, transition strip, and reciprocal parity cancellation agree with the independent G100 side map. G99 additionally proves that the fully mutual-high odd-`Omega(r)` sector cancels exactly; that fact was incorporated into this theorem audit.
16. Completed the theorem-interface classification in `outputs/G100/RESULT.md`: no current audited theorem closes the hard bulk/boundary. The strongest genuine size near-hit is Runbo Li; fixed-residue dependence and the missing quotient interfaces prevent application to Goldbach. ABL supplies the complementary large-residue near-hit but not arbitrary complement weights. Maynard is uniform in residue but lacks full-prime coverage for generic `p=.01,u=.49` modulus geometry.
17. An initial attempt to write `RESULT.md` and `TRACE.md` through one very long shell command exceeded the Windows command-length limit and made no such write. The files were then written with the Local Shell direct UTF-8 file writer, still confined to `outputs/G100`.

## Key hostile checks

- Did **not** identify complement `p|N-n` with a Heath–Brown factor of the prime variable.
- Did **not** import Route033's `x^(-7/2000)` saving into G100; it is only a wrong-side control comparison.
- Did **not** call Runbo Li's geometric size pass a theorem application; fixed-residue dependence is fatal for `a=N~x`.
- Did **not** call the G99 transition strip “proved by BV”; only its modulus geometry is BV-compatible. Exact rough/squarefree quotient and filtered-mean control remain.
- Did **not** replace the complete high coefficient by `-W_low`; that is the forbidden Goldbach tautology.
- Did **not** filter the Route006 mean and silently reuse the same centered discrepancy.
- Did **not** claim a transform-independent Kloosterman modulus smaller than `q=pugc^2`.

## Artifacts

- `outputs/G100/RESULT.md`
- `outputs/G100/TRACE.md`
- `outputs/G100/side_map_check.py`
- `outputs/G100/side_map_check.txt`
- `outputs/G100/interface_check.py`
- `outputs/G100/interface_check.txt`

## Final verification and completion

- Final `RESULT.md` SHA-256: `06DCF76E4356E0DCA8CDD11CA0698BAA2BF183328D8A080571B778EF76ED5015`.
- Scoped Git status after writing: `?? outputs/G100/`; the directory contains exactly the six expected G100 artifacts listed above.
- Re-ran `side_map_check.py`: PASS.
- Re-ran `interface_check.py`: exponent/interface checks unchanged.
- Durable completion command:
  ```powershell
  $env:PYTHONPATH='src'; python -m lws child-complete goldbach-g100-260829 --completion-ref 'sha256:06DCF76E4356E0DCA8CDD11CA0698BAA2BF183328D8A080571B778EF76ED5015' --json
  ```
- LWS returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, generation 1, protocol revision 4, with the exact RESULT hash as `completion_ref`.
- No Lean/lake command was run. No push was performed.
