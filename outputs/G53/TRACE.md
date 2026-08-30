# G53 TRACE — hostile audit of Route025 joint regrouping / balanced-semiprime obstruction

Date: 2026-08-29
Durable child: `goldbach-g53-260829`
Logical session: `s_63617d3528cd3bb1f6cc2cc5`

## 10:02–10:04 — session setup and write fence

- Started a NEW Local Shell durable logical session in Goal mode and bound it to `goldbach-g53-260829`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G53.md`.
- Task-specific hard fence is `outputs/G53/`; therefore I will not edit shared `audit/ACTIVITY.jsonl` despite the general protocol's audit-log instruction. This TRACE is the chronological task-local trace.
- No Lean/lake compilation; no push.

## 10:04–10:07 — parent-route and G52 intake

Read in full:
- `synthesis/PARENT_ROUTE_020_universal_semiprime_nu_one_fifth_mismatch.md`;
- repaired `synthesis/PARENT_ROUTE_022_semiprime_nu_envelope_and_HB_unavoidability.md`;
- `synthesis/PARENT_ROUTE_023_cross_j_HB_cancellation.md`;
- `synthesis/PARENT_ROUTE_025_joint_regrouping_balanced_semiprime_obstruction.md`;
- `outputs/G52/RESULT.md`.

Initial audit targets isolated:
1. Route025 claims that direct subproduct regrouping of the pure `j=5` block leaves only `nu=1/5` or `2/5` because MainProp forces `nu<1/2`. Need to check all 30 oriented nonempty proper subsets, complement swapping, and whether `3/5` can re-enter after exchanging MainProp's `N,M` roles.
2. Independently verify the exact `nu=2/5, T=1/2` factor-ratio set `[1/10,1/5]` across all one-slot/two-slot semiprime assignments, then restore source epsilon losses and distinguish a zero-slack endpoint from a uniform open balanced box.
3. Check whether MainProp's asymmetric coefficient hypotheses make an `N,M` swap illegal for some partitions, and whether that creates an escape rather than an obstruction.
4. Check `lemma:Fundamental` on a grouped product, `DoubleDivisor` with complementary/grouped distinguished variables, and any possibility of moving modulus mass into a coefficient before the `Q1,Q2,Q3` assignment.
5. Keep Route023 cross-`j` cancellation separate: it is a known external escape from the fixed-`j` architecture and therefore limits the scope of any G53 conclusion.

## 10:07–10:10 — Lichtman primary-source theorem statements

Inspected local primary source `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`, without extracting files.

Exact source hypotheses recovered:

`MainProp` (`proposition:MainProp`), with `NM \asymp x`:
- `Q_1 < N/x^epsilon`;
- `N^2 Q_2 Q_3^2 < x^(1-8epsilon)`;
- `a^theta N Q_1 Q_2^5 Q_3^2 < x^(2-15epsilon)`;
- `(N Q_3/Q_2)^(2theta) N Q_1 Q_2^5 Q_3^2 < x^(2-15epsilon)`;
- the `N`-coefficient `alpha_n` is 1-bounded, rough-supported, and Siegel–Walfisz; the `M`-coefficient `beta_m` is only 1-bounded.

`DoubleDivisor` (`proposition:DoubleDivisor`):
- `N_1,N_2 >= x^(3epsilon)`, `N_1 N_2 M \asymp x`;
- `Q <= (x/M)^(2/3-3epsilon)`;
- the two distinguished rough variables are unweighted (one version may carry `log n_1`); only the residual `m` has arbitrary divisor-bounded coefficient.

`Fundamental` (`lemma:Fundamental`):
- for an unweighted rough variable, direct AP counting requires `q x^epsilon <= t`.

The proof of Lichtman's factorable theorem explicitly handles HB variables as follows: if one original variable lies in `[x^epsilon,x^(1/3+epsilon)]`, group all the others and use the Type-II proposition; if exactly one `N_i` is huge, sum that *single original variable* using `Fundamental`; if two are huge, use `DoubleDivisor` with those two explicit variables. This source passage does not authorize replacing a distinguished Fundamental/DoubleDivisor variable by an arbitrary divisor-convolution grouped product.

Primary-source asymmetry noted for later: MainProp is not invariant under formal `N<->M`; a swap is legal only when the complementary grouped sequence can serve as the rough/SW `alpha` sequence. The exponent inequalities themselves force the chosen `N` side below `x^(1/2)` via the second condition, even when `Q2=Q3=1`.

## 10:10–10:14 — independent exact enumeration

Created and ran task-local dependency-free `outputs/G53/audit_exact.py` using `fractions.Fraction`. It does not reuse the parent probe.

### Integer-side regroupings

For five labeled positive-length variables `n_1,...,n_5`, each at exponent `1/5`, the nonempty subsets have counts `5,10,10,5,1` at sizes `1,...,5`. Sizes 1–4 give 30 oriented nontrivial bilinear splits:
- 5 subsets of size 1 (`nu=1/5`);
- 10 of size 2 (`nu=2/5`);
- 10 of size 3 (`nu=3/5`);
- 5 of size 4 (`nu=4/5`).

Equivalently there are 15 unordered nontrivial bilinear partitions: five `1|4` and ten `2|3`. The remaining size-5 subset is the degenerate all-on-one-side case `nu=1`, `M=1`.

MainProp condition B, even with `Q2=Q3=1`, gives `2nu < 1-8epsilon`, hence the chosen `N` side must be strictly below `1/2`. Therefore sizes 3, 4, and 5 cannot be used as `N`. Swapping the nontrivial bilinear roles maps sizes 3 and 4 to their complements, `3/5 -> 2/5` and `4/5 -> 1/5`. Swapping the all-five case gives `N=1` (exponent zero), where A would require `Q1< x^{-epsilon}`, impossible for any dyadic modulus slot `Q1>=1`. Thus granting every possible within-layer subproduct and every legal orientation, the only exponent geometries that can ever enter MainProp are indeed `nu=1/5` and `nu=2/5`. The `3/5` product is not a third case; its only possible use after an `N,M` swap is exactly the already-enumerated `2/5` complement.

This conclusion is geometry-only and deliberately over-admits coefficient legality. MainProp's asymmetric rough/SW condition can disqualify an orientation, but disqualification cannot create a new escape. In particular grouped products have divisor-convolution multiplicities and are not literally 1-bounded before the usual truncation/normalization maneuver.

### All nine semiprime slot assignments at `nu=2/5,T=1/2`

Write the smaller factor exponent as `a`, the larger as `b=1/2-a`, `0<=a<=1/4`. Enumerating ordered maps `(slot(a),slot(b))` in `{Q1,Q2,Q3}^2` gives:

- `Q1,Q1`: empty (`u1=1/2>2/5`);
- small `Q1`, large `Q2`: empty (B would force `a>=3/10`);
- small `Q1`, large `Q3`: empty (B would force `a>=2/5`);
- small `Q2`, large `Q1`: exactly `[1/10,1/5]` in zero-epsilon closure;
- `Q2,Q2`: empty;
- small `Q2`, large `Q3`: empty;
- small `Q3`, large `Q1`: exactly the singleton `{1/10}` in zero-epsilon closure;
- small `Q3`, large `Q2`: empty;
- `Q3,Q3`: empty.

Therefore the union is exactly `[1/10,1/5]`, independently confirming Route025.

For the principal `Q2(small),Q1(large)` assignment, restoring the exact source losses at `T=1/2,nu=2/5` gives from A and B

`a > 1/10 + epsilon`,

`a < 1/5 - 8 epsilon`.

C and D are weaker throughout the small-epsilon regime. Hence for `epsilon<1/90` the actual open feasible family is

`(1/10+epsilon, 1/5-8epsilon)`.

The zero-slack `Q3(small),Q1(large)` endpoint `a=1/10` disappears for every positive epsilon: A requires `a>1/10+epsilon`, while B requires `a<1/10-4epsilon`.

The balanced point `a=b=1/4` is far outside the feasible family. It has a fixed zero-epsilon violation of `1/20` at each relevant integer-side exponent:
- at `nu=1/5`, a balanced factor placed in `Q1` violates A by `1/4-1/5=1/20` (and the other slot patterns are no better);
- at `nu=2/5`, the best separated `Q1,Q2` pattern violates B by `2(2/5)+1/4-1=1/20`.

Thus the balanced obstruction is not an endpoint artifact. Constant `1/20` slack gives a genuine open neighbourhood in the integer/modulus exponent variables, and the source epsilon losses only strengthen exclusion.

## 10:14–10:17 — DoubleDivisor theorem strength check

To attack a possible grouped-variable loophole, inspected Maynard's local primary source `literature/maynard_2006.08250_source.tar`, `Uniform.tex`, at `lmm:DoubleDivisor`, the result Lichtman cites in the proof of his `DoubleDivisor` proposition.

Maynard's underlying lemma is explicitly an **unweighted** two-divisor count over `n_1,n_2` in intervals, uniform for `q<=x^(2/3-epsilon)`. It does not state arbitrary coefficients on either distinguished divisor variable. This supports G52's reading of Lichtman's proposition: only the residual `m` has a divisor-bounded coefficient; the two large rough variables are structurally explicit/unweighted (plus the optional `log n_1` version in Lichtman).

A tempting exponent escape would group two HB factors into each distinguished variable: lengths `x^(2/5),x^(2/5)`, residual `M=x^(1/5)`, for which the size ceiling would be `Q <= x^(8/15-o(1)) > x^(1/2)`. But this is **not a direct invocation** of the cited DoubleDivisor theorem, because each grouped length carries a nontrivial factorization multiplicity depending on that distinguished product. Preserving the original fivefold HB sum would require a weighted DoubleDivisor extension (or an additional decomposition proving those weights harmless). Route025 explicitly lists such a new weighted theorem as outside its scope.

By contrast, using two original `x^(1/5)` variables as the distinguished unweighted variables leaves residual `M=x^(3/5)` and gives only `Q <= x^(4/15-o(1))`, far below `x^(1/2)`.

## 10:17–10:22 — other direct loophole attacks

### `nu=1/5` endpoint with source epsilon

The extended exact script also enumerates all nine maps at `nu=1/5,T=1/2`. The zero-epsilon closure has only one feasible point: smaller exponent `a=1/5`, larger `b=3/10`, assigned `a -> Q1`, `b -> Q3`.

This is pure boundary. Restoring source losses gives simultaneously
- A: `a < 1/5-epsilon`;
- B: `2/5+2(1/2-a) < 1-8epsilon`, i.e. `a > 1/5+4epsilon`.

Hence the `T=1/2` endpoint is destroyed for every positive epsilon, and a fortiori no `T>1/2` box is rescued. This independently reproduces the relevant Route020 conclusion without relying on its LP table.

### Fundamental lemma

In the pure fivefold block, after fixing four original factors, the remaining original variable has length `x^(1/5+o(1))`, while the balanced semiprime modulus has size `q=x^(1/2+o(1))` (or slightly above). Lichtman's `Fundamental` requires `q x^epsilon <= t`, so direct summation over any single original variable is impossible by a fixed exponent gap.

A product of three original variables has length `x^(3/5)`, large enough *numerically*, but its summation weight is the localized threefold divisor-convolution coefficient, not the unweighted rough indicator in `Fundamental`. Opening that coefficient returns to summing original variables of length `x^(1/5)`. Thus `Fundamental` does not provide a direct grouped-product escape. A weighted fundamental-lemma statement would be a different theorem.

### Complement variable and `N,M` swapping

MainProp is asymmetric in hypotheses, but the bilinear product itself has two sides. I therefore granted every possible swap. For any `s|5-s` partition, the two exponents are `s/5` and `1-s/5`. Because MainProp B forces the chosen `N` exponent below `1/2`, the best orientation is always the shorter side:
- `1|4 -> nu=1/5`;
- `2|3 -> nu=2/5`.

Attempting to use a `3/5` product as `N` fails B already with trivial modulus slots (`2nu=6/5>1`); swapping sends it to its `2/5` complement. Thus G52's full `0<nu<1/2` envelope cannot be evaluated at `3/5`, and the `3/5` product does not unlock a new branch of that envelope.

Coefficient asymmetry can only reduce the admissible set. Even if some swap produces an `alpha` sequence whose raw grouped coefficient is not literally 1-bounded/SW, denying that swap cannot create a route around the balanced modulus mismatch. Conversely, granting the standard divisor-truncation/SW maneuver to every grouped complement still leaves only `nu=1/5,2/5`, both excluded for the balanced box.

### Moving a modulus prime into an integer coefficient

A literal MainProp invocation has `Delta(q1 q2 q3)` with the full modulus equal to the product of the three modulus slots, and the integer coefficient sequences are fixed independently of those modulus variables. For a Goldbach residue `(a,q)=1`, an integer summation variable in the progression is also coprime to `q`; literally multiplying one modulus prime into `n` or `m` would make the congruence impossible modulo that prime. Fixing one modulus prime and encoding its congruence condition inside an `n`/`m` coefficient would instead make the coefficient modulus-dependent and generally non-separable. CRT/additive-character/reciprocity manipulations could create a new analytic formulation, but that is no longer a direct MainProp slot assignment. Therefore there is no hidden "grouped coefficient" loophole inside the stated black box, while a genuinely new pre-MainProp decomposition remains outside the obstruction.

### Adjacent Maynard triple-divisor theorem

As an extra hostile check, inspected Maynard `Uniform.tex`, Proposition `prpstn:Triple`. It handles a two-factor modulus `QR=x^(1/2+delta)` uniformly in the residue and three explicit unweighted variables `N1,N2,N3`, with a divisor-bounded residual coefficient `alpha_m`, provided

`M < min(R x^(-4delta) log^(-C), Q^(1/2) x^(-2delta) log^(-C))`.

This theorem is closer to the fivefold block than DoubleDivisor and could in principle bypass MainProp. But with three original `x^(1/5)` variables explicit, the remaining two-factor residual has `M=x^(2/5)`. For a balanced semiprime, `Q,R=x^(1/4+delta/2)`, so even at `delta=0` the two RHS exponents are only `1/4` and `1/8`, both far below `2/5`. Grouping original HB factors into one of the three explicit variables would again introduce forbidden distinguished-variable weights. Thus this adjacent published black box also does not cover the joint witness.

### Explicit uniform open beyond-square-root box

To separate the zero-slack `T=1/2` calculations from the actual beyond-square-root obstruction, one can take a concrete exponent box. For example, for sufficiently large `x`, localize:
- singleton grouped length `nu_1 in (0.195,0.205)`;
- pair grouped length `nu_2 in (0.395,0.405)`;
- each modulus prime exponent in `(0.251,0.252)`.

Then `T in (0.502,0.504)>1/2` and the factors are near-balanced. At the `nu_1` box, any nontrivial `Q1` slot already violates A because `u1>0.251>0.205`; if `Q1` is trivial, the `Q2/Q3` configurations violate B or C. At the `nu_2` box, the best possible separated `Q1,Q2` case has `2nu_2+u2>2(0.395)+0.251=1.041>1`; every use of `Q3` is worse in B, and bundled `Q1` violates A. These are fixed zero-order margins, so the source's negative epsilon losses only strengthen failure.

Thus Route025 is not resting on the `T=1/2` boundary: there is an explicit open family of balanced `T>1/2` boxes that fails every direct slot map at every ordinary within-layer regrouping length.

## 10:22–10:28 — synthesis and final self-audit

- Wrote self-contained `RESULT.md` with exact theorem hypotheses, all subproduct cases including the degenerate all-five grouping, both relevant nine-slot enumerations, source-epsilon restoration, explicit open `T>1/2` box, and loophole classifications.
- Tightened the `nu=1/5` implication from the `T=1/2` enumeration to all `T>1/2`: after expanding D, the coefficients of `(u1,u2,u3)` are `1`, `5-2theta`, `2+2theta`, all positive. Hence all four size constraints are monotone in the modulus-slot exponents; a hypothetical feasible `T>1/2` vector would reduce to a feasible total-`1/2` vector, which the source-epsilon audit excludes.
- Final exact script rerun: PASS.
- Final conclusion: Route025 is independently verified as a **fixed-j/original-variable/direct-slot theorem-interface obstruction**. It must not be promoted to a universal HB obstruction because Route023 cross-j cancellation is exact; further factorization of original HB variables and new weighted divisor/pre-MainProp theorems remain outside scope.

