# G863 TRACE — prime minor arcs with structured moving support masks

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g863-260901`
Logical session: `s_75b9589b9251375be2a8bbd7`
Write scope: `outputs/G863` only.

## 0. Session / protocol

- Started a new Local Shell durable logical session in Goal mode.
- Bound LWS child id with
  `python -m lws child-bind-session goldbach-g863-260901 --session-id s_75b9589b9251375be2a8bbd7`.
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G863.md`, `tasks/G863_PROMPT.txt`, and the Wave35 manifest.
- Fixed one adversarial even target `N`; no target averaging was used.
- No Lean/lake. No push.
- All writes are confined to `outputs/G863`.

## 1. Dependency gate

Read the frozen maintained Stage-B chain needed to identify the theorem interface:

- G724 — two-sided slope aggregation / projective Stage-B criterion;
- G752 — source-class repair and arbitrary bounded-coordinate phase counterexample;
- G776 — proposed shell-replacement / low-rank closure;
- G812 — duplicate positive attempt;
- G813 — hostile rejection: exact moving discrete `w_n` family not separated into source-legal hard-prime coordinates;
- G814 — off-shell/main-functional legality repair;
- G645/G657/G671/G673/G674/G706 — maintained exact physical typing and reciprocal-phase chronology;
- G529 — earlier structured pre-Cauchy theorem target, for ancestry comparison.

Immediate Wave35 siblings G861/G862 were checked twice during the run. `outputs/G861` and `outputs/G862` were absent at both checks, so no sibling result was used, even provisionally.

G824/G830 were not used positively or otherwise in the mathematical derivation.

## 2. Exact obstruction inherited from G813

Maintained ancestry keeps

`alpha_n(h,r,p)=c_h mu(r) w_n(h,r,p)`

with `w_n` deliberately containing prescribed one-count/support selectors, smooth/localizer factors, gcd/numerator restrictions, fixed-target information and any still-live physical factor. G813 correctly blocks an invocation of Helfgott on arbitrary scalar coordinates of this family.

G752's phase-coded example shows that boundedness or even low vector dimension cannot replace a source condition: `t_n=e(-cn alpha0)` aligns perfectly at `alpha0`.

The task therefore became: find a source condition on the **whole moving kernel** which does not require arbitrary scalar decomposition.

## 3. Primary-source search and audit

### Vaughan

Read the authored primary text of R. C. Vaughan, *The Hardy-Littlewood Method*, 2nd ed., Cambridge Tracts in Mathematics 125 (1997), Chapter 3, Theorem 3.1. The theorem gives the classical bound

`sum_{p<=x} log p e(alpha p) << log^4 x (x q^-1/2 + x^(4/5) + x^(1/2) q^(1/2))`

when `alpha` has a reduced rational approximation `a/q` with `q<x` and error at most `q^-2`.

Current source/status check on 2026-09-01:

- Cambridge Core lists the second edition and its current digital record, DOI `10.1017/CBO9780511470929`;
- print publication 1997, online publication record 2009;
- no correction/withdrawal issue surfaced.

### Helfgott

Rechecked H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252. Current arXiv record is v4, last revised 2013-12-30. Main Theorem is explicitly for a smoothed von-Mangoldt sum with the printed `eta_2` weight. It corroborates that strong minor-arc prime cancellation is available in a controlled source class, but G863 did not extrapolate its theorem to arbitrary masks.

No external theorem beyond the scalar prime exponential-sum input is needed for the new extension.

## 4. Uniform prefix lemma

For desired strength `B`, set `Y=L^(2(B+8))` and use Dirichlet approximation for `c alpha` with `Q=P/Y`.

Outside the enlarged polylog major set, the Dirichlet denominator satisfies

`Y < q <= P/Y`.

Vaughan then gives uniformly for every prefix endpoint `t in [P,2P]`

`|sum_{P<p<=t} log p e(cp alpha)| << P L^(-B-2)`.

The fixed bounded multiplier `c` only enlarges global rational denominators by `O_c(1)`, so this is compatible with G724's ordinary polylogarithmic major geometry.

## 5. Key new observation: Abel acts on the whole kernel

Enumerate hard primes `n_1<...<n_J`. For fixed `alpha`, put

`A_j(alpha)=sum_{i<=j} log n_i e(c n_i alpha)`.

For an **arbitrary alpha-dependent moving kernel** `K_{n_j}(alpha)`, discrete Abel gives exactly

`sum_j a_j K_j = A_J K_J + sum_{j<J} A_j (K_j-K_{j+1})`.

Therefore the only coefficient norm needed by this argument is

`||K_last||_L1(minor) + sum_j ||K_{next}-K_j||_L1(minor)`.

If this is `<=P L^C`, arbitrary fixed logarithmic saving follows by choosing the scalar minor-arc strength larger than `A+C`.

This avoids any tensorization in `n`.

## 6. Physical Hilbert reformulation

Write the complete short kernel as

`K_n(alpha)=F_n(alpha) G_n(-alpha)`.

G724 product injectivity gives exact Parseval:

`||F_n-F_m||_2^2 = sum_{A,p}|u_n(A,p)-u_m(A,p)|^2 Lambda(p)^2`.

Cauchy gives

`||K_m-K_n||_1 <= ||F_m-F_n||_2 ||G_m||_2 + ||F_n||_2 ||G_m-G_n||_2`.

Hence natural `sqrt(P) polylog` size plus `sqrt(P) polylog` **total prime-indexed Hilbert path length** on each side implies the direct kernel BV condition.

For literal support masks `1_{S_n}`, the corresponding sufficient boundary test is the sum over consecutive hard primes of the square root of the weighted symmetric-difference mass.

## 7. Why this is materially weaker than low projective rank

- The vector span of the `u_n` may have polynomial dimension.
- The theorem uses path length, not dimension.
- A high-dimensional slowly moving path is allowed.
- A rank-two family with a phase-coded coordinate can fail, matching G752.

Also derived a projective-BV corollary: if a partial separation exists, the scalar source seminorm can be taken to be the prime-indexed BV norm of the hard-prime coordinate.

## 8. Physical attachment audit

Known pieces are favorable but insufficient for certification:

- reciprocal modular phase: already exactly removed on shell;
- surviving reciprocal factor: independent of hard prime;
- hard-prime Vaughan packet: reassembled to genuine prime/von-Mangoldt family;
- many unit/gcd restrictions: automatic or sparse on the strict scale;
- cross-slope `(A,B)=1`: separately log-projective.

However the maintained frozen files do not give a literal formula from which the total variation of every residual one-count/support/target mask can be bounded. Therefore G863 does not assert the physical BV hypothesis.

This leaves a crisp successor calculation:

`V_F = sum_consecutive_hard_primes ||F_{n'}-F_n||_2`.

PASS at `V_F <= sqrt(P) log^C P` closes the minor arcs by G863. A fixed-power excess refutes this direct route.

## 9. Off-shell / main-term discipline

G814 remains binding. G863 does not assert arbitrary shell replacement and does not identify the major main. The theorem controls the minor integral for the same complete theorem-facing kernel placed into it. A future physical attachment must separately ensure the chosen kernel is legal and main-compatible on major arcs.

## 10. Diagnostics / output

Created and ran `CHECKER.py`. Output:

```text
PASS discrete Abel identity
PASS toy Ap injectivity
PASS Vaughan polylog exponent ledger
G863 diagnostics PASS (finite checks are diagnostic only)
```

Wrote:

- `RESULT.md` — self-contained theorem, proof, source audit, physical criterion and nonclaims;
- `TRACE.md` — this trace;
- `CHECKER.py` — finite diagnostics only.

## 11. Final freeze / validation

- `CHECKER.py` rerun: PASS.
- scoped `git status --short -- outputs/G863`: only the new task-owned `outputs/G863/` tree.
- scoped `git diff --check -- outputs/G863`: PASS.
- task-scoped native secret scan before freeze: zero findings.
- `RESULT.md` frozen read-only: PASS.
- frozen RESULT SHA-256: `47323b01213efb29c31489dbba3057de0c5cea9d93354946fbde371d2a642277`.
- `RESULT.sha256` written in standard `sha256sum` style and rehash matched frozen bytes.
- owned files at freeze: `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- mathematical status remains: new source-legal BV minor-arc theorem proved; exact physical `w_n` BV attachment OPEN; physical Stage B and Goldbach OPEN.
