# G658 TRACE — positivity-only J=8 U1 equality component

Date: 2026-08-31
Durable child: `goldbach-g658-260831`
Logical session: `s_954f92ad73e2d23791c9e191`

## Task / protocol

Read directly:

- `tasks/G658.md`, SHA-256 `e9fb45e6d60b3a56bd2547aacbe0cb78632b281b7145a701d5050369fa466d1c`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8154d0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task constraints enforced:

- fixed adversarial even target throughout;
- exactly `J=8` primes in fixed prescribed positive-power residual windows, with deterministic one-count;
- no zero-shift compensation/projector;
- all nonzero shifts and the complete proportional zero-shift Gram are bounded positively;
- physical signs are not reused after positivity;
- only `outputs/G658` is written;
- no Lean/lake; no push.

## Durable binding

Started Local Shell logical session `s_954f92ad73e2d23791c9e191`, entered Goal mode, and bound successfully with

`python -m lws child-bind-session goldbach-g658-260831 --session-id s_954f92ad73e2d23791c9e191`.

## Hostile-certified project inputs

Read directly:

- `synthesis/PARENT_ROUTE_291_hostile_certified_U1_equality_density_ratio_hierarchy.md`, SHA-256 `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- `synthesis/PARENT_ROUTE_301_hostile_certified_U1_equality_Beq6_ledger.md`, SHA-256 `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`.

Supporting certified ancestry inspected:

- Route253, SHA-256 `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route275, SHA-256 `61937d23f8ee1d476e26631e9219ce508c4d4244a2ae9bd0d2b0ee0f6caff0ce`;
- G617 RESULT, SHA-256 `a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8`;
- G626 RESULT, SHA-256 `6fcc9c12bb7ef734405e40097e0abb3f3edaef0efd7b4b7f7819c96f89bfc1a8`;
- G627 RESULT, SHA-256 `278742a69084f84e9f34b7de24b989984e7a37dcf126bb11a13e4b1643060471`;
- G634 RESULT, SHA-256 `93c4fe24055739db75b254408ad1fe5e211bcce4e622b7e1463d3649c718e2ba`;
- G635 RESULT, SHA-256 `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`.

G658 does not treat any of those sibling outputs as an independent proof of the new positivity-only zero-Gram bound; they are provenance/context. The decisive complete-zero-Gram bound below was rederived from the exact incidence equation and one-count prime-window geometry.

## Primary-source audit

Positive external source read directly:

**Robert C. Vaughan, Math 571 Chapter 4: The Selberg Sieve, 13 January 2025.**

Cached primary text:
`outputs/G597/sources/vaughan_selberg_sieve.txt`

SHA-256:
`b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`.

Direct checks:

- extracted source line ~3850: Theorem 1 (Selberg), general nonnegative upper sieve;
- extracted source lines ~4380--4665: prime/arithmetic-progression upper-sieve / Brun--Titchmarsh scale; at modulus one this gives `# primes in a positive-power dyadic window << X/log X`;
- extracted source lines ~5860--5945: twin-prime/dimension-two upper-sieve scale `x/(log x)^2`.

The arbitrary-slope local-root verification for the actual nonzero U1 equality forms is not inferred from Vaughan's twin-prime example; it is inherited only through hostile-certified Route291/its Route262 ancestry.

Also inspected, for restoration/source ancestry only:

- A. J. Irving primary TeX `outputs/G584/sources/irving_1301.6372.tex`, SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`;
- Fouvry--Shparlinski primary extracted source `outputs/G588/sources/fouvry_shparlinski_2011.txt`, SHA-256 `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Those transition-only estimates are not charged positively in the equality `B_eq=6` ledger.

## Independent exact proportional-support derivation

On exact equality use

`R=H^2`, `RG=Q0`, `HRG=P`,

and the bounded-shift incidence

`h1*r2*p2 - h2*r1*p1 = k*n`.

For `k=0`,

`h1*r2*p2 = h2*r1*p1`.

The giant primes satisfy `p_i ~ G`, whereas

`|h_i| r_j << HR`.

On `9/16 < beta < 7/12`,

`G/(HR) = N^(3-5 beta)`,

and `3-5 beta > 1/12`. Therefore `G >> HR` by a fixed power. If `p1 != p2`, then primality forces `p1 | h1*r2`, impossible for large `N`. Hence

`p1=p2=p`.

Now write the actual gcd decomposition

`s=(r1,r2)`, `r1=a*s`, `r2=b*s`, `(a,b)=1`.

The equality becomes `h1*b=h2*a`, hence

`h1=sigma*a*d`, `h2=sigma*b*d`

for a common sign `sigma` and positive integer `d` (or equivalently one signed common multiplier). The compact material range gives

`d*max(a,b) << H`,

so every nonliteral ratio face has `max(a,b) << H`.

This independently recovers the complete proportional zero-shift support used by G658.

## Positivity-only complete zero-Gram counting

Let one residual be a deterministic product of exactly `J` primes in fixed prescribed positive-power windows. Repeated-prime coincidences inside one residual, when allowed by overlapping windows, lie on lower-dimensional positive-power diagonals and are fixed-power smaller; they cannot worsen the logarithmic ledger. The main squarefree strata therefore suffice for the sharp fixed-log exponent.

For a pair `(r1,r2)` on a squarefree main stratum, let `c` be the number of common actual prime factors and put

`d=J-c`.

Then after the exact gcd collapse:

- `s` contains the `c` common primes;
- `a` and `b` each contain `d` unmatched primes;
- the union of the two residual prime sets contains exactly `J+d` distinct primes.

This statement is independent of slot labels. If prescribed windows overlap, a common actual prime can match different slot labels; such cross-window matches are encoded by a partial matching/permutation. Because `J` is fixed and deterministic one-count is imposed, there are only `O_J(1)` such patterns. A pure slot permutation representing the same residual integer is not a new Gram pair.

Let `A=max(a,b)`. Since both residuals are on the same compact `R`-dyad, `a` and `b` are comparable at power scale. For one fixed overlap/matching pattern, the union prime-volume is

`~ R*A`.

Vaughan's one-dimensional prime upper sieve on every positive-power window contributes one `L^-1` for each distinct prime variable, hence the absolute residual-pair one-count mass is

`<< R*A*L^(-J-d+o(1))`.

The proportional frequency multiplier has at most

`O(H/A+1)`

choices. On a surviving face `A<<H`, this is `O(H/A)`. The common giant prime contributes `G/L`. Therefore every face with mismatch number `d` satisfies

`I_{n,0,d} << (G/L)*(H/A)*(R*A)*L^(-J-d+o(1))`

`= P*L^(-J-d-1+o(1))`.

For `d=0` this is the literal diagonal and equals the largest logarithmic support scale

`P*L^(-J-1+o(1))`.

Every nonliteral swap/permutation face has `d>=1` and is smaller by at least one full logarithm. Summing the finitely many matching patterns gives the complete positive proportional Gram

`I_{n,0}^{J,all} << P*L^(-J-1+o(1))`.

No Möbius/kappa/root-number sign is used anywhere in this zero-shift bound.

## Nonzero shifts

Hostile-certified Route291 gives, for every fixed nonzero bounded equality shift,

`I_{n,k}^{J,ne0} << P*L^(-2J-2+o(1))`.

The actual equality packet has only bounded `k`, so positive restoration over the shift family costs `L^0` under Route301.

Again, residual signs are discarded once the positive support bound is taken and are not reused.

## Full restoration with B_eq=6

Route301 hostile-certifies the concrete complete-central equality energy restoration budget

`B_eq=6`,

with the explicit equality sieve and residual-density factors kept outside that budget.

Thus after hard-family and full physical restoration:

nonzero energy:

`E_J^ne0 << Q0*P*L^(-2J-2+6+o(1)) = Q0*P*L^(4-2J+o(1))`;

complete positive zero-shift energy:

`E_J^0 << Q0*P*L^(-J-1+6+o(1)) = Q0*P*L^(5-J+o(1))`.

The zero shift dominates for every fixed `J>=1`.

Using the maintained equality energy-to-linear identity

`(Q0/sqrt(H))*(Q0*P)^(1/2)=N`,

the complete positivity-only physical bound is

`|U_J^eq| << N*L^((5-J)/2+o(1))`

plus previously certified fixed-power-negligible companion pieces.

For `J=8`:

`|U_8^eq| << N*L^(-3/2+o(1)) = o(N/L)`.

For `J=7`:

`|U_7^eq| << N*L^(-1+o(1))`,

which is exactly the positivity-ledger boundary and does not certify little-oh.

Nonzero shifts at `J=8` are much smaller:

`N*L^(2-8+o(1)) = N*L^(-6+o(1))`.

The literal diagonal, not a nonliteral swap face and not a nonzero shift, is the binding logarithmic term.

## Diagnostic exact checker

A transient Python checker (not retained as an output artifact) verified:

- energy/linear exponent conversion for `J=1,...,10`;
- `J=8` complete-zero exponent `-3/2` linearly;
- `J=7` complete-zero exponent `-1` linearly;
- `J=8` one-swap exponent `-2` linearly;
- `J=8` nonzero exponent `-6` linearly;
- combinatorial identity `c+2(J-c)=J+(J-c)` for all overlap sizes.

Final diagnostic lines:

`CHECK=PASS`

`J=8 positivity-only full-zero bound: N*L^{-3/2+o(1)}`

`J=7 positivity-only ledger boundary: N*L^{-1+o(1)}`

Finite computation is diagnostic only.

## Final status before freeze

Substantive result: **positive component theorem** for the prescribed-window `J=8` full central equality component, using positivity only and no proportional/literal zero-shift projector.

Scope guardrails:

- not a theorem for unrestricted `Omega(r)=8`;
- not a theorem for arbitrary residual families without the prescribed-window one-count bound;
- not a whole U1 equality closure;
- not a Goldbach proof.

Goldbach remains OPEN.
