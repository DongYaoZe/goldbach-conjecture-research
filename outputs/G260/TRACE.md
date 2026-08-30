# G260 TRACE

Task: independent hostile duplicate of the Vaughan-identity route. Explicit instruction: do not read G259.

## Session / protocol

- Started fresh Local Shell durable logical session `s_3eb11b3db2060d23c780d71f`, active run `r_9892929712d4f1060c95b4b2`.
- Started Goal plan and bound durable child `goldbach-g260-260830` with the required LWS command.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G260.md`.
- Honored owner scope: all writes are under `outputs/G260` only.
- Did not run Lean, `lake`, or any push command.
- Did not read G259 RESULT/TRACE.

## Project sources read

Read the cited parent synthesis notes independently:

- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`

Key inherited facts used: Route118 selector compression/tail and reciprocal coefficient moments; Route121 q=1 support isolation; Routes111/117/122 only as comparison/obstruction context.

## Primary theorem audit

First located `literature/murty_vatwani_chowla.pdf`, extracted/rendered p. 115, and visually verified Murty-Vatwani Proposition 3. It gives

`sum_{q <= x^(1/2)/(log x)^B} max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)| << x/(log x)^A`.

Murty-Vatwani attribute this to Siebert-Wolke, Corollary 1. To satisfy the primary-source requirement directly, followed the EuDML full-text link into the Göttingen Digitalisierungszentrum scan of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327-341. GDZ OCR shows `Korollar 1` on printed p. 328, and I downloaded/viewed the actual p. 328 scan. It visibly states the same maximal all-residue Mobius BV inequality, with `k <= x^(1/2)/(ln x)^B`, `max_l`, `max_{y<=x}`, and `B=B(A)`. The scan is retained as `outputs/G260/sources/siebert_wolke_p328.jpg`.

Important audit points: all residue classes, not only reduced ones; maximal endpoint included; `B=B(A)`; no weights in the progression variable. The modern Murty-Vatwani statement independently cross-checks the original formula.

## Independent algebra

Derived, rather than cited, the exact two-parameter Vaughan identity

`Lambda = Lambda_<=V + mu_<=U*log - mu_<=U*Lambda_<=V*1 + mu_>U*Lambda_>V*1`.

Reason: `log=Lambda*1`, `mu*1=epsilon`, and replace `mu_>U=mu-mu_<=U` in the low-Lambda part.

Ran a small finite sign check for all `n<=100` for `(U,V)=(2,2),(3,4),(5,3),(7,7)`; all matched exactly. This check is not used as proof.

Inserted the identity into `S_q(N)=sum_m mu(m)Lambda(N-qm)` and tracked the four exact pieces.

## Modulus / gcd audit

For the first Type-I piece, fixed `(q,d)` gives actual progression modulus `a=d/(d,q)`. Solvability requires `(d,q)|N`; after division the residue is `N_0(q_0)^(-1) mod a`. This residue can be nonprimitive, so the all-residue theorem is genuinely required. Abel summation costs `O(log N)`.

For the second Type-I piece, grouped `D=dr` before absolute values. The grouped coefficient is bounded by `sum_{r|D} Lambda(r)=log D`. The actual modulus is `D/(D,q)`. For a fixed actual modulus, possible physical `D` values are indexed by a divisor of `q`, so multiplicity is at most `tau(q)`.

The same grouping applies to the Type-II piece. Hence every subrange with actual modulus <= the BV threshold is removable; Vaughan does not change the analytic modulus after regrouping.

## Canonical cutoffs and positive region

Set `X_q=N/q`, `H_q=X_q^(1/2)/(log X_q)^B`, `W_q=sqrt(H_q)`, and choose `U_q=V_q=W_q`.

Then:

- first Type I is wholly below `H_q`;
- second Type I has `D=dr<=W_q^2=H_q`;
- Type-II terms with `D/(D,q)<=H_q` are also removable;
- only `d,r>W_q` and `dr/(dr,q)>H_q` survive.

Using Route118 `sum |c_R(q)|tau(q)/q << (log R)^4`, the absolute-value/gcd losses are still arbitrary-log harmless. The small-Lambda endpoint is only `N^(1/4+o(1))`, hence far below `N/log N`.

## q=1 reassembly

For `q=1`, gcd reduction disappears and `d,r>W` automatically implies `dr>H`. Set `t=rk` and `gamma_W(t)=sum_{r|t,r>W}Lambda(r)`. The survivor is exactly

`sum_{d>W,t>W,dt<N} mu(d) gamma_W(t) mu(N-dt)`.

Both `d,t` lie between `N^(1/4)` and `N^(3/4)` up to log powers. This is a genuine Vaughan localization, but the target remains fixed.

## Cauchy audit

For a dyadic block `d~D,t~T`, Cauchy in `d` gives off-diagonal correlations

`C_{t1,t2}(N;D)=sum_{d~D} mu(N-d t1)mu(N-d t2)`

with endpoint intersections.

The diagonal contributes at most `D^2 T log^2 N` to the squared bound, hence at most `N log N/sqrt(W)=N^(7/8) polylog` to the block: harmless compared with `N/log N`.

The off-diagonal is the obstruction. Trivial `|C|<=D` gives only `O(DT log N)<=O(N log N)`. A strong enough log-saving estimate for the fixed-N parallel-linear Mobius family would close this Cauchy step, but no such theorem is currently audited. The fixed target has not been averaged away.

## Final classification before freeze

- exact Vaughan decomposition: proved;
- all actual-modulus/gcd formulas: proved;
- fourth-root Type-I deletion / selector aggregation: proved using source-verified maximal all-residue Mobius BV plus parent Route118 coefficient moments;
- q=1 bivariate reassembly: exact;
- Cauchy diagonal: harmless;
- Cauchy off-diagonal: fixed-target Chowla-type obstruction, open;
- Goldbach: OPEN.

## Freeze / scope validation

- Froze `outputs/G260/RESULT.md` read-only after final edits.
- SHA-256: `4fddc8c99d9829c83e344bec485b78bc60f8d26d5a9e1a9db0c853251464853b`; recorded in `outputs/G260/RESULT.sha256`.
- Immediate recomputation matched the recorded digest.
- Owned output tree at validation: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, and `sources/siebert_wolke_p328.jpg`, all under `outputs/G260`.
- Final workspace status also reports tracked diffs outside G260 (`00_RESEARCH_PROTOCOL.md`, `audit/ACTIVITY.jsonl`) and many concurrent child outputs; this session issued no workspace write operation to those paths. The required LWS child bind/completion operations target the separate supervisor repository/state as explicitly requested.
- No Lean command, `lake`, `git push`, reset/rebase/clean, or sibling G259 RESULT/TRACE read was performed.
- RESULT is frozen; no subsequent RESULT edit is permitted before child completion.
