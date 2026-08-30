# G485 TRACE — near-boundary residual-Möbius attack on the Route213 complement

Date: 2026-08-30
Role: theorem-interface / hostile literature audit
Write scope: `outputs/G485/` only.

## Durable session

Fresh Goal-mode logical session: `s_dbd6ee6c0f668667ada42dc2`.
Bound durable child: `goldbach-g485-260830`.

## Task / protocol

- `tasks/G485.md`, SHA-256 `d3d53ccfde15c96cfde576a7eb3c773be938ca3a0aa235a2a7e65086ff174b43`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The task file has an encoding/header issue and was decoded directly from bytes; its mathematical content was read exactly. No Lean/lake command. No push. No current-wave sibling RESULT/TRACE was read.

## Project inputs read independently

- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`, SHA-256 `633d37c5a1716cc27c5160a4d0b4678296c8f6795d3860d4444871e74c8207fd`.
- `synthesis/PARENT_ROUTE_210_wave17_live_map.md`, SHA-256 `bca58ea99708ef79ea4101be5f0e812970193ca9e690f298c1cab92023b00ee8`.
- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`, SHA-256 `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`.
- `outputs/G471/RESULT.md`, SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`, used only as the Route205 provenance / exact kernel ledger. G471 is not a G485 duplicate.

Route205 is still a positive candidate in the synthesis file read by G485. Hence every G485 conclusion about its complement is conditional on that interface being accepted; G485 does not promote Route205.

## Exact geometry inherited from Route213

Write

`lambda=2 beta-1`, with `1/8<lambda<1/6`,

and on the giant-prime residual complement

`q=p r ~ N^(1/2)`, `r~R=N^rho`, `0<=rho<=lambda`, `p~N^(1/2-rho)`.

After the Route205 reciprocity orientation, the Type-III grouped variable is

`n=d ell k ~ N^beta`

with divisor/log-bounded grouped coefficient `eta_n=N^o(1)`, and the phase is

`e_n(-K * inverse(p r))`

up to a smooth reciprocity factor of bounded total variation. The material-frequency family is `|h|<=H`; the Route125 Poisson factor `H^-1` cancels the count of material frequencies at fixed-power scale.

With Irving Lemma 3.2 in the orientation

`L=R=N^rho`, `M=N^(1/2-rho)`, `Q_I=N^beta`,

the two restored exponents are

`E1=beta+1/4+rho/2`,
`E2=beta/2+3/4-rho/4`.

On `rho<=lambda`, E1 is already strictly below 1 and

`E2-1=(lambda-rho)/4`.

This is the exact deficit G485 tries to beat.

## Primary Irving source audit

Primary local extracted source:
`outputs/G483/sources/irving1301.6372.txt`, SHA-256
`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013).

### Theorem 1.1

For `Q^(2/3)<=x<=Q^(3/2)`,

`sum_{q~Q} max_(a,q)=1 |S_q(a;x)|`

is bounded by

`(Q^(5/4)x^(5/8) + Q x^(9/10) + Q^(7/6)x^(13/18)) Q^eps`.

### Lemma 3.1

For bounded coefficients and `1<=L,M<=Q`, for any integer `k>=1`, the average max-a Type-II form has bound

`Q*( Q^(1/(2k)) L^((2k-1)/(2k)) M^(1/2) + L^((2k-1)/(2k)) M ) Q^eps`.

### Lemma 3.2

For fixed numerator `a`, the sharper no-max bound is

`(1+a/(LMQ))^(1/2) * (Q L M^(1/2) + Q^(1/2) L^(5/4) M^(3/2)) (aQ)^eps`.

Route213 uses exactly the second lemma and its second term is the sole live branch.

## Attempt 1 — use generic Irving dispersion with the residual sign retained as a coefficient

Apply Lemma 3.1 directly with

`Q=N^beta`, `L=N^rho`, `M=N^(1/2-rho)`.

The second branch has exponent

`beta + rho(1-1/(2k)) + 1/2-rho`

which equals

`1 + (k lambda-rho)/(2k)`.

Since `rho<=lambda`, this is never below 1. For `k=1`, its excess is

`(lambda-rho)/2`,

which is exactly twice Route213's deficit. For every `k>1`, it is strictly positive even at `rho=lambda`.

Thus high-moment/max-a Irving dispersion cannot create a near-boundary deletion; Route213's fixed-numerator Lemma 3.2 orientation is already stronger.

## Attempt 2 — exploit the giant prime p as Irving's prime variable

Fix `r`. Then

`e_n(-K inverse(pr)) = e_n(a_{n,r} inverse(p))`,

where `a_{n,r}=-K inverse(r) (mod n)` depends on the modulus `n`. Irving Theorem 1.1 allows a max over the numerator separately for each modulus, so this dependence is legal.

Set

`Q=N^beta`, `x=N^(1/2-rho)`.

After applying Theorem 1.1 and summing the `R=N^rho` residual values absolutely, the first theorem term alone has total exponent

`rho + 5 beta/4 + (5/8)(1/2-rho)`

`= 15/16 + 5 lambda/8 + 3 rho/8`.

Because `lambda>1/8`, this exceeds 1 even at `rho=0`; its excess is at least `1/64` in the strict strip. Hence this reordering deletes no cell.

In addition, Theorem 1.1's displayed range `x>=Q^(2/3)` itself fails near `rho=lambda` except at the lower endpoint limit. Irving remarks that larger moments can push toward `x>=Q^(1/2+delta)`, but the direct Lemma 3.1 computation above proves that this still cannot beat the Route213 whole-cell exponent.

Irving Theorem 1.3 cannot be substituted: its stronger estimate requires one fixed integer numerator `a` across the modulus average. Here `a_{n,r}=-K inverse(r) mod n` varies with `n`.

## Attempt 3 — Möbius × trace-function theorems

Primary source audited online at the authors' ETH PDF:
É. Fouvry, E. Kowalski, Ph. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), Theorem 1.7 and Remark 1.9.

Theorem 1.7 gives for a nonexceptional fixed-prime-modulus trace function `K` a power-saving Möbius correlation only in the long trace-function regime, with the unsmoothed threshold essentially `X>p^(3/4+epsilon)`.

More favorably, Remark 1.9 records that for an isotypic trace weight one can obtain

`sum_{n<=X} mu(n) K(n)=o(X)`

for every `X>=p^(1/2+epsilon)`.

Even this stronger threshold misses the entire strict Route213 complement. If one could optimistically isolate a fixed-prime trace phase of modulus the giant prime `p=N^(1/2-rho)` and residual length `R=N^rho`, the condition

`R > p^(1/2+epsilon)`

requires, before the positive epsilon margin,

`rho > (1/2-rho)/2`, i.e. `rho>1/6`.

But every strict Route213 cell has

`rho<=lambda<1/6`.

Therefore no fixed-prime Möbius-trace theorem at the known square-root-length threshold reaches even the top residual cell.

There is a second, independent attachment problem: CRT splitting of the actual phase creates a factor with modulus `r` varying with the summation variable, so the Route213 kernel is not literally a single fixed-prime trace weight in `r`. Thus the range obstruction already kills the most optimistic simplification.

## Attempt 4 — more recent bilinear trace-function theorems

The 2025/26 preprint of Fouvry--Kowalski--Michel--Sawin, *Bilinear forms with trace functions* (arXiv:2511.09459), was inspected at the primary author PDF. Its general type-II theorem is for a trace function modulo one fixed **prime** `q` and bilinear variables in that fixed finite field; it gives nontriviality in regions such as `MN>=q^(3/4+delta)` under its geometric hypotheses.

The Route213 reciprocity orientation has modulus

`n=d ell k ~ N^beta`,

which varies and is generally composite. There is no guaranteed prime modulus: all three balanced Type-III factors are nontrivial. CRT splitting to a prime factor reintroduces the complementary varying-modulus phase and does not preserve the theorem's fixed-prime trace-function kernel. Hence this literature does not currently attach to the whole residual cell.

## Attempt 5 — zero-free/Mertens input

Classical unconditional zero-free-region estimates give only subexponential cancellation of the form

`M(R) = R * exp(-o(log R))`

(up to the standard explicit Vinogradov--Korobov shape). At a fixed exponent cell `R=N^rho`, this is a relative `N^-o(1)` gain.

For any fixed `rho<lambda`, Route213 requires the fixed power

`N^{-(lambda-rho)/4}`.

Thus even if the reciprocal phase could be removed for free, classical Mertens cancellation cannot delete any fixed-power collar of positive width. In the actual kernel the phase cannot be removed, so this is an optimistic no-go comparison.

## Attempt 6 — divisor switching / factoring the residual

A whole fixed `rho` cell contains residuals `r` that are themselves prime. Any argument that requires a nontrivial factorization `r=r1 r2` therefore deletes only a subfamily, not the whole Route213 residual cell. Since the G485 assignment asks for a rigorously specified residual-size subregion, divisor switching alone does not provide whole-cell coverage.

Opening

`mu(r) log r = -(mu*Lambda)(r)`

creates a prime factor only after summing over all divisors, but the prime factor may be arbitrarily small and the resulting prime-variable Kloosterman ranges are below the needed modulus thresholds. No uniform whole-cell exponent gain results from the audited sources.

## Attempt 7 — signed modulus averaging

On the complement `q=pr` with `p` the unique giant prime and `(p,r)=1`,

`mu(q)=-mu(r)`.

Thus the exact sign is available. However Irving Lemma 3.2's proof fixes the short variable `l=r` and then applies Cauchy to the long reciprocal variable; summing the resulting `l` contributions loses any cross-r cancellation. A Cauchy-first attempt in `r` similarly turns `mu(r)^2` into a positive diagonal.

Therefore a genuine advance must be a new signed theorem for the exact residual aggregate before this sign is squared/absolutized.

## Exact minimal theorem target

The Route213 second Irving branch is

`Q_I^(1/2) R^(5/4) P0^(3/2)`

with

`Q_I=N^beta`, `R=N^rho`, `P0=N^(1/2-rho)`.

A theorem that preserves the actual `mu(r)` and prime-`p` structure and improves only this branch by a factor

`R^-eta`

would have exponent excess

`(lambda-rho)/4 - eta rho`.

Hence it deletes exactly those fixed cells satisfying

`eta > (lambda-rho)/(4 rho)`,

or equivalently, for a fixed `eta>0`,

`rho > lambda/(1+4 eta)`.

This is the clean near-boundary target requested by G485. Examples:

- `eta=1/100` deletes `rho>25 lambda/26`;
- `eta=1/48` deletes `rho>12 lambda/13`;
- `eta=1/24` deletes `rho>6 lambda/7`;
- a square-root residual gain `eta=1/2` would delete `rho>lambda/3`.

Thus **any fixed positive residual exponent gain**, however small, would rigorously delete a fixed-power collar adjacent to `rho=lambda`.

The weakest theorem should be stated on the actual signed aggregate, not coefficient-uniformly in the residual variable. A suitable interface is

`sum_{n~N^beta} | sum_{r~R} mu(r) sum_{p~N^(1/2-rho), p prime} Gamma_{n,h}(r,p) e_n(-Nh inverse(rp)) |`

`<< N^o(1) [ N^beta R P0^(1/2) + R^-eta N^(beta/2) R^(5/4) P0^(3/2) ]`,

uniformly over the inherited smooth/coprimality masks `Gamma` that actually arise from Route200/205 and over material frequencies `h`. The first term is already power-saving; only the second needs the `R^-eta` improvement.

Demanding arbitrary bounded residual multipliers would be unnecessarily strong and would erase the very Möbius structure to be exploited.

## Exact checker

`outputs/G485/CHECKER.py`, SHA-256 `beeb6eba6a887dd308250a21406cd6562e1ad4ae77f5022997fef143f9da2c36`.

It verifies with exact rational arithmetic:

- `lambda` range `(1/8,1/6)`;
- the `rho>1/6` fixed-prime trace threshold lies strictly outside the complement;
- Irving Lemma 3.1 `k=1` excess is `(lambda-rho)/2` and is worse than Route213;
- every tested `k>1` max-a moment remains non-saving;
- Irving Theorem 1.1 + absolute residual restoration has first exponent strictly above 1;
- the exact collar conversion `rho=lambda/(1+4 eta)`.

Final run: `checks=PASS`.

## Conclusion

No audited published theorem supplies a nonempty **fixed-power whole-cell deletion** near `rho=lambda` beyond Route213. The strongest result of G485 is therefore a negative literature certificate plus the exact minimal signed theorem target above.

This is not evidence that the residual sum is large; it only says that the tested theorem interfaces do not furnish the required fixed power while preserving fixed adversarial `N` and the exact component ledger.

Goldbach remains OPEN.

## Freeze / validation record

Frozen `RESULT.md` SHA-256:
`62fd7d2ddfa17317af6a45054c66fcf232a6e8be784c8f282d5080fa94bdf819`.

`RESULT.md` was set read-only after final reread/checker pass. The frozen result was not modified afterward.

Final validation:
- hash sidecar match: PASS;
- `RESULT.md` attributes: `ReadOnly, Archive`;
- scoped files: `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`, all under `outputs/G485/`;
- scoped Git status: `?? outputs/G485/` only;
- exact checker: `checks=PASS`;
- secret scan: clean;
- no Lean/lake invoked;
- no `git push` invoked.
