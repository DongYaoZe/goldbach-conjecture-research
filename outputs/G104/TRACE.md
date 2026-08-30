# G104 TRACE — independent complement-side short-factor audit

Date: 2026-08-30
Durable task: `goldbach-g104-260829`
Logical session: `s_5a905f2b3699842dd79d4d3e`
Mode: Goal

## Independence / scope

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G104.md` first.
- Did **not** read `outputs/G100/RESULT.md` or `outputs/G100/TRACE.md`; G100 is the independent duplicate and its answer was excluded.
- Read only project routes/audits needed to reconstruct the exact Route006 object and the theorem interfaces below.
- No Lean/lake. No push. No writes outside `outputs/G104`.

## Exact target reconstructed

From `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`, the centered object is

\[
E_\triangle(N;\alpha)=\sum_{\substack{k<(N-1)/\alpha\\(k,N)=1}}\mu(k)D_k(N),
\]

with

\[
D_k(N)=\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-\frac1{\varphi(k)}\sum_{n<N-\alpha k}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\]

The endpoint `Y_k=N-alpha*k` moves with the modulus. The parent target is pointwise in the fixed even integer `N`, with a useful goal of order `o(N/log N)` (preferably with a fixed margin).

From Routes 059/060/064, with `alpha=N^eta` and `eta=1/100`, a surviving squarefree composite complement has a unique least prime sector

\[
N-n=m=pr,\qquad p\le \alpha < P^-(r),
\]

and the physical high-divisor pairing contributes `-log p`; after centering the remaining obstruction contains a reflected Möbius term of schematic form

\[
\sum_{p\le N^{1/100}} \sum_r c_p\,\mu(r)\,\Lambda(N-pr)
\]

with squarefree/roughness/least-prime restrictions and the original moving endpoints. This is the interface every candidate theorem must actually accept.

## Project routes/audits consulted

- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_021_uniform_titchmarsh_mobius_modulus_mismatch.md`
- `synthesis/PARENT_ROUTE_041_F4_complement_Titchmarsh_barrier.md`
- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`
- `synthesis/PARENT_ROUTE_060_small_factor_dilation_pairing.md`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
- `synthesis/PARENT_ROUTE_067_wright_large_residue_correction.md`
- `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
- `synthesis/PARENT_ROUTE_099_one_sided_physical_high_high_candidate.md`
- relevant parent activity/trace entries only for task provenance, not G100's result.

## Primary-source audit

### 1. Assing–Blomer–Li, *Uniform Titchmarsh divisor problems* (Adv. Math. 393 (2021), 108076)

Local primary source: `literature/assing_blomer_li_2005.13915.tex`.

Source-level findings:

- Their uniform Titchmarsh theorem allows a shift comparable with the main variable: the Goldbach-sized additive shift is not by itself fatal.
- Their prime-AP theorem allows a large residue parameter on the `x` scale.
- Their Type-II proposition permits divisor-bounded arbitrary coefficients on the **multiplicative input variables** `m,n` of the product tested in an arithmetic progression.
- Their quintilinear Kloosterman theorem permits an arbitrary sequence `b_{n,r,s}` after dispersion.
- In the Heath–Brown decomposition, Möbius coefficients occur on factors of the prime-side variable being decomposed.

Failure for G104: none of these statements permits the coefficient
`mu((N-n)/p)` (with `p=P^-(N-n)` and rough/squarefree selector) to be attached to the *additive reflected quotient* while preserving `Lambda(n)`. Putting `p,r` into the multiplicative coefficient slots changes the prime condition to `Lambda(N-pr)`, which is outside the product-AP theorem.

### 2. Bettin–Chandee, *Trilinear forms with Kloosterman fractions* (2015)

Local primary source: gzip cache `literature/bettin_chandee_1502.00769_source`, decompressed in memory only.

Theorem 1 bounds

\[
\sum_{a,m,n}\nu_a\alpha_m\beta_n e(\vartheta a\bar m/n)
\]

with arbitrary coefficient sequences and a power saving in appropriate ranges. The arbitrary coefficients are genuine, but the theorem lives **after** a problem has already been converted to a Kloosterman-fraction form with the correct variables.

Diagnostic exponent calculation inherited/rechecked from the frozen-variable audit in Route021, at `nu=1/100`:

- DFI-style term relative exponent gap: `-1/96 + (47/48)nu = -1/1600`.
- Bettin–Chandee first term gap: `-1/40 + (4/5)nu = -17/1000`.
- Bettin–Chandee second term gap: `-1/16 + (7/8)nu = -43/800`.

Thus `N^0.01` would be numerically short enough **if it were already the legitimate short Kloosterman variable**. It is not: the Route006 `p` sits inside `N-prime=pr`, before dispersion and on the additive-reflection side. These power savings therefore cannot be transported legally.

### 3. Fouvry–Radziwiłł, unbalanced convolutions / divisor switching (2018 preprint source)

Local primary source: `literature/fouvry_radziwill_1811.08672_source`, streamed without extraction.

Key exact theorem interface:

- Their general discrepancy theorem handles divisor-bounded convolutions `alpha_m beta_n`, averaged over `q~Q`, uniformly for `1<=|a|<=X/3` in the stated ranges.
- Their no-Siegel–Walfisz prime-modulus version reaches, at `Q=X^(1/2)`, a short factor up to `X^(1/72-eps)`.
- Their divisor-switching proof rewrites `db=a+qr`, then applies the product-convolution theorem to `qr ≡ -a (mod d)`.

Failure for G104: switching can exchange which integer is treated as a modulus/complementary divisor, but it does not turn `mu((N-n)/p)` into a free coefficient without changing `Lambda(n)` into the additive condition `Lambda(N-pr)`. The squarefree/least-prime packet stays tied to the reflected complement.

### 4. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* (2026)

Local primary source: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

This is the strongest numerical near-match found.

- Underlying dispersion theorem is uniform for `1<=|a|<=X/3`.
- The relevant unbalanced-convolution corollary permits large residues (one displayed form up to `X/12`).
- Near `Q=X^(1/2+eps)`, the short convolution length can be as small/large in the useful window through approximately `X^(1/56-eps')`.
- Since `1/100 < 1/56`, the `p<=N^0.01` length has exponent margin

\[
\frac1{56}-\frac1{100}=\frac{11}{1400}\approx 0.007857.
\]

So neither shortness nor a Goldbach-scale residue is the blocker.

Failure for G104: Wright controls discrepancy for a **product convolution** `mn` in residue classes modulo `q`. Setting `mn=pr` makes the desired prime condition `Lambda(N-pr)`, an additive shift of the product, not a condition in Wright's theorem. Alternatively retaining `Lambda(n)` leaves `mu((N-n)/p)` as a quotient-dependent reflected coefficient, again outside the theorem.

### 5. Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier* (arXiv:2309.08522 source)

Local primary source: `literature/lichtman_2309.08522_source.tar`, `primesAPGold2.tex`, streamed without extraction.

Exact useful facts:

- Triply well-factorable modulus weights reach level `66/107` for small fixed residue.
- The large-residue form allows `|a|<x^(1+eps)` at level `(5-theta)/8-eps`; with Kim–Sarnak `theta=7/32`, this is `153/256≈0.597656`.
- The large-residue level margin above `1/2` is `25/256≈0.097656`.
- The bilinear proposition has divisor-bounded multiplicative input coefficients and a triply well-factorable **modulus weight** `lambda_q`.
- Its Goldbach application is an upper-bound sieve for `A={a-p}`, using special linear-sieve weights and positivity.

Failure for G104: Route006 has arithmetic sign `mu(k)` on the moving modulus and, in the short-factor sector, the additional reflected `mu(r)`. `mu(k)` is not supplied as a triply well-factorable sieve weight, and `mu(r)` is not a prime-side multiplicative input coefficient. The Goldbach application produces upper bounds, not pointwise signed cancellation of the Route006 packet.

### 6. Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve* (2026, local v6 source)

Local primary source: `literature/runbo_li_2602.20917v6.tar`, streamed without extraction.

The source constructs prime majorants/minorants satisfying mean-value theorems for bilinear/trilinear forms of moduli, and proves almost-all-modulus AP upper/lower bounds. Its Type-I/II lemmas are product-congruence statements for divisor-bounded convolution factors. It also uses Möbius inside generalized sieve functions, but after combinatorial decomposition these are reduced to Type-I/II product slots and almost-all-`q` statements.

Failure for G104: this is still average-in-modulus sieve distribution, not a fixed-`N` signed estimate for `mu(r)Lambda(N-pr)` with a least-prime selector and Route006 moving endpoint.

### 7. Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters* (arXiv:2607.24311, July 2026)

Local primary source: `literature/blomer_pascadi_2607.24311/main.tex`.

The new theorem controls bilinear forms in Kloosterman sums for a **fixed modulus** `c`, with arbitrary coefficient sequences in the two summation variables and strong critical-length savings. The source explicitly develops the spectral norm of the matrix `(S(am,n;c))` and character/amplification machinery modulo that fixed `c`.

Failure for G104: Route006 must sum over a moving modulus with the arithmetic weight `mu(k)` and a modulus-dependent endpoint. A fixed-`c` power saving cannot simply be summed over `k` while retaining the required cancellation; this solves a later/frozen layer of dispersion, not the missing arithmetic-modulus interface.

### 8. Recent/fixed-shift Möbius literature sanity check

- Lichtman, *Averages of the Möbius function on shifted primes* (arXiv:2009.08969): proves cancellation **on average over shifts** `h<=H`, with `log H/log log X -> infinity`; the fixed-shift statement is presented as the folklore conjecture. This is the correct warning for pointwise-in-`N` use.
- A targeted current search found N. A. Carella, arXiv:2206.12956, whose abstract advertises fixed-shift bounds. The experimental full text is crucial: its Theorem 1.1 explicitly begins **“Assume Hypothesis 2.1”**, and Hypothesis 2.1 is precisely an unproved shifted-prime mean/equidistribution input. Therefore it is not an unconditional theorem that can be inserted into G104. This was treated as a hostile false-positive check, not as a usable source.
- 2025–2026 fixed-modulus Kloosterman advances (including Pascadi 2025 and Milićević–Qin–Wu 2025 in current searches) improve the frozen-modulus layer but do not provide the missing moving-modulus/reflected-Möbius theorem.

## Exact interface test

For every candidate, I required all of:

1. correct side: the short `p` must occur where the theorem's short variable actually lives;
2. Goldbach-scale residue/shift `~N`;
3. the reflected coefficient `mu(r)` with `r=(N-n)/p`;
4. squarefree/rough/least-prime restrictions `p<=alpha<P^-(r)`;
5. pointwise fixed `N`, not average over Goldbach targets or shifts;
6. the Route006 modulus sum with arithmetic `mu(k)` where relevant;
7. the modulus-dependent moving endpoint `n<N-alpha*k`;
8. a bound strong enough to contribute `o(N/log N)` after reconstruction.

No audited theorem passes all eight.

## Strongest near-match diagnostics

- **Wright 2026:** legal for product-convolution AP discrepancy, and numerically accommodates `N^0.01` with length margin `11/1400`; large residue is also legal. Fails the additive-reflection/Möbius side.
- **Lichtman 2023/current source:** legal Goldbach-sized residue with well-factorable modulus weights at level `153/256`; fails the arithmetic `mu(k)` modulus weight and reflected `mu(r)` packet.
- **ABL:** legal large additive shift and uniform Titchmarsh geometry; fails replacement of divisor structure by the reflected Möbius/least-prime packet.
- **BC/DFI:** hypothetical power savings at `nu=.01` are positive, proving the exponent itself is not the obstruction; the required variable identification is illegal.

## No-match certificate / residual deficit

The search found **no published/current unconditional theorem** that supplies a useful pointwise-in-`N` estimate for the exact Route006 short-complement package merely because `p<=N^0.01`.

This is not a small exponent deficit. The short-length inequalities already have room, and large-residue theorems already exist. The residual deficit is an **interface/parity deficit**: present theorems do not carry the signed `mu((N-n)/p)` rough quotient through the Goldbach reflection while simultaneously retaining primality, the moving modulus, and the moving endpoint. Consequently none of the candidate `N^{-delta}` or `(log N)^{-A}` savings is legally attachable to the exact signed sector. The Route006 target remains without a theorem-level cancellation estimate, rather than being short of a known exponent by a small numerical amount.

## Reusable theorem request

A genuinely decisive new input would look like a pointwise fixed-`N` reflected-convolution/dispersion estimate that, uniformly over `p<=N^0.01`, handles

\[
\mu(r)\,1_{P^-(r)>p}\,\Lambda(N-pr)
\]

(or an equivalent squarefree least-prime packet), permits the Route006 modulus arithmetic weight and `Y_k=N-alpha*k`, and produces total error `o(N/log N)`. A theorem merely improving Kloosterman power savings after the modulus is frozen will not by itself close this gap.

## Completion bookkeeping

- Final `RESULT.md` SHA-256: `07e55d2e3378e5b7f55c4a1c61eeb7c17159ec969e8139c80a6930bae7c1baef`.
- LWS completion ref: `sha256:07e55d2e3378e5b7f55c4a1c61eeb7c17159ec969e8139c80a6930bae7c1baef`.
- `python -m lws child-complete goldbach-g104-260829 ... --json` returned `durable_task_status: completed`, `legacy_task_state: COMPLETED`, generation 1, protocol revision 4.
