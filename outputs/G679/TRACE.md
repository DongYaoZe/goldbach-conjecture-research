# G679 TRACE — near-primitive M2 signed Gauss/root-number cubic covariance

Date: 2026-08-31
Durable child: `goldbach-g679-260831`
Logical session: `s_4f23890a7d29eca8aa642883`

## Task

Attack the strongest maintained M2 bottleneck, namely the near-primitive signed Gauss/root-number cubic covariance on primitive conductor `R=Q^(1-o(1))`, seeking any extra negative power of `log N` beyond the critical `Q^2 H` scale. Keep fixed adversarial even target `N`, both prime polynomials, the `h` polynomial, the physical signed Gauss/root-number factor, and the small quotient / numerator-descent / coprimality (`m,t,c`) ledger. No target average.

## Sources read / checked

Project inputs:

- `tasks/G679.md`, SHA-256 `0E599C5E228840D5EC754EB1AB8F0ED7D3A7C771F89A1BD8EF5E518B6DAE5234`.
- `00_RESEARCH_PROTOCOL.md` (project protocol; already established in the active research workspace).
- Route194 hostile-certified repaired conductor-critical M2 synthesis, SHA-256 `E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58`.
- Route249 hostile-certified repaired common-frequency small-quotient geometry, SHA-256 `11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099`.
- Route328 full Wave28 maintained frontier, SHA-256 `5391DBD1CF5BF5180C34B6327FA654642DFE9C2F4AA3A0C1693F870630D14BD4`.
- Supporting certified/hostile results inspected during the attack: G446, G448, G462, G463, G492, G518, G551/G559, G566/G571, G648, G664.

Primary source used positively:

- Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), no. 7, 2337–2354, DOI 10.4171/RMI/1381. Local primary PDF SHA-256:
  `86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.
  Directly inspected theorem statements include:
  - Theorem 1: prime-denominator large sieve for arbitrary coefficients, with `Q^2 loglog Q / log(Q/sqrt X)` scale in the short-length range.
  - Theorem 2: removal of the `loglog` loss for coefficients supported away from a prescribed product of small primes, giving `(1+eta)Q^2/log D` with `D=Q/sqrt X`.
  - Theorem 4 / character form: endpoint `X=Q^2` requires the crop `1-log n/log X`; this endpoint form is not silently applied to the physical near-top product without charging the crop.

No withdrawn/corrected theorem is used positively. In particular the withdrawn Dong–Robles–Zeindler improvement is not used.

## Maintained starting coordinate

On the balanced M2 strip

`4/7 < beta < 7/12`, set

- `Q=N^(1/2)`,
- `H=Q^(2 beta-1)`,
- `P=Q^beta`,
- `U=P^2=QH`.

Hostile-certified conductor decomposition reduces all polynomial conductor drops. The live signed family is near primitive:

`r=Q^(1-o(1))`, with inducing/lift quotient `s=Q^o(1)`,

and schematically

`G_near = sum_r mu(r)/phi(r) sum_{chi mod r}^* tau_r(chi) chi_bar(N) H_chi P1_chi P2_chi`,

with exact small quotient and `(t,c)` descendants retained. Standard conductor-aware large sieve gives only `Q^2 H * L^O(1)`, `L=log N`.

Route328 confirms this remains the strongest maintained M2 wall after Wave28; the grouped Bettin–Chandee residual is secondary.

## Attack A — exceptional conductor / exceptional character split

A single primitive character at `r~Q` contributes trivially at most

`Q^(-1/2) * H * (P/L)^2 = Q^(1/2) H^2 / L^2`

before the physical Route125 logarithmic factor and `H^-1` normalization. After restoring those two factors this is

`<< Q^(1/2) H / L * L^O(1)`,

which is a fixed positive power below `N/L=Q^2/L` on the whole M2 strip. The same remains true for `Q^o(1)` exceptional characters/layers.

Conclusion: a Landau–Page/Siegel exceptional character cannot itself be the near-primitive M2 wall. Exceptional-conductor splitting is harmless but does not control the generic primitive family.

Classification: deterministic bound / proved scale lemma.

## Attack B — prime-conductor sparse-modulus large sieve

Restrict first to a reduced primitive conductor `r=q` prime, `q~Q`. Then every nonprincipal character is primitive and `mu(q)=-1`; there is no random Möbius sign on this slice.

### B1. Exact h moment

Because `H<q`, character orthogonality has no nontrivial congruence collision in the h interval. For arbitrary complex legal coefficients `a_h`,

`sum_{chi mod q} |sum_h a_h chi(h)|^2 = (q-1) sum_h |a_h|^2`

(up to inherited unit masks, which only reduce support). Summing `q~Q` prime gives

`M_H(prime) << Q^2 H / log Q`

at the clean tensor scale.

This is an exact short-polynomial effect plus prime-modulus sparsity; no large-sieve black box is needed for the h factor.

### B2. Semiprime moment and Iwaniec 2022

Group the two prime polynomials:

`P1_chi P2_chi = sum_{u~U} c_u chi(u)`.

For separated prime boxes, unique factorization gives bounded representation multiplicity and

`sum_u |c_u|^2 << U/(log P)^2 * L^O(1)`.

The length satisfies `U=Q^(2 beta) << Q^2 z^-2` for the subpower small-prime cutoff `z` permitted in Iwaniec Theorem 2. The physical semiprime support has no prime factor below `z`, so one may choose the small-prime product `P(z)` and use the rough-coefficient version of the prime-moduli large sieve. Since

`D=Q/sqrt U=Q^(1-beta)`, hence `log D asy log Q`,

Iwaniec gives the clean scale

`M_U(prime) << [Q^2/log Q] * [U/(log P)^2] * L^O(1)`.

The additive theorem implies the corresponding primitive-character mean square by the standard Gauss-transform/character Parseval identity; for prime q the primitive set is exactly the nonprincipal characters.

### B3. Cauchy ledger

On prime conductors the Gauss/phi factor is `~Q^(-1/2)`. Cauchy after retaining the exact signed character compression gives

`|G_prime|`
` << Q^(-1/2) * M_H(prime)^(1/2) * M_U(prime)^(1/2)`
` << Q^2 H / [(log Q)(log P)] * L^O(1)`.

Thus the analytic prime-conductor core acquires exactly two logarithms relative to `Q^2 H`: one from the prime-conductor family and one from the two-prime L2 density after square root.

But the macroscopic Route125 physical amplitude contains one positive logarithm,

`(log b log f)/log(mf) asy L`,

so after restoring that factor the clean separated tensor lands only at

`Q^2 H / L * L^O(1)`.

After the unchanged `H^-1` Poisson normalization this is the physical boundary

`N/L * L^O(1)`.

This does not prove `o(N/L)` and does not give an `L^-delta` gain beyond the required boundary. Exact `(m,t,c)` restoration can only spend additional polylogarithmic budget; it does not create a new negative logarithm.

Important guardrail: Iwaniec Theorem 4 at literal length `Q^2` has the crop `1-log n/log(Q^2)`. On near-top physical product support that crop can be of reciprocal-log size, so removing it costs a logarithm. It cannot be used to manufacture the missing log for free. For G679 the shorter semiprime length `U<<Q^2` is handled by Theorem 2 instead.

Classification: positive prime-conductor boundary estimate; no whole-M2 deletion.

## Attack C — h-Poisson before positivity

The Route249/243 repaired Poisson ledger and the common-frequency change put primitive/small-proper quotient faces on

`j~J=Q/H`, `JP^2=Q^2=N`,

with the exact incidence on the primitive main layer

`d | N - j p1 p2`

and, on full descendants, the corrected reduced divisor/incidence with the `(t,c)` family retained.

Restrict again to prime reduced divisor/conductor `q~Q`. For fixed `(j,p1,p2)`, the nonzero integer

`M=N-jp1p2`

has size `O(Q^2)`. Therefore it has only `O(1)` prime divisors in the dyadic interval `q~Q`. Absolute incidence counting gives

`#(j,p1,p2,q) << J * (P/log P)^2 * L^O(1) = Q^2/(log P)^2 * L^O(1)`.

The h-Poisson amplitude contributes `H`, producing again

`Q^2 H/(log P)^2 * L^O(1)`.

After restoring the one physical positive logarithm and the original `H^-1`, this is again the physical `N/L` boundary (up to fixed/polylog budgets). Thus the character prime-sparse calculation and h-Poisson divisor count are the same one-log obstruction in two coordinates.

The genuinely missing improvement is now explicit: one would need an average saving in the Q-sized-prime-divisor incidence, for example any fixed `delta>0` in

`sum_{j~J} sum_{p1,p2~P} w * omega_Q(N-jp1p2)`
` << J (P/log P)^2 (log Q)^(-delta)`,

with the exact centered/principal subtraction, signs, localizers, and descendant masks as required by the physical packet. Here `omega_Q(m)` counts prime divisors `q~Q` of `m`.

Heuristically a random integer has Q-sized-prime divisor density about `1/log Q`, but absolute divisor switching only gives `omega_Q=O(1)`. The latter is exactly one logarithm too weak.

Current project-audited Titchmarsh / large-prime-factor / triple-convolution results do not state this fixed-target centered three-factor incidence in the hostile M2 ranges. No such theorem is promoted.

Classification: exact structural reduction + open analytic target.

## Attack D — why prime sparse moduli do not solve the full near-primitive family

Near-primitive means the inducing quotient is subpower; it does NOT mean the primitive conductor `r~Q` is prime. The full critical family contains squarefree composite primitive conductors with positive density. Consequently:

- a prime-moduli large sieve controls only a logarithmically sparse conductor subfamily;
- triangle decomposition into prime versus composite conductors leaves the composite near-full-conductor family at the original critical large-sieve scale;
- typical squarefree conductors are not a sparse set with `Q/log Q` cardinality, so one cannot transfer the prime-modulus logarithm to the whole Route194 family by cardinality alone;
- splitting a composite conductor into CRT factors retains the complementary character/CRT weight already certified in the Route194/249 ancestry, so no factor may simply be discarded.

Thus Attack B is a genuine positive component estimate but not a route closure.

## Final conclusion before writing RESULT

No unconditional `L^-delta` improvement for the full near-primitive signed Gauss/root-number cubic covariance was proved.

The strongest new G679 information is a sharp *logarithmic boundary map*:

1. exceptional characters are fixed-power harmless;
2. the prime-conductor slice admits a source-legal prime-moduli large-sieve improvement, but after semiprime density and the physical Route125 logarithm it lands at the `N/log N` boundary, not below it;
3. h-Poisson gives the same boundary and converts the missing logarithm into a centered Q-sized-prime-factor incidence for `N-jp1p2`;
4. the full squarefree composite near-primitive conductor family is not covered by prime-modulus sparsity.

Therefore the weakest useful successor remains a genuinely joint theorem giving any fixed negative power of `log N` in the full signed near-primitive covariance (or equivalently in its exact common-frequency/centered large-prime-factor incarnation), uniformly through the `m,t,c` descendant ledger.

Goldbach remains OPEN.

## Closure / freeze audit

- Final `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`.
- `RESULT.sha256` written and re-verified against the frozen file.
- Secret scan over `outputs/G679/**`: no findings.
- Workspace baseline before G679 already contained concurrent untracked `outputs/G666` through neighboring children; final `git status --porcelain` differs by the added `?? outputs/G679/` only for this child. No G679-owned write occurred outside `outputs/G679` in the Goldbach workspace.
- Final G679-owned files: `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- No Lean/lake command was run. No push was performed.
