# G459 TRACE — hostile audit of G455 / Route196

## Session and protocol

- Durable child: `goldbach-g459-260830`
- Logical session: `s_5648e5a39b497a4b1ec2a7b4`
- Active run: `r_41a396c541d402cae5b7eae5`
- Goal plan: `5a2a22eb59494c9c92f8af20767b67aa`
- Bound before substantive work.
- Read `tasks/G459.md` and `00_RESEARCH_PROTOCOL.md` first.
- No blind/provisional restriction was stated; task explicitly required reading G455/Route196.
- Writes confined to `outputs/G459`.
- No Lean/lake. No push/reset/rebase/clean.

## Materials read

Project:

1. `outputs/G455/RESULT.md`
2. `outputs/G455/TRACE.md`
3. `synthesis/PARENT_ROUTE_196_I30_Irving_positive_power_extension_candidate.md`
4. `synthesis/PARENT_ROUTE_166_certified_postroot_QR_reflected_prime_endpoint_import.md`
5. `synthesis/PARENT_ROUTE_179_hostile_certified_size_biased_first_high_collapse.md`
6. `outputs/G56/RESULT.md`
7. independent workspace `outputs/I28B/RESULT.md`
8. independent workspace `outputs/I29B/RESULT.md`

Primary source:

9. A. J. Irving, `Average Bounds for Kloosterman Sums Over Primes`, arXiv:1301.6372v2, extraction `outputs/G423/sources/irving2013.txt`, SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

## Primary theorem audit

Irving Theorem 1.1 was read directly. It gives

`sum_{q~Q} max_(a,q)=1 |S_q(a;x)|`

bounded by

`Q^(5/4)x^(5/8) + Q x^(9/10) + Q^(7/6)x^(13/18)`

times `Q^eps`, uniformly for `Q^(2/3)<=x<=Q^(3/2)`.

No squarefree/prime-modulus condition is present. Therefore composite `q=s1*p2` is source-legal. The maximum over primitive residues is exactly the required interface for the physical modulus-dependent numerator.

## Smooth-weight hostile check

The printed theorem is unweighted, so I reopened the proof instead of accepting G455's one-line partial-summation claim.

Irving Section 3 allows arbitrary 1-bounded bilinear coefficients. In the Theorem-1.1 proof the product-window condition `lm~x` is explicitly removed/inserted by Fourier analysis, including the Type-I modification. Hence the proof is uniform for subinterval cutoffs inside one dyadic ambient block.

The first CRT phase produces `w_q(p)=e(hN'/(m1 q p))`. With `H=m1 P^2 S/N`, `q~SP`, `p~P`, its derivative is `O(1/P)` at the top frequency and total variation is O(1), uniformly in q. Thus bounded-variation Abel against the proof-level uniform interval estimate is legal. This repairs the source-interface wording without changing any exponent.

## Exact CRT and normalization check

Independently reconstructed the hard-hard congruences

`ell*s_i = N' (mod m1*p_i)`

and generalized CRT. A local exact Python check tested 4160 nontrivial cases and verified the G455 phase formula modulo one.

Cauchy long length: `L=N/S`.
Second-moment target: `N^2/L=NS`.
Poisson prefactor: `L/(m1 P^2)`.
Material frequency count: `H=m1 P^2/L`.
Their product is exactly 1.

For fixed `(m1,s2,h)`, Irving already contains `(s1,p2)` inside its q-average. Restoring s2 and h gives exactly

`T_off <= N^o(1) S B_I(SP,P)`.

No extra S/P/q family is missing.

## Exponent audit

Substituting `Q=SP`, `x=P` gives

- `E1=15 alpha/8 + 5 nu/4`,
- `E2=19 alpha/10 + nu`,
- `E3=17 alpha/9 + 7 nu/6`.

Thus `E_i<1` gives exactly

- `15 alpha+10 nu<8`,
- `19 alpha+10 nu<10`,
- `34 alpha+21 nu<18`.

At alpha>1/2 the first is redundant. The second/third lines intersect at `(30/59,2/59)`. The second reaches height zero at `alpha=10/19`.

Exact rational checker also verified:

- extension width `10/19-17/33=7/627`;
- at `alpha=17/33`, new height `7/330`;
- witness `(13/25,1/100)` has Irving exponents `79/80`, `499/500`, `1789/1800`;
- Irving range `alpha>=2nu` holds with ample margin across the candidate polygon.

## Nonprimitive audit

For `q=s1*p2`, bad gcds can only come from `h N' ((s1-s2)/m1)`.

Giant p2:
- cannot divide h because H<P;
- cannot divide `(s1-s2)/m1` because its nonzero absolute value is <S<P;
- if p2|N', at most one p2; trivial contribution `S^2 P`, ratio `SP/N`.

Short s1:
- cannot divide `(s1-s2)/m1` because the quotient is nonzero and has absolute value <s1;
- if s1|h, exact descent to modulus p2; summing s1 and h/s1 costs H, not SH; contribution `S B_I(P,P)`;
- if s1|N', only O(1/nu) short prime divisors of fixed N'; same descended bound.

`B_I(P,P)` is dominated by `P^(19/10)`, so all descended sectors are power-small for `alpha<10/19`, already implied by the main polygon.

## Endpoint semantics

Important hostile wording correction: G455 is fixed positive power `nu>0` with strict margins. Therefore `(30/59,2/59)` is the geometric line intersection and `(10/19,0)` is the limiting right endpoint of the open region; neither equality point is covered by the theorem. This is not a mathematical range loss.

## Provisional final verdict

PASS. G455's composite-modulus Irving attachment is source-compatible and the endpoint/corner arithmetic is correct. The only substantive clarification is the proof-level bridge for smooth q-dependent prime weights plus explicit boundary semantics. Goldbach remains open.

## Freeze checkpoint

RESULT.md frozen after validation. SHA-256: $hash. RESULT will not be modified after this point.

