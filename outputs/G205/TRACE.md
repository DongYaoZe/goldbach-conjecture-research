# G205 TRACE — hostile audit of balanced-semiprime absolute sieve

Date: 2026-08-30  
Durable task: `goldbach-g205-260830`  
Logical session: `s_dbb102e4315350a4c0a0abf4`  
Active run at execution: `r_e2e6b7c266e2fd2de99f10fb`

## Constraints honored

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G205.md` before writing output.
- Child writes restricted to `outputs/G205/`.
- No shared synthesis/audit file edited by this child.
- No Lean/lake/local formalization build.
- No git push.
- Existing dirty/untracked workspace state was inspected but not altered.

## Execution trace

1. Started a **new** Local Shell durable logical session in Goal mode.
2. Bound it with the requested LWS command:
   ```powershell
   $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g205-260830 --session-id s_dbb102e4315350a4c0a0abf4
   ```
   Binding succeeded.
3. Read the governing protocol and task packet independently.
4. Read Route086/093/097/098 only to reconstruct the exact arithmetic cell and exponent corridor. Read companion task packets only for target/source pointers; sibling conclusions were not used as proof.
5. Reconstructed the cell with
   `Q=N^(t/2)`, `B=N^(1-t)`, `17/33<t<9/17`, and equation
   `q1 q2 b + p1 p2 d=N`.
6. Computed finite-field local densities from scratch. For a generic prime `ell` not dividing `bdN`, total solutions are `ell^3-ell`, all-coordinate-unit solutions are `(ell-2)(ell-1)^2`, hence survival `1-4/ell+O(ell^-2)`. This confirms formal sieve dimension four.
7. Derived a pointwise absolute upper bound from scratch:
   - count the outer ordered prime pair `q1,q2` with two prime densities;
   - for fixed `a=q1q2` and `p1`, use `ab=N (mod p1)` to get `O(B/Q)` values of `b`;
   - for each resulting value, `p2` must be a `~Q` prime divisor of one fixed nonzero integer, hence only `O_t(1)` choices;
   - sum `p1` primes and outer pairs to obtain `U_N << N/log^3N`;
   - restore `log b log d` to obtain `W_N << N/log N`.
8. Checked collision layers `p1=q1` or `q2`: they force the collision prime to divide the fixed target `N` and are `O(BQ/log N)`, power-smaller. Repeated squares are absent on Möbius squarefree support.
9. Isolated the missing fourth-log geometry: after the first inner congruence the residual progression length is `K=B/Q`, but `p2~Q` and `Q/K=N^(2t-1)>1`; equivalently `p1p2~N^t>B=N^(1-t)`. Routine AP counts therefore have a dominating `+1` error.
10. Checked ordering multiplicity: at most `2x2=4`, hence no logarithmic loss.
11. Checked coefficient-prime singular-factor inflation: primes dividing `b` or `d` can reduce local dimension, but the normalized product is bounded by powers of `n/phi(n)`, hence only polyloglog-scale in the worst case, not a full `log N`.
12. Constructed a rigorous average-over-target lower example: total weighted tuple mass in fixed boxes is `asymp X^2/log^2X`; grouping into `O(X)` even targets gives some `N~X` with `W_N >> N/log^2N`.
13. Independently checked primary/current literature interfaces:
    - Maynard, arXiv:2006.08250, large moduli with conveniently sized divisors;
    - Bettin–Chandee, arXiv:1502.00769, trilinear Kloosterman fractions;
    - Evans, *Correlations of almost primes*, MPCPS 174 (2023), almost-all-shift `E_2` correlations and parity discussion;
    - Henriot, arXiv:1102.1643 / MPCPS 152 (2012), Nair–Tenenbaum polynomial-value bounds;
    - Montgomery–Vaughan classical prime-pair upper-sieve reference as cited by Evans.
14. Literature-interface result: no checked theorem directly supplies a uniform fixed-`N` fourth prime density for the balanced product-modulus short-progression geometry. This is recorded as a bounded search/no-match, not a proof that no theorem could exist.
15. Wrote `RESULT.md` and this `TRACE.md` in the child-owned output directory.

## Key mathematical checkpoints

- Formal/local prime sieve dimension: **4**.
- Natural unweighted scale: **`N/log^4 N`** (heuristic).
- Natural physical scale after `log b log d`: **`N/log^2 N`** (heuristic; attained for some targets in the average lower construction).
- Uniform pointwise unweighted upper bound proved here: **`O_t(N/log^3 N)`**.
- Uniform pointwise weighted upper bound proved here: **`O_t(N/log N)`**.
- Exact obstruction to routine fourth log: **`p1p2>B`**, or sequentially **`p2 > B/p1`**, by the power ratio `N^(2t-1)`.
- Hostile `Omega(N/log N)` example: **not found**.
- Uniform `o(N/log N)`: **open with checked standard/current interfaces**.

## Claim discipline

- Finite-field local counts: `proved_lemma`.
- Three-log pointwise upper bound and collision estimate: `proved_lemma`.
- Average-over-target lower `Omega(N/log^2N)`: `proved_lemma` (PNT in fixed relative intervals).
- Fixed-target natural main `N/log^2N`: `heuristic`.
- Applicability/no-match statements for named papers: `literature`.
- Missing fourth-log theorem and uniform `o(N/log N)`: `open`.
- Goldbach conjecture: `open`.

## Finalization

The final SHA-256 of `RESULT.md` is `CE7E05D96550A803BBE15A6CE9E2A9841D70B2128BEAD81EF05E1EF6AE53EE81`. The durable completion reference is `sha256:CE7E05D96550A803BBE15A6CE9E2A9841D70B2128BEAD81EF05E1EF6AE53EE81`.
