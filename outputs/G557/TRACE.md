# G557 TRACE — explicit logarithmic-normalization audit

Date: 2026-08-31
Durable child: `goldbach-g557-260831`
Logical session: `s_896645cfddc40d645c624e47`
Goal plan: `efeedaba650441da9ef7e84ece62a103`

## Protocol / session setup

- Read `00_RESEARCH_PROTOCOL.md` first.
- Read `tasks/G557.md`; task SHA-256: `092fbcf2444be9fe18ec18ec0c1abb01989e109107c72a03f3c06475b32ce853`.
- The first bind attempt used the previous wave's suffix `goldbach-g557-260830` and returned unknown child. No project state was mutated by that failed lookup.
- The actual durable dispatch was `goldbach-g557-260831`, which was then bound successfully to this fresh logical session.
- G557 has no independent-sibling blindness prohibition.
- Fixed adversarial even target `N` was retained throughout.
- No target average was introduced.
- No Lean/lake command and no push/reset/clean/rebase operation was used.
- Only `outputs/G557` is written by this child.

## Project sources read

Primary requested chain:

1. `outputs/G527/RESULT.md`, SHA-256 `782b1549d5a37c38fe7fd8e9e8c186a3bc43cd4e6a8843bec8f2d9aa3159f0bd`.
2. `outputs/G528/RESULT.md`, SHA-256 `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`.
3. `outputs/G529/RESULT.md`, SHA-256 `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`.
4. `outputs/G550/RESULT.md`, SHA-256 `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`.

Integration ancestry reopened because G557 asks to numerical-freeze the complete restored packet, not just the primary theorem:

5. `outputs/G484/RESULT.md`, SHA-256 `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.
6. `outputs/G484/TRACE.md`.
7. `outputs/G506/RESULT.md`, SHA-256 `c9aea4ef7f07d3e8c07307de78c21a8e83e3fe1454b932cfdd0061e05e8b7da8`.
8. `outputs/G506/TRACE.md`.
9. `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`, SHA-256 `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`.
10. `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
11. `outputs/G471/RESULT.md`, SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`.
12. `outputs/G451/RESULT.md`, SHA-256 `938f63e8b7b5a3bfcf82a2f6850128da4414b5feb2a5f4f45062a7d82324dee4`.
13. `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`, SHA-256 `1fbd0769ca06719c90bb2ece11df13bf22e79a8cfcd215d562afc766c4ee929c`.
14. `outputs/G273/RESULT.md` and `outputs/G301/RESULT.md` for the original Route125 smooth/frequency normalization conventions.

## Primary analytic sources audited

The task specifically asked for exact Irving/Fouvry--Shparlinski inputs. I used the cached primary-source text copies under G550, not G550's prose as a substitute for the theorem.

### Irving

`outputs/G550/sources/irving1301.6372.txt`
SHA-256:
`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`

Read Lemma 3.2 and proof, including:

- opening triangle over the first reciprocal variable;
- Cauchy;
- additive reciprocity;
- incomplete reciprocal sum modulo `c=l m1 m2` with numerator `b=a(m1-m2)`;
- use of Irving Lemma 2.1;
- gcd-difference estimate `sum_{h<=H}(h,n) << H tau(n)`;
- final arbitrary-numerator support removal `a=uvc`.

Important finding: the printed `(aQ)^epsilon` is not one indivisible mystery loss. Its proof exposes divisor factors which can be reconsidered in the transition geometry.

### Fouvry--Shparlinski

`outputs/G550/sources/fouvry_shparlinski_2011.txt`
SHA-256:
`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`

Read exact Lemma 2.1. Its short reciprocal sum consists of:

1. a Ramanujan term with a totient ratio;
2. a square-root completion term
   `tau(q) tau((a,q)) log(2q) q^(1/2)`.

This split is essential: only the second term is the binding transition branch. The totient ratio therefore need not be charged to the critical `C0` merely because it appears in the same source lemma.

## Critical-source calculation

Transition substitution in Irving's proof:

- `l=r~R`;
- `m1=p1`, `m2=p2`, both giant primes `~G`;
- `c=r p1 p2`;
- `b=A(p1-p2)`.

After separating the `O(1)` giant primes dividing the material numerator `A`, the remaining sector has no giant-prime contribution to `(b,c)`. Thus

`tau(c) <= 4 tau(r)` and `tau((b,c)) <= tau(r)`.

So the F-S square-root completion has an arithmetic-log multiplier at most

`const * tau(r)^2 * L`

before the final Irving square root. After the square root this is

`tau(r) L^(1/2)`.

For unrestricted squarefree residuals:

`sum_{r~R} tau(r) << R L`,

hence source log exponent `3/2`.

For a residual equal to a product of exactly fixed `J` primes in prescribed macroscopic windows:

`tau(r)=2^J`,

hence the residual first-moment `+1` vanishes and the source exponent is only `1/2` before the prime-window cardinality `L^{-J}` is used.

## Totient branch

The exact totient ratio is confined to the Ramanujan/gcd branch. G528 shows that branch is fixed-power smaller on the compact transition strip. Therefore its log/loglog normalization is irrelevant to the binding collar exponent. Recorded critical contribution: `0`.

This avoids an artificial extra `+1` in C0.

## Grouped Vaughan coefficient

G506 independently derives the naked complete B coefficient

`B(n)=sum_{dmk=n,d<=U,m<=V} mu(d)Lambda(m)`

with

`|B(n)| <= tau(n) log n`.

Using `sum_{n<=x}tau(n)^2 << x log^3 x`, its L2 norm is bounded by

`P^(1/2) L^(5/2)`.

So naked Vaughan log cost: `5/2`.

Primary source plus naked Vaughan explicit subtotal:

`3/2 + 5/2 = 4`.

However the promoted complete cell is not the naked coefficient. G484/G506 restore inherited smooth/gcd/divisor weights and certify only

`|eta_n| << tau_3(n) L^{O(1)}`.

If a future convention freezes the hidden exponent as `B_eta`, the standard fixed-order divisor moment

`sum_{n<=x}tau_3(n)^2 << x L^8`

gives L2 cost `L^(4+B_eta)`. No numerical `B_eta` exists in the current sources.

## Numerator gcd audit

G527/G528's reciprocal-weight repair was rechecked against Irving's final support-removal decomposition.

On the critical second branch the weights are summable as

`u^(-5/4) v^(-3/2)`.

After the transition's giant-prime split one may take the critical giant-prime gcd variable out entirely and bound

`sum_{u|A}u^(-5/4) <= zeta(5/4)`.

Thus Irving numerator gcd contributes log exponent `0` to the binding branch.

The first branch may carry `sigma_-1(A)`, but it has fixed power margin and does not set C0.

## Route125 lift and prime density

Giant prime pair density contributes `G^2/L^2`; after Irving's square root this is `L^-1`.

The Route125 logarithmic lift contributes `L^+1` on the macroscopic transition packet.

Net critical exponent: `0`.

This confirms G528's intended cancellation only after separately retaining the positive F-S completion log.

## Smooth/tensor/Abel and frequency audit

This is the numerical-freezing blocker.

Older Route125/G301 conventions contain:

- `L^{O(1)}` smooth dyadic family counts;
- `L^{O(1)}N^{o(1)}` Laplace/Fourier/Mellin coefficient mass;
- material-frequency lengths and normalized derivative bounds with polylog factors.

Route216/G484/G506 continue to use `N^{o(1)}` / `log^{O(1)}N` for the restored Archimedean reciprocity factor, smooth/tensor families, selected divisor scales and inherited cell weights.

G528 repairs the *qualitative type* for the shrinking transition collar by using direct Abel summation on an enlarged range `|h|<=H L^B`, showing that a fixed-polylog restoration exists. But it never fixes the exponent `B`, derivative order, or resulting Abel exponent.

Therefore the current record certifies finite exponents `B_sep` and `B_freq` but does not certify numerical upper bounds for them.

The old `N^{o(1)}` wording cannot be converted to a fixed logarithm: `exp(sqrt(log N))` is a standard counterexample to such an inference.

## Dyadic/family audit

Explicit pieces:

- sign of h: factor 2;
- an individual ordinary dyadic scale family over polynomial range: O(L);
- transition Z-dyads: no extra L after geometric summation because of Z^(-1/4).

But the total number of restored smooth/Vaughan/localization families is only given as `L^{O(1)}` / `N^{o(1)}`. Thus a finite `B_dyad` exists in the repaired G528 interpretation but no numerical upper bound is in the project record.

## Parameterized formulas

Define non-overlapping future-frozen exponents:

- `B_eta`: per-cell coefficient factor beyond tau_3;
- `B_sep`: separation coefficient mass;
- `B_dyad`: external family count;
- `B_freq`: leftover material-frequency truncation/variation after H versus H^-1 cancellation;
- `B_gcd`: inherited outer gcd/divisor cell restoration not already inside eta or Irving's numerator decomposition.

Then the unrestricted critical branch has

`C0 <= 11/2 + B_eta+B_sep+B_dyad+B_freq+B_gcd`.

Breakdown of `11/2`:

- F-S completion after square root: `1/2`;
- unrestricted residual tau first moment: `1`;
- tau_3^2 L2 base: `4`;
- giant-prime density plus Route125 lift: `-1+1=0`.

For prescribed-J-prime residuals, the residual tau first moment disappears and the family count supplies `-J`, so direct log exponent is

`9/2 + B_eta+B_sep+B_dyad+B_freq+B_gcd - J`.

To beat N/L at Z=1 directly requires

`J > 11/2 + B_eta+B_sep+B_dyad+B_freq+B_gcd`.

The already-promoted, non-reoptimized G550 proposition states the safe symbolic condition `J>C0+1`.

Because the B exponents are not numerical, neither formula yields a numerical smallest J now.

## Transient checker

A transient Python checker, with no saved project output, verified:

- finite prime-power samples of the standard coefficientwise divisor-moment majorants for tau^2 and tau_3^2;
- arithmetic subtotal `3/2+5/2=4`;
- restored tau_3 base subtotal `3/2+4=11/2`;
- strict integer threshold rule for J once a numerical C0 is supplied.

The finite divisor checks are corroboration only; the argument uses standard fixed-order divisor moment bounds.

## Final classification before freeze

G557's result is a **precise normalization-gap certificate**, not a negative result about the underlying transition theorem.

- Existence of some fixed finite C0 remains certified by G528.
- Several critical source logs are now explicitly quantified.
- No numerical full C0 can be derived from the promoted project record without freezing the inherited restoration conventions.
- Consequently no numerical smallest fixed J is currently certified.
- Goldbach remains OPEN.
