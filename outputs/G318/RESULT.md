# G318 RESULT — primary-source audit of pointwise prime–Möbius fixed-target estimates

## Verdict

**Negative source certificate.** As of the audited literature through 2026-08-30, I found **no unconditional primary theorem** that gives a pointwise every-fixed-even-`N` estimate of the required shape for

\[
S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
not even for the isolated atom `q=1`, at the parent scale `o(N/log N)`.

The closest genuine refereed mixed `mu`–`Lambda` theorem is Lichtman, *Averages of the Möbius function on shifted primes*, Theorem 1.3 (primary PDF p.2). It proves strong cancellation only **after averaging the Möbius shift**, with one-Möbius saving at most `(log X)^(-1/3+delta)`. It neither controls a prescribed fixed target nor has the reflected slope geometry `(m,N-qm)`, and its displayed quantitative saving is weaker than the needed `1/log X` scale.

A direct-looking pointwise preprint theorem of Carella does **not** change this conclusion: its Theorem 1.1 explicitly assumes Hypothesis 2.1, a Bombieri–Vinogradov-type conjecture for Möbius on shifted primes, and its later `Lambda(n)mu(n+a)` Theorem 4.1 inherits that hypothesis. It is therefore conditional, not an unconditional source.

The strongest AP/dispersion theorems audited—Murty–Vatwani/Siebert–Wolke Möbius BV, Fouvry–Radziwiłł, Wright 2026, and Lichtman 2023—either carry only one arithmetic sign or concern multiplicative-convolution / modulus-averaged prime distribution. None accepts the live reflected quotient weight

\[
\mu\!\left(\frac{N-p}{q}\right)
\]
inside a fixed prime progression.

Goldbach remains **OPEN**.

## Averaging source

The decisive audit question is not merely whether a theorem has cancellation, but **where its averaging occurs**.

### 1. Lichtman 2022 — average over the Möbius shift

Theorem 1.1 (PDF p.1):

\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)),
\]
and for `H=X^theta`,

\[
\ll_{\theta,\delta}\frac{H\pi(X)}{(\log X)^{1/3-\delta}}.
\]

Theorem 1.3 (PDF p.2), the closest direct mixed theorem, gives for fixed `a_i` but averaged Möbius shifts `h_j`

\[
\sum_{h_1,\ldots,h_m\le H}
\left|\sum_{n\le X}
\prod_j\mu(n+h_j)\prod_i\Lambda(n+a_i)\right|
\ll
\frac{XH^m}{\min\{\psi(X)^m,(\log X)^{m/3-\delta}\}}.
\]

For `m=k=1`, the average is over precisely the shift that would need to be prescribed in a fixed-target application. Almost-all-shift corollaries leave exceptional shifts and therefore cannot certify the Goldbach-prescribed target.

### 2. Murty–Vatwani 2017 — the desired shifted-prime AP averaging is conjectural

Equation (1.4), PDF p.4, postulates a shifted-Möbius Elliott–Halberstam conjecture: a modulus average with arbitrary-log saving for

\[
\Lambda(n)\mu(n+h)
\]
with fixed `h`. This is **not a theorem**. Their Theorem 1.1 shows that such information, combined with prime Elliott–Halberstam, breaks the parity barrier and yields twin-prime consequences.

### 3. Murty–Vatwani/Siebert–Wolke — modulus average for one Möbius sign

Proposition 3 of *A remark on a conjecture of Chowla* (primary PDF p.5; journal p.115) gives

\[
\sum_{r\le x^{1/2}/(\log x)^B}
\max_{a\pmod r}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\pmod r}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

This is an all-residue, maximal-endpoint Möbius Bombieri–Vinogradov theorem. It is already the input used by the parent routes to delete the one-sign Type-I collar. It does not include the prime weight.

### 4. Fouvry–Radziwiłł / Wright — average over AP moduli after absolute values

Fouvry–Radziwiłł Corollary 1.1 (PDF p.3) and Wright 2026 Corollary 2.2 / Theorem 2.3 (PDF pp.4–5) prove arbitrary-log modulus-averaged discrepancy bounds for unbalanced **multiplicative convolutions** `alpha_m beta_n` with `mn ≡ a (mod r)`.

Their averaging source is the AP modulus, with an absolute value for each modulus. This does not preserve the signed cross-`q` selector structure of Route118/126 and, more fundamentally, the geometry is `mn`, not `qm+p=N`.

### 5. 2026 higher-uniformity results — exceptional interval/shift sets

Matomäki–Radziwiłł–Shao–Tao–Teräväinen, Theorem 1.3 (primary arXiv PDF p.8), proves short-interval Gowers uniformity outside an exceptional set of interval starts of measure `O_{A,eps}(X(log X)^(-A))`. Theorem 1.5 (p.9) obtains Hardy–Littlewood correlations for a proportion `1-o(1)` of shifts.

These are strong current results, but the exception set can contain the one prescribed fixed Goldbach target. They do not supply the required every-fixed-`N` quantifier.

## Fixed-N audit

### Exact reflected geometry

The target pair of affine forms is

\[
L_1(m)=m,\qquad L_2(m)=N-qm.
\]

Its homogeneous slope ratio is `-q`. Under every nondegenerate affine reparameterization of the one live variable, both slopes are multiplied by the same scalar, so this ratio remains `-q`.

By contrast, shifted-prime theorems such as Lichtman's treat common positive-shift pairs whose slope ratio is `+1`.

Therefore:

\[
\boxed{(m,N-qm)\text{ cannot be affinely reparameterized into }(n+h,n+a)\text{ for }q>0.}
\]

This prevents using a positive-shift theorem merely by renaming variables.

### Prime-AP rewrite

The sum can be rewritten exactly as

\[
\boxed{
S_q(N)=
\sum_{n<N\atop n\equiv N\pmod q}
\Lambda(n)\mu\!\left(\frac{N-n}{q}\right).
}
\]

Thus prime-AP distribution controls the residue support of `Lambda(n)`, but the coefficient of each prime is the live arithmetic quantity `mu((N-n)/q)`. The audited prime-AP theorems do not permit insertion of this quotient weight.

### Opening `Lambda`

Using `Lambda=mu*log`,

\[
\boxed{
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\]

This returns the fixed-target two-sign obstruction already isolated by Routes117/118/121/126. Hence “open the prime and apply a one-sign AP theorem” is not a reduction; it reconstructs the hard core.

### Finite-complexity obstruction

Tao–Teräväinen, Theorem 1.6 (primary PDF p.5), assumes that no two homogeneous coefficient vectors in the affine system are linearly dependent. For the one-variable pair `(m,N-qm)`, the vectors are `1` and `-q`, hence linearly dependent for every `q`.

So the target is excluded **exactly** from that finite-Cauchy–Schwarz-complexity theorem. This failure occurs already at fixed `q=1`; the additional fact that Route118 permits growing subpower `q` is not the primary obstruction.

## Quantitative ledger

Let `L=log N`.

### Parent target

For fixed small `q`, the raw number of `m` terms is `X_q≈N/q`. The crude pointwise bound is

\[
|S_q(N)|\ll X_qL.
\]

A standalone localized parent theorem would need at least

\[
S_q(N)=o(N/L)
\]
at `q=1`.

### Lichtman mixed theorem misses the required scale

Specializing Lichtman Theorem 1.3 to one Möbius and one von Mangoldt factor gives an average-shift bound of size

\[
\frac{XH}{\min\{\psi(X),(\log X)^{1/3-\delta}\}}.
\]

Even in its strongest displayed regime, the average permitted size of one weighted correlation is

\[
X(\log X)^{-1/3+\delta},
\]
which is larger than `X/log X` by

\[
(\log X)^{2/3+\delta}.
\]

Thus it fails the parent logarithmic target **even if** one temporarily ignores the averaging and orientation mismatches.

### Arbitrary-log theorems have the wrong interface

The following audited inputs do have arbitrary-log savings:

- Murty–Vatwani/Siebert–Wolke Proposition 3: single Möbius AP sum, all residues, square-root modulus range;
- Fouvry–Radziwiłł Corollary 1.1: unbalanced multiplicative convolution averaged over reduced AP moduli;
- Wright 2026 Corollary 2.2: improved version of the same product-convolution architecture;
- Lichtman 2023 Theorem 1.7: prime AP distribution with triply well-factorable modulus weights, level up to `66/107≈0.617` in the small-residue regime and about `153/256≈0.597` with the stated large-residue uniformity.

None carries both `mu(m)` and `Lambda(N-qm)` in the fixed additive equation.

### Conditional theorem that would be strong enough

Carella Theorem 4.1 (PDF p.27) states, for fixed positive shift,

\[
\sum_{n\le x}\Lambda(n)\mu(n+a)
=O(x(\log x)^{-c})
\]
with arbitrary `c>1`. Numerically this is more than strong enough for an `x/log x` target. But it is derived from Theorem 1.1, which explicitly assumes Hypothesis 2.1 (PDF p.6), an unproved BV-type conjecture for Möbius on shifted primes. It is therefore not an unconditional source, and it still has the wrong positive-slope geometry.

## Primary-source ledger

| Primary result | Page | Averaging variable | Fixed target? | `q/b` range | Residue condition | Weight class | Saving | Status for G318 |
|---|---:|---|---|---|---|---|---|---|
| Lichtman 2022 Thm 1.1 | PDF p.1 | shift `h` | No | slope `+1` only | n/a | `mu(p+h)` | avg `log^{-1/3+delta}` | wrong quantifier/orientation |
| Lichtman 2022 Thm 1.3 | PDF p.2 | Möbius shifts `h_j` | No | fixed common slope | n/a | mixed `mu` and `Lambda` | one-`mu`: `log^{-1/3+delta}` | closest genuine near miss; too weak and averaged |
| Murty–Vatwani 2017 shifted-Möbius EH (1.4) | PDF p.4 | AP modulus | fixed `h`, but conjectural | `r<=x^theta` conjecturally | `(a,r)=1` | `Lambda(n)mu(n+h)` | arbitrary log conjecturally | parity-barrier conjecture |
| Murty–Vatwani 2018 Prop.3 | PDF p.5 / journal p.115 | AP modulus | endpoint-uniform | `r<=sqrt(x)/log^B` | **all residues** | single `mu` | arbitrary log | already used Type-I deletion only |
| Carella 2022 Thm 1.1 / 4.1 | PDF pp.4,27 | none in conclusion | fixed positive shift | no dilation | Hyp.2.1 has AP family | `mu(p+a)` / `Lambda(n)mu(n+a)` | arbitrary log | **conditional on Hyp.2.1** |
| Fouvry–Radziwiłł Cor.1.1 | PDF p.3 | AP modulus | fixed residue, not fixed additive target | explicit unbalanced ranges; up to `53/105` in listed regimes | `(a,r)=1` | multiplicative convolution | arbitrary log | wrong geometry; absolute modulus average |
| Wright 2026 Cor.2.2 / Thm 2.3 | PDF pp.4–5 | AP modulus | same | improved `N` ranges / up to `45/89` regimes | `(a,r)=1` | multiplicative convolution | arbitrary log | wrong geometry; absolute modulus average |
| Lichtman 2023 Thm 1.7 | PDF p.4 | signed factorable moduli | fixed/growing residue | level about `0.617` / `0.597` as stated | `(a,r)=1` | prime AP discrepancy | arbitrary log | cannot absorb reflected Möbius quotient |
| Tao–Teräväinen 2025 Thm 1.4 | PDF p.4 | global box norm | global, not fixed coefficient | fixed complexity | n/a | individual `mu`,`Lambda` Gowers norms | `(log log)^{-c}` | not pointwise convolution coefficient |
| Tao–Teräväinen 2025 Thm 1.6 | PDF p.5 | box variables | global pattern | coefficients bounded by fixed `L` | local factors | finite-complexity prime linear forms | `(log log)^{-c}` | **excludes `(1,-q)` as dependent** |
| MRSTT 2026 Thm 1.3 | PDF p.8 | exceptional interval-start family | No | no live slope theorem | n/a | short-interval Gowers | exceptional set `O(X log^{-A}X)` | prescribed target may be exceptional |

Primary-source SHA-256 values and full theorem excerpts are recorded in `TRACE.md`.

## Reusable statement

### G318-A — fixed-reflection source-interface certificate

Let `q>=1`, and let

\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]

The following are exact theorem-interface facts:

1. **Affine orientation is invariant.** The slope ratio of `(m,N-qm)` is `-q`; no one-variable affine change turns it into a common-shift positive-slope pair.
2. **Finite-complexity linear-form theorems do not contain it.** The homogeneous vectors `1` and `-q` are linearly dependent, violating Tao–Teräväinen Theorem 1.6's explicit hypothesis.
3. **Prime AP distribution does not remove the second sign.** Rewriting in the prime variable leaves `mu((N-p)/q)` attached to each prime.
4. **Opening `Lambda` restores the fixed-target two-Möbius core.** It yields `dk+qm=N` with weights `mu(d)mu(m)log k`.
5. **The direct shifted-prime mixed theorem is averaged in the wrong variable.** Lichtman Theorem 1.3 averages the Möbius shift and in the one-Möbius case saves only `log^{1/3-delta}`.
6. **The apparent direct arbitrary-log pointwise theorem is conditional.** Carella's result assumes Hypothesis 2.1.

Consequently, none of the audited unconditional primary sources proves

\[
S_q(N)=o(N/\log N)
\]
for every sufficiently large fixed even `N`, even for `q=1`.

This is a **negative theorem-interface certificate**, not a proof that no future argument can estimate `S_q(N)` and not a lower bound for the sum.

### Recommended theorem target after the audit

The audit strengthens Route126's design rule: the next viable theorem should **not** be advertised as an ordinary pointwise shifted-prime estimate, a localization-uniform `q` family, or a positive modulus-average dispersion theorem. The genuinely weaker project target remains a specially coupled, nonlocal signed selector aggregate that preserves the fixed target and cross-fibre signs.

## Goldbach

**OPEN.** No audited theorem closes the reflected prime–Möbius face or the full Goldbach conjecture.
