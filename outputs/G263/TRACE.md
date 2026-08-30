# G263 TRACE — Dispersion / Fouvry–Iwaniec attack A

Date: 2026-08-30  
Durable child: `goldbach-g263-260830`  
Logical session: `s_67051a09eab4161083be4ca8`  
Active run: `r_0f9ee687718a6a2eca33fdc0`

## Scope / protocol

- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`.
- Task: `tasks/G263.md`.
- Write scope: **only `outputs/G263/`** inside the Goldbach workspace.
- Independent duplicate exclusion: **G264 was not read** (neither RESULT nor TRACE nor task output).
- No Lean/lake command was run.
- No git push was run.
- No shared synthesis, claims, audit, task, or sibling output file was modified.
- `00_RESEARCH_PROTOCOL.md` asks children to leave audit activity, but the user gave the stricter instruction “Only write under outputs/G263”; therefore no write to shared `audit/ACTIVITY.jsonl` was made. This file is the child-local trace instead.

## Durable-session setup

1. Started a new Local Shell logical session:
   - session `s_67051a09eab4161083be4ca8`;
   - run `r_0f9ee687718a6a2eca33fdc0`.
2. Started a Goal-mode plan with steps `bind`, `read`, `work`, `validate`, `complete`.
3. From `D:\Documents\tools\localshell-web-supervisor` ran exactly:
   ```powershell
   $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g263-260830 --session-id s_67051a09eab4161083be4ca8
   ```
   Result: `goldbach-g263-260830 session=s_67051a09eab4161083be4ca8`.

## Project sources read

The following were read independently as allowed parent/project context:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G263.md`;
- `outputs/G116/RESULT.md`;
- `outputs/G118/RESULT.md`;
- `outputs/G120/RESULT.md`;
- `outputs/G121/RESULT.md`;
- `outputs/G117/RESULT.md`;
- `outputs/G122/RESULT.md`;
- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`;
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`;
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`;
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`;
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`;
- `synthesis/PARENT_ROUTE_019_FI_neutralization_and_trilinear_core.md`;
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`;
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`;
- `synthesis/PARENT_ROUTE_096_minimal_post_BC_double_Mobius_theorem_target.md`.

No sibling G264 file was opened.

## Primary-source acquisition and verification

Primary source independently acquired:

- É. Fouvry and H. Iwaniec, *Primes in arithmetic progressions*, Acta Arithmetica 42 (1983), 197–218.
- Source URL used for the cached copy: `https://matwbn.icm.edu.pl/ksiazki/aa/aa42/aa4226.pdf`.
- Cached only within the allowed child scope at:
  `outputs/G263/sources/fouvry_iwaniec_1983_primes_in_AP.pdf`.
- SHA-256:
  `0C6D409366E531638112A7CBA82C1120DCF4EC6D9531C65B9FC3E67D6DD2AD22`.

Following the PDF review protocol, the relevant opening pages were rendered before theorem use:

- `outputs/G263/sources/rendered_fi1983/page_01.png`;
- `outputs/G263/sources/rendered_fi1983/page_02.png`.

Visual inspection established:

- printed pp. 197–198: the paper describes Linnik dispersion and Weil estimates for Kloosterman sums as the mechanism behind the earlier bilinear prime-AP extension, and explains the balanced limiting obstruction for that simpler form;
- printed p. 199: theorem (1.1) is for a **fixed nonzero integer residue `a`** and a **well-factorable finite-order** modulus weight `lambda` of level `Q=x^(9/17-epsilon)`, and gives an arbitrary-log estimate for the weighted ordinary prime progression discrepancy; the implied constant may depend on `a`;
- the source explicitly says arbitrary modulus weights (e.g. the absolute-value BV weight) are not obtained; well-factorability is essential.

The cached primary theorem is used only as a theorem-interface comparison. No Kloosterman/spectral result is invoked beyond its hypotheses, because the exact Goldbach coefficient does not map to the theorem.

## Exact algebra carried out

### A. Fixed-q expansion

Starting from

`S_q(N)=sum_m mu(m) Lambda(N-qm)`, expanded `Lambda=mu*log` to obtain exactly

`S_q(N)=sum_{dk+qm=N} mu(d) mu(m) log k`.

For `g=(d,q)`, `d=g d0`, `q=g q0`, a solution requires `g|N`; with `N=g N0`:

`d0 k + q0 m = N0`, `(d0,q0)=1`.

Therefore:

- `k == N0 * inverse(d0) (mod q0)`;
- `m == N0 * inverse(q0) (mod d0)`;
- the actual Möbius progression modulus is `d0=d/(d,q)`.

This matches the Route118 actual-modulus Type-I deletion and confirms that the G263 dispersion starts only after the already-certified square-root BV range.

### B. Dispersion square

On a residual dyadic/gcd cell `d0~D0`, `k~K`, wrote

`T = sum_d0 mu(g d0) sum_{k == N0/d0 (mod q0)} log(k) mu((N0-d0*k)/q0)`.

Cauchy in `d0` and exact square expansion give pairs `(k1,k2)` with two Möbius values.

Diagonal count:

- at most `K/q0+1` values of `k` per `d0`;
- squared diagonal `<< D0^2 (K/q0+1) L^2`;
- after square root `<< D0 sqrt(K/q0+1) L`.

In a macroscopic cell `g D0 K ~ N` and `K/q0>=1`, this is `~ sqrt(D0 N/q) L`.

Consequences:

- balanced `q=1`, `D0~K~sqrt(N)`: diagonal `N^(3/4+o(1))`, a real fixed-power saving;
- unbalanced `q=1`, `K=2`, `D0~N`: diagonal is `N^(1+o(1))`, no saving.

Off-diagonal exact congruence:

- common residue forces `k2-k1=q0*h`, `h!=0`;
- quotient variables obey `m1-m2=d0*h` (up to sign convention).

Thus the square leaves a two-Möbius affine correlation. No smooth complete Kloosterman sum has appeared. Absolute values would erase exactly the unresolved sign cancellation.

### C. First exact unbalanced obstruction

For the `q=1` hard atom, after the square-root collar:

`S_1^hard(N)=sum_{dk+m=N, d>Q} mu(d)mu(m)log k`, `Q=sqrt(N)L^-B`.

The `k=1` slice vanishes. For `k=2`:

`T_1,2=(log2) sum_{Q<d<N/2} mu(d)mu(N-2d)`.

For even `N=2M`, using `mu(2r)=-mu(r) 1_{r odd}`:

`T_1,2=-(log2) sum_{Q<d<M} mu(d)mu(M-d)1_{M-d odd}`.

This is a fixed-target additive two-Möbius correlation and is the frozen first obstruction. It has neither a `q` family nor a `k` family remaining inside the slice.

### D. Selector q-dispersion audit

From Route118:

- `c_R(1)=1`;
- `c_R(q)=0` for `2<=q<=R`;
- the remaining correction band is `R<q<=Q_A=N^o(1)`;
- `sum |c_R(q)|/q << (log R)^2`.

The standard weighted positive Cauchy inequality

`|sum c_q S_q|^2 <= (sum |c_q|/q)(sum |c_q| q |S_q|^2)`

contains `|S_1|^2` in the second factor. Therefore this standard positive q-dispersion cannot average away the isolated q=1 hard atom.

This does **not** rule out a bespoke estimate for the one fixed signed selector aggregate before Cauchy; Route121 leaves cross-share global cancellation logically open. It does show that a localization-stable / positive-second-moment theorem is at least as hard as the q=1 atom.

### E. Primary FI theorem mapping failure

The direct prime-side exact cell is

`S_q(N)=sum_{n<N, n == N (mod q)} Lambda(n) mu((N-n)/q)`.

The first illegal map to Fouvry–Iwaniec theorem (1.1) is deleting or separating the reflected quotient coefficient `mu((N-n)/q)`. It depends jointly on the prime variable and q. After a multiplicative prime decomposition `n=uv`, it remains `mu((N-uv)/q)`, not q-independent separated bilinear coefficients.

Secondary mismatch: FI theorem (1.1) fixes a common integer residue `a` and lets its constant depend on `a`; taking `a=N` is not uniform in the growing Goldbach target. A q-dependent reduced representative is not the theorem's one common `a`.

The FI modulus level is **not** the issue: the selector q band is subpower and well below `N^(9/17-epsilon)`.

## Result classification

- balanced dispersion diagonal: **proved partial power saving**;
- fixed-q off-diagonal: **exactly reduced to a two-Möbius affine correlation; unresolved**;
- q=1,k=2 slice: **exact fixed-target two-Möbius obstruction**;
- standard positive q-dispersion: **no-go for avoiding q=1**, by positivity of its second moment;
- FI 1983 theorem insertion: **theorem near-miss / coefficient-interface failure before Kloosterman stage**;
- arbitrary bespoke signed cross-q theorem: **not ruled out, but no current theorem supplied**;
- Goldbach: **OPEN**.

## Files created by G263

At the pre-freeze checkpoint (`2026-08-30T12:15:36+08:00`):

- `outputs/G263/RESULT.md`;
- `outputs/G263/TRACE.md`;
- `outputs/G263/sources/fouvry_iwaniec_1983_primes_in_AP.pdf`;
- `outputs/G263/sources/rendered_fi1983/page_01.png`;
- `outputs/G263/sources/rendered_fi1983/page_02.png`.

`RESULT.md` freeze/hash and final write-scope validation are recorded in the terminal section below after they occur.

## Finalization record

### RESULT freeze

`RESULT.md` was frozen before durable completion by setting its read-only attribute and then rechecking its digest.

- frozen path: `outputs/G263/RESULT.md`;
- SHA-256: `02fccf81788488f5bfb13207f7779e6f8ed8d0633cb7c7ea4d255d1cf139cbc8`;
- read-only state at freeze: `True`;
- the digest was recomputed during validation and matched exactly;
- `RESULT.md` was not edited after this freeze.

### Finite algebra sanity check

A pure-Python finite check verified

`mu(N-2d) = -mu(N/2-d) 1_{N/2-d odd}`

inside the `k=2` sum for every even `N` from 20 through 198. An initial optional check using `sympy` failed only because `sympy` is not installed in the Local Shell Python environment; it created no project file and was immediately replaced by the dependency-free check. This computation is corroborative only and is not used as evidence for asymptotic cancellation.

### Write-scope validation

Pre-completion validation enumerated every file in `outputs/G263` and ran scoped `git status --short --untracked-files=all -- outputs/G263`. The only project artifacts created by this child are exactly:

- `outputs/G263/RESULT.md`;
- `outputs/G263/TRACE.md`;
- `outputs/G263/sources/fouvry_iwaniec_1983_primes_in_AP.pdf`;
- `outputs/G263/sources/rendered_fi1983/page_01.png`;
- `outputs/G263/sources/rendered_fi1983/page_02.png`.

No Goldbach-workspace write outside `outputs/G263` was made. The only required mutation outside the Goldbach workspace was the LWS durable-session bind/completion metadata in the separate supervisor repository/state, explicitly required by the task.

No Lean/lake command and no push command was executed.

### Durable completion

Executed from `D:\Documents\tools\localshell-web-supervisor`:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g263-260830 --completion-ref 'sha256:02fccf81788488f5bfb13207f7779e6f8ed8d0633cb7c7ea4d255d1cf139cbc8:outputs/G263/RESULT.md' --json
```

LWS returned:

- `child_task_id = goldbach-g263-260830`;
- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `generation = 0`;
- `protocol_revision = 1`;
- completion reference exactly equal to the frozen RESULT hash/path above.

This is the terminal G263 trace state. Goldbach remains open.
