# G318 TRACE — exhaustive primary-source audit for `mu(m) Lambda(N-qm)`

Date: 2026-08-30
Role: literature / theorem-interface adversarial audit
Durable child: `goldbach-g318-260830`
Logical session: `s_f6223750a4b565dba1142738`

## 0. Scope and discipline

Task target:

\[
S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\qquad N\ \text{fixed even}.
\]

The parent Route118/126 use this only through a special signed selector aggregate, but G318 was asked to determine whether current primary literature already supplies an **unconditional pointwise fixed-target** estimate for this prime–Möbius form, or for a theorem that legally maps to it.

Discipline followed:

- read `00_RESEARCH_PROTOCOL.md` and `tasks/G318.md`;
- read parent Routes116–126 independently;
- did **not** read sibling `RESULT.md` or `TRACE.md` files;
- no Lean/lake; no push;
- all child-owned writes confined to `outputs/G318`;
- fixed even target `N` was never replaced by an average over `N`;
- ordinary `q`/slope localization and positive Cauchy/BDH were not treated as harmless, in accordance with Route126.

## 1. Parent theorem-facing object

Route118 gives

\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\]
where the live selector support after exact cancellations/tail deletion is

\[
q=1\quad\text{or}\quad R<q\le Q_A=N^{o(1)}.
\]

Route121/126 certify the no-free-lunch atom:

- ordinary smooth `q` localization isolates `q=1` because the support has a gap `2<=q<=R`;
- after expanding `Lambda=mu*log`, ordinary `k` localization of `q=1` exposes fixed-target affine two-Möbius correlations, with the `k=2` parity-restricted reflected atom;
- therefore a theorem that is uniform under standard localizers is strictly stronger than the one fixed signed selector aggregate actually needed.

The literature audit below tests the raw prime–Möbius family without weakening this fixed-target requirement.

## 2. Exact geometry certificate

The two affine arguments in the raw sum are

\[
L_1(m)=m,\qquad L_2(m)=N-qm.
\]

Their homogeneous slopes have ratio

\[
\frac{-q}{1}=-q.
\]

Any nondegenerate one-variable affine reparameterization `m=alpha n+beta` multiplies both slopes by the same `alpha`, so this ratio remains `-q`. Therefore:

> **Orientation invariant.** No affine reparameterization can turn `(m,N-qm)` with `q>0` into a common-shift pair `(n+h,n+a)`, whose slope ratio is `+1`.

This is the first exact reason that positive-shift Möbius-on-primes theorems do not literally contain the fixed-reflection target.

It also gives the exact finite-complexity obstruction for the Tao–Teräväinen linear-forms interface: in one variable the coefficient vectors `1` and `-q` are linearly dependent. Their quantitative linear-equations theorem explicitly excludes pairwise linearly dependent homogeneous parts.

## 3. Primary-source audit A — Lichtman, shifted primes with Möbius

Primary source:

- Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*;
- arXiv:2009.08969v2, PDF page 1 onward; published in *Quarterly Journal of Mathematics* 73 (2022), 729–757.
- audited local PDF SHA-256: `7f7421c328f01dcf18565b1840a0d9e66e9f901ee966b414c8bde5f9e49a4456`.

### Theorem 1.1, PDF p.1

If `H<X` and `log H/log_2 X -> infinity`, then

\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)).
\]

If `H=X^theta`, then for every `delta>0`,

\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|
\ll_{\theta,\delta}
\frac{H\pi(X)}{(\log X)^{1/3-\delta}}.
\]

**Averaging variable:** shift `h`.

**Target status:** not fixed; the theorem permits exceptional prescribed shifts.

**Slope:** unit positive shift `p+h`; no negative-reflection/dilation parameter `q`.

**Residue primitivity:** no AP modulus in the theorem.

**Saving:** qualitative `o(1)` on average, or `(log X)^(-1/3+delta)` beyond prime density when `H=X^theta`.

**Mapping verdict:** no legal map to `mu(m)Lambda(N-qm)` because (i) target is a prescribed fixed `N`, (ii) the affine orientation is opposite, and (iii) the quantitative saving is insufficient for the parent `o(N/log N)` scale even if one ignored those two structural failures.

### Theorem 1.3, PDF p.2 — closest direct mixed `mu`–`Lambda` theorem

For `(log X)^300 < H < X`, `H=(log X)^{psi(X)}`, fixed distinct prime shifts `a_i`, and `m,k>=1`,

\[
\sum_{h_1,\ldots,h_m\le H}
\left|
\sum_{n\le X}
\prod_{j=1}^m\mu(n+h_j)
\prod_{i=1}^k\Lambda(n+a_i)
\right|
\ll
\frac{XH^m}{\min\{\psi(X)^m,(\log X)^{m/3-\delta}\}}.
\]

For `m=k=1`, this is the closest refereed unconditional theorem found to a `mu*Lambda` linear-form correlation.

**Averaging variable:** the Möbius shift `h`.

**Fixed/averaged target:** the `Lambda` shift `a` may be fixed, but the Möbius shift is averaged. It does not control a prescribed member.

**`b/q` uniformity:** none; both affine forms have homogeneous coefficient `+1`.

**Weight class:** one or more Möbius factors against fixed von Mangoldt shifts.

**Saving:** at most `(log X)^(-1/3+delta)` for `m=1` after the displayed specialization.

At the weighted scale relevant to G318, the average individual size allowed by this theorem is

\[
\asymp X(\log X)^{-1/3+\delta},
\]
whereas the parent needs `o(X/log X)` on a localized `q=1`-scale statement. Thus the theorem misses by the factor

\[
(\log X)^{2/3+\delta}
\]
**even before** the fixed-shift and orientation failures are confronted.

### Corollary 1.5, PDF p.2; Theorem 6.3, PDF p.22

These give cancellation for all but `O_A(H^m(log X)^(-A))` shifts, or all but `O_K(H(log X)^(-K))` shifts in a more general bounded-factor form.

This exceptional-set saving can be arbitrarily strong in cardinality, but it does not certify that the one shift dictated by the fixed Goldbach target is nonexceptional.

### Theorem 6.2, PDF p.21

The full technical theorem averages all Möbius shifts `h_j` and allows a moderate-growth function `G(n)`. Its arbitrary adjustable logarithmic term is accompanied by an atypical-factor contribution; after specializing to prime/von-Mangoldt correlations, Theorem 1.3 is the relevant consequence and the displayed saving is only `1/3-delta` in the one-Möbius case.

**Conclusion for Lichtman 2022:** strongest genuine direct near miss, but decisively averaged in the wrong parameter and too weak quantitatively at `m=1`; it does not give a pointwise fixed-target theorem.

## 4. Primary-source audit B — Murty–Vatwani: the direct shifted-prime AP statement is conjectural

Primary source:

- M. Ram Murty and Akshaa Vatwani, *Twin primes and the parity problem*, J. Number Theory 180 (2017), 643–659;
- local primary PDF SHA-256 `0d53d7e1ed7879ffb0fbdb958832d9697ea37d2b261ab2db56a3cf62adbe861e`.

### Fixed shifted-prime Möbius correlation, equation (1.2), PDF p.3

They explicitly identify

\[
\sum_{n\le x}\Lambda(n)\mu(n+h)=o(x)
\]
for fixed nonzero `h` as the rank-one shifted-prime analogue of Chowla and state that it is expected to be of the same level of difficulty as the prime-pair asymptotic.

This is already a **conjectural** positive-slope cousin of the G318 target.

### Shifted Möbius Elliott–Halberstam conjecture, equation (1.4), PDF p.4

For fixed `h`, they postulate

\[
\sum_{q\le x^\theta}\max_{y\le x}\max_{(a,q)=1}
\left|
\sum_{n\le y\atop n\equiv a\pmod q}\Lambda(n)\mu(n+h)
-
\frac1{\phi(q)}\sum_{n\le y}\Lambda(n)\mu(n+h)
\right|
\ll_A \frac{x}{(\log x)^A}.
\]

**Averaging variable:** AP modulus `q`, with maximum over endpoints/residues.

**Target:** fixed positive shift `h`.

**Residue condition:** reduced residues `(a,q)=1`.

**Saving:** arbitrary logarithmic, **conjectural**.

### Theorem 1.1, PDF p.4

Murty–Vatwani prove that suitable prime Elliott–Halberstam plus this shifted-Möbius EH conjecture breaks the parity barrier; in particular their assumptions imply twin-prime consequences and identify the prime-pair and shifted-Möbius correlations.

This is not an unconditional input for G318; it is a hardness certificate showing that an AP-uniform pointwise shifted-prime-Möbius theorem of the desired strength lives at the parity barrier.

## 5. Primary-source audit C — Murty–Vatwani / Siebert–Wolke all-residue Möbius BV

Primary source inspected:

- Murty–Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111–123;
- local PDF SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

### Proposition 3, PDF p.5 (journal p.115)

For each `A>0` there is `B>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\]

**Averaging:** modulus `q`.

**Residues:** **all residue classes**, not only primitive/reduced ones.

**Endpoint:** maximal in `y`.

**Weight:** a single Möbius factor; no prime/von-Mangoldt factor.

**Saving:** arbitrary log up to the square-root BV level.

This is precisely the kind of theorem already used in Routes111/118 to delete the one-sign Type-I collar. It does not estimate the remaining `mu(m)Lambda(N-qm)` correlation because the prime weight depends on the live Möbius variable and fixed target.

## 6. Primary-source audit D — Carella's direct-looking result is conditional

Primary source:

- N. A. Carella, arXiv:2206.12956v3, *Results for the Mobius Function and Liouville Function over the Shifted Primes*;
- local PDF SHA-256 `388d1903735f9bc28055e5d6d554055f002734a0271adadb91a7a848c3161e35`.

The abstract itself describes the Möbius result as conditional.

### Hypothesis 2.1, PDF p.6

The paper postulates a Bombieri–Vinogradov-type estimate for Möbius on shifted primes over moduli up to `x^(1/2)/(log x)^B`, with arbitrary logarithmic saving.

This is exactly the missing shifted-prime distribution input, not a proved theorem.

### Theorem 1.1, PDF p.4; proof/Theorem 2.4, PDF p.7

The theorem is explicitly stated as **“Assume Hypothesis 2.1”** and gives for fixed nonzero `a`

\[
\sum_{p\le x}\mu(p+a)=O\!\left(\frac{x}{(\log x)^c}\right).
\]

The proof on p.7 invokes Hypothesis 2.1 at equation (14).

### Theorem 4.1, PDF p.27

The paper then states

\[
\sum_{n\le x}\Lambda(n)\mu(n+a)
=O\!\left(\frac{x}{(\log x)^c}\right)
\]
for arbitrary `c>1`, by partial summation from Theorem 1.1.

Therefore Theorem 4.1 **inherits Hypothesis 2.1**. It is not an unconditional pointwise `mu*Lambda` theorem.

Even as a conditional theorem it treats the positive-slope pair `(n,n+a)`, not the reflected/dilated pair `(m,N-qm)`.

**Conclusion:** Carella must not be cited as an unconditional solution to G318.

## 7. Primary-source audit E — Fouvry–Radziwiłł unbalanced convolution dispersion

Primary source:

- Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672v1;
- PDF SHA-256 `acd95e779aa90388e1ec7cb61747cc5c9eccc817b6b5ae7b9b4bdfda510e0798`;
- local TeX SHA-256 `6206814742ed079d75742556d0a214f3e8db97419aa813d4c0cb4e6acb052cb7`.

### Corollary 1.1, PDF p.3

For divisor-bounded sequences `alpha_m`, `beta_n`, with `beta` Siegel–Walfisz, they prove

\[
\sum_{Q<q\le2Q\atop(q,a)=1}
\left|
\sum_{x<mn\le2x\atop mn\equiv a\pmod q}\alpha_m\beta_n
-
\frac1{\phi(q)}
\sum_{x<mn\le2x\atop(mn,q)=1}\alpha_m\beta_n
\right|
\ll_A x(\log x)^{-A}
\]
under three explicit unbalanced ranges, including

\[
\exp((\log x)^\varepsilon)\le N\le Q^{-11/12}x^{17/36-\varepsilon}
\]
with `1<=|a|<=x/12`, and ranges with `Q<=x^(53/105-eps)`.

**Averaging:** modulus `q`, after absolute value per modulus.

**Residue:** reduced `(q,a)=1`.

**Weights:** divisor-bounded multiplicative-convolution coefficients; one factor must satisfy Siegel–Walfisz.

**Saving:** arbitrary logarithmic.

**Fatal mismatch:** the geometry is the **multiplicative convolution** `mn`, not the fixed additive equation `qm+p=N`. No substitution turns `N-qm` into the product variable without destroying the coefficient class/fixed target. Moreover positive absolute-value modulus averaging is exactly the kind of sign loss Route126 warns against.

## 8. Primary-source audit F — Wright 2026 improvement

Primary source:

- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026);
- PDF SHA-256 `c2dfe4e9c470d483e1a8fd2929a5124739e9ec97ea403f4debf5f42c1ab31229`;
- TeX SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

### Corollary 2.2, PDF p.4

Same theorem architecture as Fouvry–Radziwiłł, with `alpha_m,beta_n` divisor-bounded, `beta` Siegel–Walfisz, and

\[
\sum_{Q<q\le2Q\atop(q,a)=1}|E(\alpha,\beta,M,N,q,a)|
\ll_A X(\log X)^{-A}
\]
under improved ranges, including

\[
N\le Q^{-33/28}X^{17/28-\varepsilon}
\]
and `Q<=X^(45/89-eps)` in other regimes.

### Theorem 2.3, PDF p.5

Gives the explicit improved dispersion bound and quantifies the gain over [FR] (`N^(1/8)` in one term and `N^(2/5)` in another).

**Averaging:** AP modulus `q`, with absolute values.

**Residue:** `(a,q)=1`.

**Weight class:** multiplicative-convolution sequences, one Siegel–Walfisz.

**Saving:** arbitrary log in Corollary 2.2.

**Mapping verdict:** same fatal product-vs-fixed-additive geometry as [FR]. Wright's 2026 improvement does not create an affine fixed-target `mu(m)Lambda(N-qm)` theorem.

The paper's introduction explicitly notes that even for prime-type multiplicative convolutions no fixed positive exponent beyond square root is known in complete generality; its improvement depends on unbalanced multiplicative factorization.

## 9. Primary-source audit G — Lichtman 2023 prime AP distribution beyond square root

Primary source:

- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522v1;
- PDF SHA-256 `665693af46aee2d743e0a1f61c6e35464dc8113e3083b9f3546bfa7de98c55b5`;
- source tar SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

### Corollary 1.5, PDF p.3

For fixed nonzero residue `a` and triply well-factorable weights `lambda_q` of level `x^theta`, `theta<66/107`,

\[
\sum_{q\le x^\theta\atop(a,q)=1}\lambda_q
\left(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\right)
\ll_{a,A,\varepsilon} x(\log x)^{-A}.
\]

### Theorem 1.7, PDF p.4

Provides explicit uniformity in growing residues. With the Kim–Sarnak spectral exponent it yields level `66/107≈0.617` for small residue, and a uniform large-residue level up to `153/256≈0.597` in the stated regime, again for triply well-factorable modulus weights.

**Averaging:** signed factorable modulus average.

**Residue:** reduced `(a,q)=1`.

**Weight:** prime counting/AP discrepancy only; no Möbius quotient attached to each prime.

**Saving:** arbitrary log.

**Target status:** fixed residue can be handled, even growing residue, but the theorem cannot absorb the arithmetic weight

\[
\mu((N-p)/q)
\]
inside a prime progression. Opening that weight changes the theorem to the hard two-sign fixed-target object. Thus the strong modulus range does not resolve G318.

Theorem 1.2 on PDF p.2 is a fixed-even-target **upper bound** for Goldbach representations, `G(a)<=3.3907 Pi_a(a)`, not a signed prime–Möbius cancellation theorem.

## 10. Primary-source audit H — Tao–Teräväinen quantitative Gowers / linear forms

Primary source:

- Terence Tao and Joni Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, JEMS 27 (2025), 1321–1384; arXiv:2107.02158v4;
- audited PDF SHA-256 `dc916d4f5e6488f8fc57900db468e7e4ae6cc8317cd1ce55207d8c90563f2bbc`.

### Theorem 1.4, PDF p.4

For fixed `k>=2`,

\[
\|\mu\|_{U^k[N]}\ll(\log\log N)^{-c},
\]
with the corresponding Cramér-approximated von Mangoldt uniformity.

This is global single-function Gowers uniformity, not a pointwise fixed additive convolution coefficient.

### Theorem 1.6, PDF p.5

For a system of affine-linear forms

\[
\psi_i(n)=n\cdot\dot\psi_i+\psi_i(0)
\]
with bounded coefficient parameter `L`, the theorem assumes **no two homogeneous coefficient vectors are linearly dependent** and obtains a quantitative asymptotic for prime linear patterns, with error `O(N^d(log log N)^(-c))`.

For G318, the forms `m` and `N-qm` have homogeneous vectors `1` and `-q`, hence are linearly dependent for every `q`. The finite-Cauchy–Schwarz-complexity hypothesis therefore fails exactly.

A second issue is coefficient uniformity: the theorem fixes `L`; Route118 allows `q` to grow (subpower). But this is secondary because the theorem already fails at the fixed atom `q=1`.

**Conclusion:** quantitative Gowers uniformity cannot be cited as a black-box proof of the reflected two-form correlation.

## 11. Primary-source audit I — 2026 almost-all short-interval uniformity

Primary source:

- Kaisa Matomäki, Maksym Radziwiłł, Xuancheng Shao, Terence Tao, Joni Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770v2 (23 Jan 2026), accepted/published in Invent. Math. 244 (2026);
- PDF SHA-256 `3d37e2a093b2fc0f76f82c3acdd09a5315b1089a70e77cd3375e5278fdd93610`.

### Theorem 1.3, PDF p.8

For appropriate `H`, the Gowers uniformity estimates for `Lambda-Lambda^sharp` and `mu` hold for all interval starting points `x in [X,2X]` **outside an exceptional set** of measure `O_{A,eps}(X log^{-A}X)`.

### Theorem 1.5, PDF p.9

Obtains Hardy–Littlewood prime correlations for a **proportion `1-o(1)` of shifts** `1<=h<=H`.

These are strong 2026 uniformity improvements, but their escape hatch is exactly the wrong quantifier for G318: the designated fixed Goldbach target/shift may lie in the exceptional set. They do not produce every-fixed-`N` reflected `mu*Lambda` cancellation.

## 12. Quantitative comparison table

| Source / result | Exact page | Averaged variable | Every fixed target? | `q/b` uniformity | Residues | Weight/geometry | Saving | G318 verdict |
|---|---:|---|---|---|---|---|---|---|
| Lichtman 2022 Thm 1.1 | p.1 | shift `h` | **No** | unit positive slope only | n/a | Möbius on shifted primes | avg `log^{-1/3+delta}` | wrong quantifier, orientation |
| Lichtman 2022 Thm 1.3 | p.2 | Möbius shifts `h_j` | **No** | fixed common slope | n/a | mixed `mu`–`Lambda` | for one `mu`, `log^{-1/3+delta}` | closest genuine theorem; still too weak + averaged |
| Murty–Vatwani 2017 (1.4) | p.4 | modulus `q` | fixed `h`, but **conjectural** | modulus to `x^theta` conjecturally | `(a,q)=1` | `Lambda(n)mu(n+h)` AP | arbitrary log conjecturally | parity-barrier hypothesis |
| Murty–Vatwani 2018 Prop 3 | p.5 / j.p.115 | modulus | endpoints uniform | `q<=sqrt x/log^B` | **all residues** | single `mu` AP | arbitrary log | already deletes Type-I only |
| Carella 2022 Thm 1.1 / 4.1 | pp.4,27 | none in conclusion | fixed positive shift | no dilation | Hyp. 2.1 uses AP family | `mu(p+a)` / `Lambda(n)mu(n+a)` | arbitrary log | **conditional on Hyp.2.1** |
| Fouvry–Radziwiłł Cor 1.1 | p.3 | modulus `q` | fixed residue, not fixed additive target | explicit unbalanced ranges | `(a,q)=1` | multiplicative convolution `mn` | arbitrary log | wrong geometry + abs q-average |
| Wright 2026 Cor 2.2 / Thm 2.3 | pp.4–5 | modulus `q` | same | improved unbalanced ranges | `(a,q)=1` | multiplicative convolution | arbitrary log | wrong geometry + abs q-average |
| Lichtman 2023 Thm 1.7 | p.4 | signed factorable moduli | fixed/growing residue | level up to `~0.617`/`~0.597` | `(a,q)=1` | prime AP discrepancy | arbitrary log | cannot absorb `mu((N-p)/q)` |
| Tao–Teräväinen Thm 1.6 | p.5 | box variables | asymptotic global pattern | bounded fixed coefficients | local factors | finite-complexity linear prime system | `(log log)^{-c}` | pair `(1,-q)` excluded as dependent |
| MRSTT 2026 Thm 1.3 | p.8 | interval start via exceptional-set theorem | **No** | no live slope theorem | n/a | short-interval Gowers | qualitative / exceptional `log^{-A}` measure | wrong fixed-target quantifier |

## 13. Exact target rewrites and why AP theorems do not attach

The target may be written as

\[
S_q(N)=
\sum_{n<N\atop n\equiv N\pmod q}
\Lambda(n)\mu\!\left(\frac{N-n}{q}\right).
\]

This exposes the precise obstruction to prime-AP inputs: the residue condition is easy, but the coefficient attached to each prime is a **live reflected Möbius quotient**. Prime AP theorems estimate `Lambda(n)` (or `1_P(n)`) against coefficients depending on the modulus, not an arbitrary arithmetic function of the quotient `(N-n)/q` with a second sign.

Alternatively, expanding `Lambda=mu*log` gives the Route118 equation

\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\]
which restores the fixed-target two-sign core and explains why applying dispersion after opening the prime does not reduce to one of the one-sign AP theorems above.

## 14. Quantitative parent-scale ledger

Let `L=log N`.

For fixed small `q`, the raw length of the `m` sum is `X_q≈N/q`. The trivial pointwise bound is

\[
|S_q(N)|\ll X_q L.
\]

The parent localized theorem scale is `o(N/L)`; at `q=1` one needs a genuine logarithmic saving relative even to the natural prime-density scale, and much more than norm-only absolute-value bookkeeping.

Closest genuine mixed theorem (Lichtman Theorem 1.3, `m=k=1`) supplies only average-shift size

\[
\ll X/L^{1/3-\delta},
\]
so it is larger than `X/L` by `L^{2/3+delta}`. Its almost-all refinement does not fix the specified shift.

The sources that do supply arbitrary-log saving (Murty–Vatwani Möbius BV, FR/Wright dispersion, Lichtman factorable prime AP) either contain only one arithmetic sign or have multiplicative/product geometry and modulus averages. The one source displaying arbitrary-log pointwise `mu*Lambda` cancellation (Carella Theorem 4.1) assumes the unproved shifted-prime BV Hypothesis 2.1.

## 15. Reusable no-go statement

### G318-A — fixed-reflection source-interface certificate

For every positive integer `q`, the pair of affine forms

\[
(m,N-qm)
\]
obeys the following:

1. its slope ratio is `-q`, invariant under one-variable affine reparameterization;
2. it cannot be transformed into the common positive-shift pair treated by Lichtman-type averaged shifted-prime theorems;
3. its homogeneous coefficient vectors are linearly dependent, so it lies outside Tao–Teräväinen's finite-complexity linear-equations interface;
4. rewriting the prime variable as an AP leaves the live quotient weight `mu((N-p)/q)`, which is not covered by prime-AP distribution theorems;
5. opening `Lambda` restores a two-Möbius fixed-target equation, not an unbalanced multiplicative convolution.

Therefore none of the audited unconditional primary theorems implies

\[
S_q(N)=o(N/L)
\]
for every fixed even `N`, even for the atom `q=1`.

This is a theorem-interface no-go, not an impossibility theorem for all future methods and not a lower bound for `S_q(N)`.

## 16. Source hash ledger

Project/task:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- task G318: `e7bffbc06f97e55d6454772a26fbda4abde4f16d8c5772e6fa877f111feba184`
- Routes116–126 hashes were recorded during the session; see Local Shell audit log.

Primary PDFs/source used:

- Lichtman 2009.08969: `7f7421c328f01dcf18565b1840a0d9e66e9f901ee966b414c8bde5f9e49a4456`
- Murty–Vatwani *Twin primes and parity*: `0d53d7e1ed7879ffb0fbdb958832d9697ea37d2b261ab2db56a3cf62adbe861e`
- Murty–Vatwani JRMS: `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`
- Carella 2206.12956: `388d1903735f9bc28055e5d6d554055f002734a0271adadb91a7a848c3161e35`
- Fouvry–Radziwiłł PDF: `acd95e779aa90388e1ec7cb61747cc5c9eccc817b6b5ae7b9b4bdfda510e0798`
- Wright 2604.25177 PDF: `c2dfe4e9c470d483e1a8fd2929a5124739e9ec97ea403f4debf5f42c1ab31229`
- Lichtman 2309.08522 PDF: `665693af46aee2d743e0a1f61c6e35464dc8113e3083b9f3546bfa7de98c55b5`
- Tao–Teräväinen 2107.02158 PDF: `dc916d4f5e6488f8fc57900db468e7e4ae6cc8317cd1ce55207d8c90563f2bbc`
- MRSTT 2411.05770 PDF: `3d37e2a093b2fc0f76f82c3acdd09a5315b1089a70e77cd3375e5278fdd93610`

## 17. Final research status before RESULT

- unconditional pointwise fixed-target theorem for `sum mu(m)Lambda(N-qm)`: **NOT FOUND**;
- unconditional theorem for fixed positive shift `sum Lambda(n)mu(n+h)=o(x)`: still represented in the audited literature as conjectural / average-shift only;
- direct-looking Carella arbitrary-log theorem: **conditional on Hypothesis 2.1**, not usable;
- best direct refereed mixed `mu`–`Lambda` result: Lichtman Theorem 1.3, averaged over Möbius shifts and quantitatively `log^{-1/3+delta}` for one Möbius factor;
- best AP/dispersion inputs: strong but wrong geometry/averaging/sign interface;
- 2026 short-interval advances: almost-all interval/shift quantifiers, not every fixed target;
- Goldbach conjecture: **OPEN**.
