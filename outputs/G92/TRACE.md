# G92 TRACE — hostile analytic audit of Route056 sector price

Date: 2026-08-29
Durable child: `goldbach-g92-260829`
Logical session: `s_d3bdbea9021d756a2309d08a`
Run: `r_0265f5c13a03350811b5ad67`

## Scope / restrictions

- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`.
- Wrote only under `outputs/G92/` in the research workspace.
- No Lean/lake command was run.
- No push was performed.
- The only non-output workspace mutation was creation of the owned directory `outputs/G92/`; the LWS child/session binding was performed in the separate LWS repository as explicitly requested.

## Durable setup

1. Started a new Local Shell durable logical session in Goal mode.
2. Bound it from `D:\Documents\tools\localshell-web-supervisor` with
   `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g92-260829 --session-id s_d3bdbea9021d756a2309d08a`.
3. Started a five-step Goal plan: bind; read; audit; write; finalize.

## Mandatory material read

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G92.md`.
- `outputs/G78/RESULT.md`.
- `outputs/G79/RESULT.md`.
- `outputs/G80/RESULT.md`.
- `outputs/G81/RESULT.md`.
- `synthesis/PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`.
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`.
- `synthesis/PARENT_ROUTE_054_low_complement_PNT_average_obstruction.md`.
- `synthesis/PARENT_ROUTE_056_composite_sector_excision.md`.

Additional dependency material read to fix the exact meaning of the canonical sector and the parent margin:

- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`.
- `synthesis/PARENT_ROUTE_008_joint_margin.md`.
- `synthesis/PARENT_ROUTE_055_post_G65_G81_endpoint_map.md`.
- `outputs/G54/RESULT.md` (Wu/U7 ordered-factor dictionary and exact range).
- `outputs/G57/RESULT.md` (hostile verification of Route035 and the exact two-form local factor).
- `outputs/G70/RESULT.md` (exact reciprocal high-divisor identity).
- after deriving the G92 conclusion independently, `synthesis/PARENT_ROUTE_057_canonical_Omega3_excision_bound.md` and `outputs/G89/RESULT.md` were read as cross-checks. They agree with the scope split found here: the polylog-balanced core is cheap; the full fixed-power-width internal strip is not.

## Primary-source checks

- J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), p. 371. The primary PDF was inspected. The displayed `Upsilon_7` range is
  `N^(1/2-3 kappa_1) <= p1 < p2 < (N/p1)^(1/2)` with the residual sieve `S(A_{p1p2}; P(Np1), p2)`. The proof on the same page explicitly drops a nonnegative term in (2.3), confirming the one-sided nature already audited by G70.
- R. C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve* (2025 lecture notes), Goldbach/two-linear-form example. The standard local root model has two forbidden roots at generic odd primes and one when the prime divides the target; this matches the direct computation for `t(N-At)`.
- The exact local factor was also independently recomputed directly rather than imported as a black box.

## Exact algebra checked

For squarefree `m=p1 p2 p3` with
`p1<p2<p3`, `p1p2>alpha`, `p3>alpha`, and individual `p1,p2<alpha`,

`W_low(m) = -sum_{d|m,d<=alpha} mu(d) log d = log(p1p2)`.

The complete high weight is `-log(p1p2)`, so Route056's selected-sector low/high cancellation is exact. G92 does not challenge this algebra.

The price is therefore the nonnegative proper-prime sum

`S1,B(N) = sum_B log(p1p2) Lambda(N-p1p2p3)`.

## Local two-form sieve recomputation

Fix `A=p1p2` and let `t=p3`. For `(A,N)=1`, put
`F_A(t)=t(N-At)`.

Direct root counts:

- `rho(2)=1` for even `N` and odd `A`;
- odd `ell`: `rho(ell)=2` if `ell` does not divide `AN`;
- odd `ell`: `rho(ell)=1` if `ell|AN`.

Hence the standard pair singular series is

`S(A,N)=2 C2 product_{ell|AN,ell>2} (ell-1)/(ell-2)`.

With the parent normalization

`mathfrak S(N)=2 C2 product_{ell|N,ell>2}(ell-1)/(ell-2)`,

we have on `(A,N)=1`

`S(A,N)=mathfrak S(N) product_{p|A}(p-1)/(p-2)`.

For every canonical range considered here, `p1,p2 >= N^g` with fixed `g>0`, hence the `A`-product is `1+o(1)`. Averaging over `A` cannot produce a missing logarithm; the local factor is essentially the same for every admissible `A`.

Uniformly, the `N`-part is `O(loglog N)` by the usual divisor-budget/Mertens bound.

## Critical scope split found

The phrase “canonical Omega=3 root sector” has two possible meanings in the route chain.

### A. Literal polylog-balanced core

If one really imposes

`p1,p2=N^(1/4)(log N)^{O_L(1)}` and
`p3=N^(1/2)(log N)^{O_L(1)}`,

then ratio-2 localization uses only `O_L((loglog N)^3)` boxes. A standard two-form upper sieve in one box, after restoring both logarithmic weights and summing `p1,p2`, gives

`O(mathfrak S(N) N/log^2 N)`.

Using `mathfrak S(N)<<loglog N` and summing boxes gives

`S1,B_bal(N) <<_L N (loglog N)^4/log^2 N + N^(1/2+o(1))`,

so this narrow core is indeed `o(N/log N)` and is affordable against Route008.

### B. Full exact Wu/U7 canonical residual-prime strip

Wu's exact lower endpoint is

`g = 1/2 - 3/11.49 = 0.2389033942558747...`,

so the least factor can move through a fixed exponent interval `g <= log p1/log N < 1/4` while `A=p1p2` remains root-sized.

The ordered internal prime-factor scale has positive volume

`J0 = integral_g^(1/4) du/[u(1/2-u)]`
`   = 2 log((1/2-g)/g)`
`   = 0.17766242741323085...`.

Thus a root-sized `A` block contains `~J0 sqrt(N)/log N` canonical ordered semiprimes after integrating the internal scale, not `sqrt(N)/log^2 N`. Smooth partitioning does not remove this: the integral itself is the lost logarithmic volume.

Consequently the same positive upper sieve only reaches natural scale

`O(mathfrak S(N) N/log N)`

for the full strip, not little-o of `N/log N`.

## Independent varying-target lower construction

To decide whether the preceding loss is merely an upper-sieve weakness, an explicit PNT averaging family was constructed independently.

Let `X -> infinity`, `Q=sqrt X`, and choose primes

- `X^0.241 <= p1 <= X^0.249`;
- `0.40 Q < p1 p2 < 0.41 Q`;
- `0.50 Q < p3 < 0.51 Q`;
- `X < q < 1.01 X`;

then set

`N=p1 p2 p3+q`.

For sufficiently large `X` every tuple satisfies:

- `N` is even;
- strict `p1<p2<p3`;
- `p1>N^g` with the Wu value of `g` above;
- Wu's upper bound `p2<(N/p1)^(1/2)` with a power margin;
- residual sieve ordering (the residual is the prime `p3>p2` and is coprime to `N p1`);
- `p1,p2<alpha(N)`;
- `A=p1p2>alpha(N)` and `p3>alpha(N)`;
- all other nontrivial products are high divisors;
- `m=p1p2p3` is squarefree;
- `q>m`, hence `(m,N)=1` and the reflected value is the proper prime `q`.

So each tuple is an exact positive term of the full canonical Route056 price with weight `log(p1p2) log q`.

PNT/partial summation gives the ordered pair-scale integral on the selected exponent substrip

`J = integral_0.241^0.249 du/[u(1/2-u)]`
`  = 0.1280621710836133...`.

The resulting asymptotics are

`#(p1,p2) = (0.01 J+o(1)) Q/log X`,

`sum_(p1,p2) log(p1p2) = (0.005 J+o(1)) Q`,

`# p3 = (0.02+o(1)) Q/log X`,

`sum_q log q = (0.01+o(1)) X`.

Hence, after reindexing by the resulting even target,

`sum_N S1,B(N) >= (1e-6 J+o(1)) X^2/log X`
`                    = (1.280621710836133e-7+o(1)) X^2/log X`.

All targets lie in

`1.20X < N < 1.2191X`,

which contains at most `(0.00955+o(1))X` even integers. Therefore some target satisfies asymptotically

`S1,B(N) >= (1.3409651e-5+o(1)) X/log X`

and hence

`S1,B(N) >= (1.0999632e-5+o(1)) N/log N`.

With ample PNT error slack, one may take the clean eventual constant `10^-6` on a geometrically separated sequence of `X`, giving infinitely many distinct even `N` with

`S1,B(N) >= 10^-6 N/log N`.

This proves that a uniform `o(N/log N)` theorem is false for any full canonical sector containing this fixed-width internal substrip.

A task-local numerical check using Python recomputed:

- `g=0.2389033942558747`;
- `J0=0.17766242741323085`;
- selected `J=0.1280621710836133`;
- target-even-count coefficient `0.00955`;
- asymptotic target lower coefficient `1.0999632e-5` in `N/log N` units.

No computational experiment is used as proof; it only checks arithmetic constants in the analytic derivation.

## Exceptional sectors rechecked

### Reflected proper prime powers, `(A,N)=1`

If `N-Ap3=ell^e`, `e>=2`, then `ell<=sqrt N` and
`ell^e = N (mod A)`. Since `A` is squarefree, there are at most `e^2` unit roots modulo `A`. In the root geometry `A>=sqrt N/(log N)^{O_L(1)}`, so `ell<=sqrt N` contains only polylogarithmically many representatives per root. Summing exponents and factor pairs gives at most `N^(1/2+o(1))` weighted mass in the polylog core, hence negligible relative to `N/log N`.

### `(A,N)>1`

If one of `p1,p2` divides `N`, then every reflected value `N-Ap3` is divisible by that prime. Nonzero von Mangoldt weight forces a power of the same large prime; if both distinct factors divide `N`, the von Mangoldt weight vanishes unless the positive reflected value degenerates impossibly to one prime power. The number of such large divisors/exponents is bounded, and the remaining freedom is power-small. This sector is `N^(1/2+o(1))` or better and does not affect the price scale.

The explicit lower family avoids both exceptional sectors entirely.

## Parent-margin comparison

Route008 gives some absolute `c8>0` with

`M8(N) := mathfrak S(N)(1-A(N))N >= c8 N/log N`

for every sufficiently large even `N`.

For the literal polylog core,

`S1,B_bal/M8 <= (C_L/c8) (loglog N)^4/log N + o(1) -> 0`.

Thus, eventually, for example, `S1,B_bal <= (c8/2)N/log N`; the core can be excised without changing the leading positive reserve.

For the full U7 internal strip, the proved lower family is already `Omega(N/log N)`. This does not by itself show that the price exceeds the Route008 reserve on a hypothetical counterexample, because its explicit lower constant is small and the constructed targets are generic. It does prove that the proposed *little-o* budgeting mechanism is unavailable. Full-strip excision would require an explicit support-dependent constant comparison (for example Route014-style) or a different analytic treatment.

## Cross-check against later parent material

Only after the independent derivation above, Route057 and G89 were read.

- Route057's **quantified theorem for the polylog-balanced core** matches the G92 proof and survives.
- Route057 correctly states later that extending to the full Wu strip is a constant-budget problem.
- Any sentence reading “the whole canonical Omega=3 root sector” must therefore mean the selected polylog-balanced core. If it is intended to include the full Wu/U7 fixed-power-width strip, it is false.
- G89 independently reaches the same scope split and supplies a different averaging substrip; this is corroboration, not an input to the G92 derivation.

## Final decision prepared for RESULT.md

- Exact Route056 composite-sector cancellation: survives.
- Polylog-balanced Omega=3 core price: proved `O_L(N(loglog N)^4/log^2N)+N^(1/2+o(1))`, hence `o(N/logN)`.
- Full exact Wu/U7 canonical Omega=3 strip price: uniform `o(N/logN)` is refuted by the explicit PNT varying-target construction.
- Smooth/box partition cannot recover the missing logarithm on the full strip.
- Local-factor averaging over `A` cannot help because the `A`-dependent factor is `1+o(1)`; the `N` singular factor remains.
- Goldbach conjecture remains open.

## Finalization

- `RESULT.md` SHA-256: `853802b72576e080e5bac94c17ba093828fdf97d3f987b916886b2fafe3d9334`.
- Task-output secret scan: clean.
- Final task-owned output set: `TRACE.md`, `RESULT.md` only.
- No Lean/lake command was run; no push was performed.
- Durable child completion: `completed` with `completion_ref=sha256:853802b72576e080e5bac94c17ba093828fdf97d3f987b916886b2fafe3d9334`.
