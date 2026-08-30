# G334 TRACE

Task: independent hostile duplicate — test whether opening `kappa = mu*mu` genuinely beats the Route125 nonzero Bettin–Chandee wall `beta=10/19` at `A~sqrt(N)`.

Durable child: `goldbach-g334-260830`  
Logical session: `s_9c558ffeb76271f4a1205859`  
Goal-mode run: `r_cbf6a2a8561ca2131b4b8405`

## Independence fence

The task explicitly says G334 is an independent hostile duplicate of G333. I did **not** read:

- `outputs/G333/RESULT.md`
- `outputs/G333/TRACE.md`

No inference below depends on a G333 result.

## T1 — protocol and task

Read:

- `tasks/G334.md`, SHA-256 `141127a65912fdd9b076462c17c2ad3550669e5f280e637ee6cdb7d9cc3d0ba1`
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Constraints kept in force: fixed adversarial even `N`; preserve signs; no Cauchy-first/positive-BDH shortcut; primary-source theorem audit; gcd/zero-mode bookkeeping; no Lean/lake; no push; child write scope only under `outputs/G334`.

## T2 — current parent route reading

Read independently:

- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`, SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`
- `synthesis/PARENT_ROUTE_123_actual_selector_first_log_moment_boundaryization_candidate.md`, SHA-256 `2e2695554de60a9cb3ca008c9dfdca848497d2954b2b099e3e712b6e3cab14d5`
- `synthesis/PARENT_ROUTE_124_quotient_isolating_BC_endpoint_region_candidate.md`, SHA-256 `81dd5ecb3d0a811a1e9f39d1c779571068ee960e1a56e8665b18d73d54d2d8b0`
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`

Route125 was treated only as the benchmark to reproduce, not as proof of the new claim.

## T3 — Bettin–Chandee primary-source audit

Local primary source cache:

- `literature/bettin_chandee_1502.00769_source`
- source is gzip-compressed TeX; it was decompressed temporarily **inside** `outputs/G334`, inspected, then the scratch copy was deleted before final scope validation.

Primary paper: Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1.

Verified from source and arXiv PDF:

- Theorem 1, printed p. 2, equation (1.2).
- coefficients `alpha_m`, `beta_n`, `nu_a` are arbitrary complex coefficients on dyadic intervals;
- reciprocal phase has `(m,n)=1` and nonzero `vartheta`;
- theorem bound is
  `||alpha|| ||beta|| ||nu|| (1+|vartheta|A/(MN))^(1/2)`
  times the two BC terms
  `(AMN)^(7/20+eps)(M+N)^(1/4)` and
  `(AMN)^(3/8+eps)(AN+AM)^(1/8)`.
- Remark 1 allows a controlled smooth perturbation of the phase.

The arXiv PDF theorem page was visually inspected as well.

## T4 — independent reconstruction of the Route125 exponent ledger

On the `g=1` layer, Poisson in `f` gives

`F ~ N/M`, `H ~ AM/N`,

and a nonzero family schematically

`(F/A) sum_{a~A,m~M,h~H} mu(a) kappa(m) gamma_h e(N h mbar/a)`.

With `A=N^alpha`, `M=N^beta`, Bettin–Chandee gives

`E1 = 7/10(alpha+beta) + 1/4 max(alpha,beta) + 3/20`,

`E2 = 7/8(alpha+beta) + 1/8 max(alpha,beta)`.

At `alpha=1/2`, `beta>=1/2`,

`E1 = 1/2 + 19 beta/20`,

hence the certified first failure is `beta=10/19`.

This was obtained before testing the opened convolution.

## T5 — exact rank-one collapse

Expanded

`kappa(m)=sum_{uv=m} mu(u)mu(v)`.

The exact identity

`sum_{u,v} mu(u)mu(v) F(uv) = sum_m kappa(m)F(m)`

shows that if the theorem sees the factor pair only through the product, opening produces no extra coordinate at all. After Poisson, the reciprocal phase depends on the pair through `m=uv` unless one invokes factor-specific structure.

Dependency-free finite check: with `F(m)=m^2-3m+7`, the regrouped identity was verified exactly for all truncations `1<=X<=79`.

## T6 — ordinary BC with one factor fixed

Dyadically wrote

`U=N^rho`, `V=N^sigma`, `rho+sigma=beta`.

Fixing `u~U` and applying ordinary BC to the sparse denominator sequence `n=uv~M` is legal because BC accepts arbitrary coefficients. The coefficient norm drops from `M^(1/2)` to `V^(1/2)=M^(1/2)U^(-1/2)`, but the `U` separate fixed-factor applications must then be summed. Net penalty: `U^(1/2)`.

Thus ordinary BC changes each exponent to `E_i+rho/2`; it cannot improve the wall.

## T7 — Wright fixed-denominator primary-source audit

Read local primary source:

- `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`
- cache metadata `00README.json`, SHA-256 `cfb0ce2902a158f4dc31b5ca53965dcbb5d15f640e302703cd4a219f10556ece`

Primary paper: Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026).

Verified Theorem 2.1, printed p. 4. It treats

`B(M,N,A;R) = sum alpha_m beta_n nu_a e(theta a mbar/(nR))`

with `(m,nR)=1`, `M << N^2`, `R << M^C`, and has the explicit five-term factor recorded in RESULT.

The arXiv PDF theorem page was visually inspected.

## T8 — exact Wright mapping of the opened `g=1` layer

Used reciprocal-fraction identity

`mbar/a + abar/m - 1/(am) in Z`

for `(a,m)=1`, hence

`e(N h mbar/a) = e(-N h abar/m) e(Nh/(am))`.

Finite checker verified the integer identity for all `2<=a,m<80`, `(a,m)=1`.

For fixed `u`, `m=uv`, Wright maps with

- Wright inverse variable scale `M_W = A`;
- free denominator scale `N_W = V`;
- numerator/frequency scale `A_W = H`;
- fixed denominator factor `R=u`;
- phase parameter `theta=-N`.

The condition `(a,uv)=1` matches Wright's `(m,nR)=1`. Importantly, no `(u,v)=1` assumption is needed.

The reciprocal correction `e(Nh/(auv))` is bounded and smoothly separable on the dyadic box; granting its separation for free only makes the hostile no-go stronger.

## T9 — Wright exponent ledger

Set

`eta=alpha+beta-1 >= 0`, `sigma=beta-rho`.

After the Poisson prefactor, `L2` norms, Wright's explicit prefactors, and the outer `u` family, the five powers are exactly

`W1 = alpha + 7 beta/8 + 5 rho/8`,

`W2 = 3 alpha/4 + 9 beta/8 + rho/2`,

`W3 = 21 alpha/20 + 4 beta/5 + rho/2 + 1/20`,

`W4 = 13 alpha/20 + beta + 7 rho/20 + 3/20`,

`W5 = alpha/2 + 11 beta/8 + rho/8`.

All five coefficients of `rho` are positive:

`5/8, 1/2, 1/2, 7/20, 1/8`.

Therefore a polynomial fixed factor always makes the Wright bound worse. The best case is `rho=0`, i.e. no genuine polynomial opening.

At `alpha=1/2`, term 4 is

`W4 = 19/40 + beta + 7 rho/20`.

Necessary condition:

`beta + 7 rho/20 < 21/40`.

Exact arithmetic check:

- BC wall `10/19`;
- best Wright wall `21/40`;
- `10/19 - 21/40 = 1/760`;
- at the BC wall and `rho=0`, `W4=761/760`.

A numerical grid optimization was also run only as a sanity check; it selected `rho=0` and recovered `beta=0.525` as the best Wright boundary at `alpha=1/2`. The proof does not rely on the grid because the positive `rho` coefficients and rational wall are exact.

## T10 — family-count, Cauchy, completion, diagonal checks

Three escape attempts were tested.

1. **Recombine `u`**: exactly returns `kappa(m)`, hence Route125.
2. **Keep `u` fixed**: BC/Wright are pointwise in that family; summation costs its cardinality, with the exact ledgers above.
3. **Cauchy/complete in `u`**: `|sum_u mu(u)T_u|^2 <= U sum_u |T_u|^2`. With only pointwise BC/Wright on the right, this reproduces the family loss. A genuine gain would require a new mean-square theorem across the fixed denominator factor. Expanding such a proposed square creates a same-factor diagonal and a new four-variable off-diagonal reciprocal family. No cited theorem controls it with the required gain. Taking absolute values there would violate the sign-preservation requirement.

Any further completion that attempts to make `u` a fourth theorem variable either flattens `uv`, fixes one factor, or creates additional completed zero/diagonal modes. These are not the already-certified Route125 Poisson `h=0` mode.

## T11 — gcd and zero-mode guardrails

- The certificate is already exact on `g=1`, which is a required layer for the current theorem-by-gcd-layer architecture.
- For `g>1`, opening gives `uv=g m0`; prime factors of `g` can distribute between the two Möbius factors, so `kappa(gm0)` must not be factorized without coprimality. This adds bookkeeping rather than removing the `g=1` obstruction.
- The original Route125 `h=0` mode was not reopened; no contradiction was found.
- `N` remained fixed and entered the reciprocal theorem only as fixed nonzero phase parameter `N` (or `N/g`).
- Dong–Robles–Zeindler arXiv:2601.00292v1 was not used.

## T12 — conclusion before freeze

Independent conclusion: **NO**. Opening `kappa=mu*mu` does not beat `beta=10/19` with the currently attached Bettin–Chandee/Wright machinery. The strongest factor-specific published theorem tested, Wright Theorem 2.1, has the necessary wall `beta<21/40` at `A~sqrt(N)` even before introducing a polynomial fixed factor, and all positive fixed-factor exponents worsen its five terms.

A future improvement would need a genuinely new average over the fixed denominator factor / a four-variable reciprocal-fraction theorem, rather than the algebraic convolution opening alone.

Goldbach remains OPEN.

## T13 — freeze, scope validation, and durable completion

Before completion, the owned directory contained exactly `RESULT.md` and `TRACE.md`; the temporary decompressed Bettin–Chandee scratch file had already been deleted. Scoped Git status showed only the untracked `outputs/G334/` directory.

`RESULT.md` was frozen with SHA-256:

`7B27289FE77207869FC94B237B5094A8491A2B4350DD814F086D510FCA63896A`

LWS accepted that exact frozen hash as the completion reference:

```text
child_task_id: goldbach-g334-260830
durable_task_status: completed
completion_ref: sha256:7b27289fe77207869fc94b237b5094a8491a2b4350dd814f086d510fca63896a
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing. No Lean/lake command was run and nothing was pushed.
