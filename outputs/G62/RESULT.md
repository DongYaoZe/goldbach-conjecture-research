# G62 RESULT — no published uniform-residue root-scale theorem closes the stable four-effective-factor endpoint

Date: 2026-08-29

Status: **[hostile audit complete; coverage refuted]**.

## Verdict

\[
\boxed{\textbf{NO published theorem checked here already closes the high-order-HB four-effective-factor endpoint.}}
\]

For the central stable cell

\[
n_1,n_2,n_3,n_4=x^{1/4+o(1)},\qquad
q=pr=x^{1/2+o(1)},\qquad p,r=x^{1/4+o(1)},
\]

with the Heath--Brown logarithm and an allowed tiny/divisor-bounded residual coefficient, none of the sourced Maynard, Lichtman, ABL, `tau_4/tau_k` AP, or 2026 `d_4` results simultaneously supplies:

1. the **localized fourfold coefficient class** actually produced by HB;
2. the **balanced rough semiprime root-scale modulus**;
3. the **specified / sufficiently uniform Goldbach residue**; and
4. an error at the required `o(x/log^2 x)` scale (or a proven one-sided constant below the exact parent margin).

This is a theorem-interface gap, not merely a missing citation. Goldbach's conjecture remains open.

---

## 1. The four-effective-factor coefficient is genuinely stable

Route040 gives the exact cross-`j` compression

\[
A_{K,s}=\sum_{j=s}^K(-1)^{j-1}\binom Kj\binom{j-1}{s-1}=(-1)^{s-1}.
\]

Hence for every fixed `K>=4`,

\[
\boxed{A_{K,4}=-1.}
\]

Increasing the HB order can make the `j=2` and `j=3` residuals small enough for Maynard's binary/Triple theorems, but it cannot make the pure four-effective-factor term small.

There is one bookkeeping correction to Route039's `m=x^o(1)` prose: for one fixed `K`, the crude `j=4` Möbius residual is only `m<=16x^(4/K)`, a small fixed power. One may make that power arbitrarily small by choosing a sufficiently large fixed `K` first. This does not rescue the argument because the pure `m=1` F4 sector is already present with coefficient `-1`.

---

## 2. Exact theorem mismatches

### Maynard

- **`DoubleDivisor`:** if two quarter variables are explicit, absorbing the other two leaves residual `M~x^(1/2)`, so the theorem sees endpoint size `X~x^(1/2)` and permits only

  \[
  q\le X^{2/3-o(1)}=x^{1/3-o(1)},
  \]

  versus required `q=x^(1/2+o(1))`: fixed exponent gap `1/6`. Grouping into two half-products instead creates two localized `tau_2`-weighted displayed slots, outside the unweighted DoubleDivisor interface.

- **`Triple`:** in the balanced modulus box it requires residual

  \[
  M<x^{1/8-o(1)}.
  \]

  A fourth quarter variable forces `M>=x^(1/4-o(1))`: fixed exponent gap `1/8`.

- **`MainProp`:** the relevant small modulus-factor ceiling is near `x^(1/10)`, while a balanced factor is `x^(1/4)`: gap `3/20`.

- **`Zhang`:** for `Q_1=Q_2=x^(1/4)`,

  \[
  Q_1^7Q_2^{12}=x^{19/4},
  \]

  but the hypothesis requires `<x^(4-10epsilon)`: exponent failure `3/4`. Other literal balanced-semiprime orientations collapse another size window. Maynard's own paper explicitly identifies four `x^(1/4+O(delta))` convolutions as an obstruction to the fully uniform setup.

### Lichtman / ABL

- Lichtman's DoubleDivisor has the same two-variable residual geometry: with two quarter variables absorbed, the root ceiling drops to about `x^(1/3)`.
- Lichtman's factorability machinery requires a different well-factorable modulus architecture; the indicator of a literal balanced semiprime is not automatically such a weight.
- The ABL Type-II interface allows flexible coefficients on non-modulus variables, but not arbitrary arithmetic weights on the moving modulus factors. The balanced-prime modulus restriction cannot simply be inserted into those slots. G51/G55/G56's primary-source reconstructions remain applicable after high-order HB.

### Classical / modern `tau_4` and `tau_k`

- **Linnik `tau_4`:** the quoted exponent `theta_4=1/2` means validity only for `q<=x^(1/2-epsilon)` in the standard exponent-of-distribution definition. It is not a root-plus-polylog uniform theorem.
- **Nguyen:** the beyond-root theorem requires special squarefree moduli with a large factor composed of primes below `x^(1/1168)`. A rough balanced semiprime `pr`, `p,r~x^(1/4)`, has gcd `1` with that small-prime product and fails the hypothesis completely; the constant also depends on fixed `a`.

---

## 3. The closest false positive: Fouvry--Radziwiłł `tau_4`

Fouvry--Radziwiłł's published complete-`tau_k` corollary gives, for

\[
Q\le x^{17/33-\epsilon}=x^{1/2+1/66-\epsilon},
\]

and a common residue `1<=|a|<=x/12`,

\[
\sum_{q\sim Q,(q,a)=1}|\Delta(\tau_k;x,q,a)|
\ll_\epsilon \frac{x}{(\log x)^{1-\epsilon}}.
\]

For `k=4`, this **does cross the square-root modulus barrier**, so modulus magnitude is not the objection.

The theorem still does not close G62:

1. it controls the **complete** `tau_4`, not one multidyadic factorization cell with four factors individually localized near `x^(1/4)`, an HB logarithm, and possibly a short signed residual convolution; a centered discrepancy has no pointwise monotonicity allowing one to discard all other `tau_4` cells;
2. its error `x/log^(1-epsilon)` misses the safe target `o(x/log^2)` by a factor `log^(1+epsilon)`;
3. it is not a `max_a` / fully growing-residue statement beyond its stated common-`a` range. Even if the Goldbach residue can be normalized to fit that range, points 1 and 2 remain fatal.

Their stronger arbitrary-log bilinear theorem requires a genuinely short/Siegel--Walfisz side. At the exact `x^(1/2):x^(1/2)` grouping of two quarter factors against two quarter factors, the beyond-root unbalanced mechanism disappears.

Thus the strongest-looking published `tau_4` citation is a **near-hit, not a closure theorem**.

---

## 4. Current 2026 `d_4` result still does not close it

Tomos Parry's *The distribution of d_4(n) in arithmetic progressions* was published in the *International Journal of Number Theory* on 8 May 2026. It pushes `d_4` to exponent `4/7`, but explicitly does so **when averaging over the residue `a mod q`**, and the relevant theorem uses prime moduli.

That does not give a bound for the distinguished Goldbach residue modulo a balanced semiprime. It also concerns complete `d_4`, not the HB-localized fourfold cell.

A fresh literature check through 2026-08-29 located no published result removing all of these restrictions simultaneously. This is a negative literature check, not a priority/novelty claim.

---

## 5. Pairing into two `tau_2`-type halves does not solve it by the generic large sieve

Set

\[
A(u)=\sum_{n_1n_2=u}w_1(n_1)w_2(n_2),\qquad
B(v)=\sum_{n_3n_4=v}w_3(n_3)w_4(n_4),
\]

so `u,v~x^(1/2)`. Character orthogonality followed by Cauchy and the multiplicative large sieve encounters `Q^2~x` at `Q~x^(1/2)`. With natural second moments for the localized divisor coefficients, this produces order `x` times logarithms, not `o(x/log^2)`.

Therefore the missing input is not a routine regrouping plus classical large sieve; it needs additional dispersion/Kloosterman/spectral structure adapted to the balanced `2+2` configuration.

---

## 6. Route035 and the four-gap sieve are insufficient

Route035/G57 already deletes the **canonical four-prime physical sub-sector** by a two-dimensional upper sieve. It does not dominate the full HB `F_4` coefficient class, in which an effective factor can itself be composite or arise from a convolution coefficient.

Route037/G58 gives only

\[
x(\log x)^{-8/5}
\]

for the generic four-effective-factor all-gap sector, leaving a `log^(2/5)` deficit against `x/log^2`.

So neither existing sieve argument supplies the missing full F4 estimate.

---

## 7. Weakest sufficient new input

### Safe, theorem-local target

One does **not** need a new theorem for complete `tau_4` in all residues and all root moduli. A much narrower result suffices.

For smooth dyadic weights with

\[
MN_1N_2N_3N_4\asymp x,\quad N_i=x^{1/4+o(1)},\quad M\le x^\eta
\]

for arbitrarily small fixed `eta`, and `|alpha_m|<=tau_C(m)`, define

\[
F_{4,\alpha}(n)=\sum_{mn_1n_2n_3n_4=n}
\alpha_m(\log n_1)W_0(m/M)\prod_{i=1}^4W_i(n_i/N_i).
\]

For `p,r=x^(1/4+o(1))`, it is enough to prove for the **actual parent modulus weight** `omega_{p,r}` and actual Goldbach residue family `a_N` that

\[
\boxed{
\sum_{p\sim P}\sum_{r\sim R}
|\omega_{p,r}|\,|\Delta(F_{4,\alpha};x,pr,a_N)|
=o\!\left(\frac{x}{(\log x)^2}\right).
}
\tag{Needed-F4}
\]

This is weaker than a general uniform-residue `tau_4` theorem: only the balanced semiprime family, the localized F4 weights, and the Goldbach residue(s) are needed.

Equivalently, the natural analytic missing theorem is a **balanced `2+2` dispersion estimate** for two half-length localized `tau_2`-type convolution coefficients, allowing the tiny HB residual and balanced-semiprime modulus support, with total error `o(x/log^2)` after the real outer weights.

### Potentially weaker one-sided target

Because the F4 coefficient is exactly `-1`, only the sign of `Delta(F4)` that turns into a negative parent error is dangerous. After an exact sign/normalization bridge from the HB F4 term to the Route010/014 remaining block, a one-sided estimate on

\[
(\Delta(F_{4,\alpha}))_+
\]

below the **mapped parent negative-margin budget** would suffice.

Route010 says a counterexample forces a dyadic negative block of magnitude

\[
(2e^\gamma\log2-o(1))\frac{N}{(\log N)^2},\qquad
2e^\gamma\log2=2.4690906498\ldots,
\]

and Route014 supplies its budgeted one-hole refinement. But these are parent-block constants, **not automatically F4 constants**. Without proving the bridge and showing all other blocks are within budget, it would be invalid to claim that any particular F4 upper-sieve constant below `2.469...` closes Goldbach.

So the present hierarchy is:

1. **safe sufficient input:** `(Needed-F4)`;
2. **weaker possible input:** one-sided positive-discrepancy control below the exactly transported Route010/014 budget, after a new bridge lemma.

---

## 8. Important G61 scope correction: quarter-scale is not the whole F4 survivor

G61 completed during this audit and materially corrected Route039. It verifies that the first stable low-effective-factor **count** is four, but refutes the claim that the survivor is uniquely the symmetric quarter box. A relative-open pure F4 region near

\[
(0.18,0.18,0.32,0.32)
\]

also survives all currently mapped binary/Triple/MainProp/Zhang mechanisms by fixed exponent margins.

Therefore even a new theorem proving `(Needed-F4)` **only at exactly four quarter-scale factors** would solve the central G62 stress test but would **not** close the entire high-order HB proof architecture. The eventual input must either cover the broader four-factor exponent region or be accompanied by a new switching/partition argument reducing those non-quarter boxes to existing theorems.

---

## 9. Classification

| Claim | G62 verdict |
|---|---|
| four-effective-factor coefficient shrinks with higher HB order | **refuted**; exact coefficient is `-1` |
| Maynard DoubleDivisor covers four-quarter endpoint after regrouping | **refuted**; residual/weighted-slot mismatch |
| Maynard Triple covers it | **refuted**; residual exponent `1/4` vs allowed `<1/8` |
| Maynard Zhang/MainProp cover literal balanced semiprime endpoint | **refuted** by explicit exponent/factorization inequalities |
| Lichtman factorable/DoubleDivisor closes the endpoint | **refuted** |
| ABL Type II accepts balanced-prime modulus weights directly | **refuted** by coefficient-interface reconstruction |
| Linnik `theta_4=1/2` includes root-plus-polylog | **refuted**; means `x^(1/2-epsilon)` |
| Nguyen beyond-root `tau_k` includes rough balanced semiprimes | **refuted** by small-prime-factor hypothesis |
| Fouvry--Radziwiłł `tau_4` has sufficient modulus exponent | **yes** |
| Fouvry--Radziwiłł `tau_4` has sufficient localization/error strength | **no**; complete function and `log^(1-eps)` only |
| Parry 2026 `d_4` gives specified-residue balanced-semiprime theorem | **no**; residue average + prime modulus |
| generic `2+2` character large sieve is enough | **no** |
| Route035 deletes all HB F4 | **no**; canonical four-prime sub-sector only |
| published black-box closure of central G62 endpoint found | **no** |
| weakest safe new input | localized balanced-semiprime F4 discrepancy `o(x/log^2)` |
| weaker sign-aware input may suffice | **yes, only after exact Route010/014 bridge** |
| symmetric quarter box is unique surviving F4 geometry | **refuted by G61** |
| Goldbach conjecture | **open** |

## Bottom line

The literature already contains results that separately possess each attractive feature — full residue uniformity, beyond-root divisor distribution, arbitrary-log saving, or flexible coefficient sequences — but **not in the same theorem at the balanced fourfold endpoint**. The shortest credible next theorem is not “prove a better Bombieri--Vinogradov theorem for all `tau_4`”; it is the narrower balanced-semiprime, localized fourfold / `2+2` dispersion estimate `(Needed-F4)`, or an even weaker one-sided version after an exact global-margin bridge.

No Lean/lake command was run. No push was performed.
