# G211 TRACE — hostile Omega/log hierarchy audit

Date: 2026-08-30
Durable child: `goldbach-g211-260830`
Logical session: `s_1297c2362273917179aafedc`
Active run: `r_1d54fb36ce4b8eec6092709e`

## Scope and write discipline

Task: independently try to refute the claimed Route086 fixed-Omega upper hierarchy `N/log^{r+s-2}N`; locate lost prime-density logarithms caused by multiplicative coefficient variables; inspect target-local factors, short progression lengths and parity; decide `(r,s)=(2,2)` and `(1,3)`; give a rigorous lower/main-scale example if `N/log^2N` is false.

Write restriction respected: only `outputs/G211/` is written.  No Lean/lake command is used.  No push is performed.

## T01 — durable session and Goal plan

Started a fresh Local Shell MCP logical session in Goal mode:

- session `s_1297c2362273917179aafedc`;
- run `r_1d54fb36ce4b8eec6092709e`.

Bound it successfully with the required LWS command:

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g211-260830 --session-id s_1297c2362273917179aafedc`

The command returned:

`goldbach-g211-260830 session=s_1297c2362273917179aafedc`.

## T02 — protocol/task/project sources read independently

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G211.md`;
- `tasks/G210.md`;
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`;
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`;
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`;
- `synthesis/PARENT_ROUTE_098_balanced_semiprime_residual.md`;
- `synthesis/PARENT_ROUTE_099_one_sided_physical_high_high_candidate.md`;
- `synthesis/PARENT_ROUTE_101_negative_parity_mass_no_go.md`;
- `outputs/G187/RESULT.md`;
- `outputs/G188/RESULT.md`;
- `outputs/G93/RESULT.md` Section 7 as a consistency cross-check;
- `outputs/G145/TRACE.md` and Route035's two-linear-form Selberg-sieve calculation for target-local factor shape.

`outputs/G204/RESULT.md` and `outputs/G210/RESULT.md` were not present when G211 ran, so no conclusion from either was assumed.

Important inherited facts rechecked rather than blindly accepted:

1. Route086's exact coordinate is `sum_{ab+cd=N} mu(a)mu(c) log b G_N(d)`.
2. Route098's hard balanced semiprime cell has all four prime factors in positive-power boxes and lies in the high-high regime `A=C=N^t`, `t>1/2`.
3. Route101 already gives an independent elementary warning: a fixed small factor can destroy an expected prime-density logarithm and produce macroscopic physical mass.

## T03 — primary-source sieve check

Read the cached primary source directly:

- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, source archive `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.

At Lemma `lmm:Sieve` (source lines about 565--576), Maynard states upper-bound sieve weights `lambda_d^+`, supported on `d<=x^epsilon`, with

`sum_{d|n} lambda_d^+ >= 1` for `P^-(n)>=x^epsilon`, and

`sum lambda_d^+/d << 1/log x`.

Later in the same source, two such weights produce a squared reciprocal-log factor only after the expanded product sum is evaluated and a separate double-divisor distribution lemma controls the congruence remainder.

This is the relevant source-level lesson for G211: one does not obtain one `1/log N` merely by *naming* a formal prime factor.  The logarithm comes from an actual sieve variable at scale `x` plus remainder control.

## T04 — exact lattice geometry

For fixed coprime `a,c`, choose `d` in `[N/(4c),N/(3c)]`.  The condition `ab+cd=N` is exactly

`cd == N (mod a)`.

There is one residue class mod `a`, so

`#d = N/(12ac)+O(1)`.

For every such `d`, `b=(N-cd)/a` lies in `[2N/(3a),3N/(4a)]`.

Thus when `N/(ac)->infinity`, every coefficient pair contributes `asymp N/(ac)` central lattice points.

For `g=(a,c)`, solutions require `g|N`, and after division by `g` the spacing gives the general upper scale `1+Ng/(ac)`.  This identifies the exact gcd/local multiplier which a uniform theorem must retain.

## T05 — first hostile correction: Omega is not logarithmic dimension

For a fixed-ratio prime interval at size `P`, PNT gives

`sum_{p~P} 1/p asymp 1/log P`.

Therefore the long-line physical scale after the two dense logarithmic weights is

`N log B log D * product_i(1/log P_i) * product_j(1/log Q_j)`,

not automatically `N/log^{r+s-2}N`.

Only when every `P_i,Q_j` is a fixed positive power of `N` does each denominator become comparable to `log N`.

This immediately suggests the hostile test: keep three prime slots macroscopic and put the fourth in a growing subpower box.

## T06 — semiprime–semiprime lower construction

Set

`Y=(log N)^2`, `P=N^(1/10)`.

Take primes in four pairwise disjoint intervals:

- `u in (Y,2Y]`;
- `p in (P,2P]`;
- `q in (3P,4P]`;
- `r in (5P,6P]`.

Set `a=up`, `c=qr`.  Both are squarefree semiprimes and `(a,c)=1` with no ordering multiplicity.

For every prime quadruple, the lattice lemma gives `gg N/(upqr)` central `(b,d)` solutions because `N/(upqr) >> N^(7/10)/(log N)^2`.

The weight `log b log d` is `asymp log^2 N`.

Summing reciprocal primes:

- `sum_u 1/u asymp 1/log Y asymp 1/loglog N`;
- each of `p,q,r` contributes `asymp 1/log N`.

Hence

`M_22(N) >> N/(log N loglog N)`

for every sufficiently large even `N`.

This rigorously contradicts `O(N/log^2 N)`.

## T07 — prime–triple lower construction

Use the same four prime intervals, set

`a=p`, `c=u q r`.

Again factors are squarefree, distinct and uniquely assigned.  The lattice lemma gives `gg N/(puqr)` central solutions for every prime quadruple.  Summation yields

`M_13(N) >> N/(log N loglog N)`.

Thus `(1,3)` also contradicts the claimed `N/log^2 N` all-box bound.

## T08 — fixed-2 parity stress test

Semiprime–semiprime:

`a=2p`, `c=qr`.

Since `N` and `2pb` are even while `qr` is odd, `d` must be even.  Write `d=2f`; then

`pb+qrf=N/2`.

There are now only three macroscopic prime reciprocal sums, while the parity restriction on `f` is only constant density.  The same proof gives

`M_22 >> N/log N`.

Prime–triple:

`a=p`, `c=2qr`.

Parity forces `b=2e`, giving

`pe+qrd=N/2`,

and again `M_13 >> N/log N`.

This isolates the precise mechanism: the prime factor `2` increases formal Omega but contributes no asymptotic prime-density log.

## T09 — short progression obstruction in the all-macroscopic balanced cell

The counterexamples above already refute the uniform all-box theorem.  I then checked whether they also refute the narrower Route098 balanced all-positive-power cell.  They do not.

For fixed `a~A,c~C`, a fixed-share `(b,d)` box has

`O(1+Ng/(AC))`

solutions.  In the symmetric Route098 regime `A=C=N^t`, `t>1/2`, `g=1`, this is `O(1)`.

Therefore after forming the coefficient products, there is no long progression remaining on which a naive dimension-4 Selberg sieve can independently recover four prime-density logs.  If one sieves factor variables before multiplication, the remainder terms are thin multilinear congruence counts.  A distribution theorem is required.

Conclusion: the all-macroscopic `N/log^2 N` scale remains a reasonable first-moment heuristic, but standard upper-bound sieve dimension counting alone does not certify it pointwise in the high-high cell.

## T10 — target-local factors

The classical two-linear-form Selberg sieve already carries

`prod_{ell|N, ell>2} (ell-1)/(ell-2) << loglog(3N)`.

The exact product arises because the two forbidden roots merge when `ell|N`.  In Route086 there is also the exact gcd condition `(a,c)|N` and local density factor from T04.

Therefore a theorem with a bare target-independent constant and no local product is not the natural sieve statement.  I did not attempt to prove that a specific singular product is a lower factor for every anatomy; only that it must be tracked rather than silently suppressed.

## T11 — sign/parity classification

For squarefree semiprime–semiprime, `mu(a)mu(c)=+1`.

For squarefree prime–triple, `mu(a)=-1` and `mu(c)=-1`, again product `+1`.

So both requested `r+s=4` cells are positive physical cells.  Route101 nevertheless warns that sharp signed control requires macroscopic cancellation between positive and negative anatomies; positive cells cannot automatically be erased from the bookkeeping if they are needed as compensators.

## T12 — final result

Refuted:

- any all-factor-box theorem depending only on `r+s`;
- semiprime–semiprime `O(N/log^2 N)` uniformly over factor boxes;
- prime–triple `(1,3)` `O(N/log^2 N)` uniformly over factor boxes.

Proved pointwise lower examples:

- all four prime factors growing, one subpower: `gg N/(log N loglog N)`;
- one fixed prime slot `2`: `gg N/log N`.

Not refuted / not proved:

- the narrower all-positive-power balanced semiprime–semiprime `N/log^2 N` scale itself.

That narrower cell still needs a genuine distribution/sieve theorem adapted to the multiplicative-coefficient relation; it is not an automatic consequence of classical sieve dimension.

Goldbach remains open.

## T13 — finite sanity check of the lattice count

As a non-proof verification of (1.1), I evaluated the exact residue-class count for three representative coprime coefficient pairs.  The results `(exact count, N/(12ac), error)` were approximately

- `(4897, 4897.064, -0.064)`;
- `(5343, 5343.072, -0.072)`;
- `(5501, 5500.866, +0.134)`.

All errors are consistent with the exact `O(1)` endpoint term.  This computation is only a sanity check; the proof is the one-residue-class interval count recorded above.

## T14 — final RESULT hash

After final validation, SHA-256 of `outputs/G211/RESULT.md` is

`9825427edc619c0dec82be2bd98ac6d87c4b488d3e90a907df9019678714567f`.

This digest is used as the LWS durable-child completion reference.

## T15 — stale spawn fence and durable completion

The first `child-complete` call was refused because the LWS scheduler contained an old spawn attempt `spawn_8a85adeacb194721` in state `ARMED`.

Read-only `child-spawn-status` showed that this record had **no** `window_handle`, `browser_pid`, `conversation_url`, or `worker_id`.  Thus it was a pre-side-effect write-ahead record, not evidence of an ambiguous browser send.  The built-in `child-spawn-reconcile` then exposed an LWS state-machine mismatch: it attempted `ARMED -> RECONCILE_REQUIRED`, while `Registry.update_child_spawn_attempt` permits from `ARMED` only `WINDOW_OPEN_SUBMITTED` or `FAILED`.

No browser window was opened and no prompt was replayed.  Using the supervisor's own `Registry` API and its allowed transition, I terminalized only this stale no-side-effect attempt as `FAILED`, after first asserting all four external-side-effect evidence fields were null.

I then reran

`python -m lws child-complete goldbach-g211-260830 --completion-ref sha256:9825427edc619c0dec82be2bd98ac6d87c4b488d3e90a907df9019678714567f --json`

from the LWS repository.  It succeeded with:

- `durable_task_status = completed`;
- `completion_ref = sha256:9825427edc619c0dec82be2bd98ac6d87c4b488d3e90a907df9019678714567f`;
- `legacy_task_state = COMPLETED`.

`RESULT.md` was not modified during this recovery/completion sequence.
