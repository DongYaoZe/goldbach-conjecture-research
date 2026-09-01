# G798 TRACE — hostile audit of Bado distribution-transfer proposition

Date: 2026-09-01  
Task: `tasks/G798.md`  
Durable logical session: `s_3775f15664a2e374c9123feb`  
LWS child: `goldbach-g798-260901`  
Write scope: `outputs/G798` only.

## 1. Protocol intake

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G798.md` before substantive work.
- Fixed one adversarial sufficiently large even target `N` throughout; averaged-target theorems were not used as positive substitutes.
- Preserved physical Möbius / lower-sieve signs through the transfer; absolute values were used only when terminating an error estimate.
- No Lean/lake. No push. No destructive workspace operations.
- Read provisional/frozen prior outputs only as orientation; the verdict was independently reconstructed from the primary theorem statements and exponent inequalities.

Task / protocol hashes at intake:

- `tasks/G798.md`: `a6bd8741f1be69604f82b10f19768522b2c15ac1f18b21d8aad230d418adfa47`
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

## 2. Sources actually read

### Bado

Read the full August-2026 author-uploaded preprint by Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*. The audit targeted the custom distribution-transfer proposition, the moving Buchstab cutoff, the double Heath-Brown decomposition, the fixed-target residue interface, and the stated parameter ranges.

### Lichtman primary source

Read `literature/lichtman_2309.08522_source.tar`, SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Extracted and checked `primesAPGold2.tex`, especially:

- Siegel-Walfisz definition, around lines 447--454;
- Proposition 3.2 / `proposition:DoubleDivisor`, around lines 516--529;
- Heath-Brown identity and the proof decomposition, around lines 552--613;
- rough-modulus / separation / SW-maintenance lemmas, around lines 647--723;
- Proposition 5.2 / `proposition:MainProp`, around lines 1176--1194;
- the proof's divisor-tail truncation, around lines 1273--1279;
- `vartheta_alpha(t)` and well-factorable linear-sieve support factorization, around lines 1346--1394 and 1627--1630.

### Maynard primary input behind Lichtman Proposition 3.2

Read cached primary text `outputs/G38/maynard_2006.07088.txt`, SHA-256

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Checked Maynard Proposition 5.2: for `N1,N2 >= x^(3 epsilon)`, `N1 N2 M ~ x`, the divisor-function progression discrepancy is controlled for

`Q <= (x/M)^(2/3-3 epsilon)`, including the `log n1` variant.

## 3. Fixed-target residue check

Bado's local analytic scale satisfies

`N/(log N)^K <= x ~ rq <= N`.

Hence, for every fixed Lichtman epsilon and sufficiently large `N`,

`N < x^(1+epsilon)`.

Therefore the Goldbach residue `a=N` lies inside Lichtman Proposition 5.2's literal supremum

`sup_{0<|a|<x^(1+epsilon)}`.

Lichtman Proposition 3.2 is even more direct: its discrepancy estimate is uniform in nonzero `a` (with the modulus restricted to `(q,a)=1`). No fixed-residue / growing-residue quantifier mismatch was found.

## 4. Ordinary transfer reconstruction

For `r ~ x^rho`, `q ~ x^(1-rho)`, isolate the short variable `U=x^rho` and factor the total well-factorable modulus into blocks with principal exponents

- `Q1 = x^rho` minus fixed epsilon slack,
- `Q2 = x^(1-2rho)` minus fixed epsilon slack,
- `Q3 = 1`.

Substitution into Lichtman Proposition 5.2 gives the active large-residue inequality

`theta + 5 - 8 rho < 2`, hence

`rho > (3+theta)/8`.

With `theta=7/32`, this is

`rho > 103/256 = 0.40234375`.

The spectral fourth inequality gives the weaker threshold `41/107`. Thus the ordinary transfer is source-supported, with arbitrary fixed margin, on

`103/256 < rho < 1/2`.

For Bado's `a=221/125`, the bad interval begins at

`rho=96/221 = 0.434389...`,

leaving exact margin `1813/56576` above `103/256`.

## 5. Anatomy-dependent transfer reconstruction

Expose the largest Buchstab prime `ell ~ x^s`. In a Type-II Heath-Brown box isolate a short factor `U=x^nu`, and map the modulus factors as

- `Q1 ~ x^nu` with epsilon reserve,
- `Q2 ~ x^s`,
- `Q3 ~ x^(vartheta-s-nu)` with epsilon reserve.

The three nontrivial Lichtman inequalities become, at principal-exponent level,

1. `2 vartheta - s < 1`, giving `vartheta < (1+s)/2`;
2. `theta + 2 vartheta + 3s < 2`, giving `vartheta < 1-theta/2-3s/2`;
3. `2theta(vartheta-2s)+2vartheta+3s < 2`, giving
   `(1+theta)vartheta < 1-(3/2-2theta)s`.

At `theta=7/32` this reproduces exactly

`vartheta(s) = min{ (1+s)/2, (32-34s)/39, 57/64-3s/2 }`.

This exact agreement with the primary proposition is the main positive result of G798.

## 6. Double Heath-Brown / Proposition 3.2 fallback

Expand both prime weights with the `k=3` Heath-Brown identity and dyadically box all factors.

On Bado's paper-used compact range `21/50 < rho < 1/2`, if no variable lies in the Type-II interval, each prime expansion has exactly one factor larger than `x^(1/3+O(epsilon))`; all remaining factors have product `M=x^(O(epsilon))`.

Use those two large factors as `N1,N2` in Lichtman / Maynard Proposition 3.2. It permits modulus

`Q <= (x/M)^(2/3-3epsilon) = x^(2/3-O(epsilon))`.

Bado needs at most `x^(153/256-O(epsilon))`. The raw power margin is

`2/3 - 153/256 = 53/768 = 0.0690104...`,

so all finite dyadic / Heath-Brown epsilon losses fit comfortably.

## 7. Defects found and repairs

### R1. Coprimality support

Defect: the manuscript informally discards moduli with `(ell d,N)>1` because the congruence term has no solutions. That does not delete the expected term in a discrepancy.

Repair: carry the actual Goldbach sieve support from the outset:

`d | P_N(z)` and `ell ∤ N`, hence `(d ell,N)=1` identically. Preserve this support through the well-factorable convolution. No exponent loss.

### R2. Moving-cutoff freezing

Defect: after partitioning `ell` into short multiplicative packets, the manuscript invokes an upper-sieve estimate for the doubly conditioned sequence before proving its needed distribution.

Repair: from Buchstab positivity,

`S(A_ell,Y)-S(A_ell,ell) = sum_{Y<=p<ell} S(A_{ell p},p)`.

Drop the remaining sifting condition and count products in one residue class:

`S(A_{ell p},p) <= #A_{ell p} << N/(ell p)+1`.

With packet relative length `eta=(log N)^(-B)`, one packet contributes `O(eta^2 N + eta^2 Y^2)` and a dyadic range contains `O(eta^-1)` packets, so the total is

`O(eta N + eta Y^2)`.

For the paper-used `Y <= N^(19/96+o(1))`, the `Y^2` term is power-saving; choose `B` after the target log saving. This removes the circularity with no exponent loss.

### R3. Divisor-bounded long coefficient

Defect: the manuscript points to Lichtman Lemma 4.3 as if it discards large values of the long Heath-Brown coefficient.

Repair: Lichtman's actual proof first uses a divisor-function bound to remove boxes where either coefficient exceeds a large log power, normalizes the remaining coefficients to be 1-bounded, and only then uses Lemma 4.3 to preserve Siegel-Walfisz for the truncated short coefficient. Use that exact citation chain. No power loss.

### R4. Prime-power removal

Defect: Appendix A's abstract bounded-kernel statement suppresses the outer modulus sum and is false in that generality.

Repair for the actual discrepancy: for a fixed product pair, the congruence part sums only over divisors of `uv-N`, costing `tau(|uv-N|)=N^o(1)`, while the expected term costs `sum_{d<=D}1/phi(d)=N^o(1)`. Hence prime powers contribute

`(R^(1/2)Q + RQ^(1/2)) N^o(1)`,

which is power-saving on every compact paper-used `rho` range. Narrow the generic lemma to the arithmetic discrepancy or add the missing modulus-sum hypothesis.

## 8. Rough-support / Siegel-Walfisz audit

Lichtman Proposition 5.2 requires the isolated short coefficient to be rough and Siegel-Walfisz. This must be stated explicitly after Heath-Brown expansion.

The repair is to inherit the rough condition from the same fundamental-lemma restriction used in Lichtman's own prime proof; coefficients `1` and `mu` have the required base Siegel-Walfisz property, and divisor-value truncation preserves it by Lichtman Lemma 4.3. This is documentation/bookkeeping, not a new hypothesis.

## 9. Parameter conclusions

Paper-used range, after the four local repairs:

`21/50 < rho < 1/2`,

`max{1/9,1-2rho} < s < 19/96`,

`D_ell <= x^(vartheta(s)-s-eta)`, equivalently

`ell D_ell <= x^(vartheta(s)-eta)`

for arbitrary fixed positive margin `eta`.

No exponent shrink is required.

Transfer-only algebraic envelope: the same discrepancy mechanism can be pushed on compact subsets of

`1/3 < rho < 1/2`, `0 < s < 107/480`,

because `vartheta(s)-s>1/3` is the Type-II block nonnegativity wall. This larger envelope was recorded only as a G798 transfer observation; it does not certify Bado's later Buchstab integration there.

For the lower-sieve saving to remain in Bado's useful regime, `vartheta(s)>3s` restores the familiar `s<19/96` wall.

## 10. Verdict / claim status

- Fixed-`N` Lichtman residue interface: **PASS**.
- Ordinary transfer exponent algebra: **PASS**.
- Anatomy-dependent `vartheta(s)`: **PASS**.
- Double Heath-Brown / Proposition 3.2 fallback: **PASS**.
- Moving cutoff: **REPAIR**, elementary no-loss repair supplied.
- Coprimality support: **REPAIR**, no-loss support repair supplied.
- Long-coefficient truncation citation: **REPAIR**, correct Lichtman proof step identified.
- Prime powers: **REPAIR**, arithmetic discrepancy repair supplied.
- Sign chronology: **PASS**.
- Overall G798: **REPAIR**.

G798 finds no distribution-transfer obstruction to the rational paper endpoint `a=221/125=1.768`. This does not certify the singular-series normalization, Buchstab numerical coefficient, or the whole theorem; those belong to separate hostile audits.

**Binary Goldbach remains OPEN.**

## 11. Finalization record

- `RESULT.md` was written self-contained and then re-read in full on continuation.
- Re-read SHA-256 before finalization: `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd`.
- No mathematical edits are planned after this checkpoint.
- Final operations after this trace is saved: recompute/write `RESULT.sha256`; secret-scan and scope-validate `outputs/G798`; set `RESULT.md` read-only; register LWS `child-complete` with the final result hash; close the Goal plan and durable logical session.
