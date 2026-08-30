# Parent route 003 — fixed-reflection correlation as a weaker-looking Goldbach target

Date: 2026-08-28

Status: **[proved_lemma] exact sufficient reduction; [open] arithmetic estimate**. This is not a proof of Goldbach.

## 1. Motivation

The first Fourier/Cramér route used the crude coefficient estimate

\[
|(f*g)(N)|\le \|\widehat f\|_\infty\,\|\widehat g\|_1,
\]

which suggested a very strong square-root-scale uniform Fourier approximation. That condition is sufficient but far from obviously necessary.

At a fixed target `N`, the same error is a single **reflected physical-space correlation**. This yields a more economical target.

## 2. Exact identity at one target

Let `r=r_N` be any real comparison/model weight supported on `1<=n<=N-1`. Put

\[
f(n)=\Lambda(n)-r(n),\qquad g(n)=\Lambda(n)+r(n).
\]

Then for every fixed `N`,

\[
\boxed{
(\Lambda*\Lambda)(N)-(r*r)(N)
=\sum_{1\le n<N} f(n)g(N-n).
}
\tag{C1}
\]

**[proved_lemma]** This is just the difference-of-squares identity under convolution:

\[
(\Lambda-r)*(\Lambda+r)=\Lambda*\Lambda-r*r.
\]

Define the reflection operator

\[
(R_Ng)(n)=g(N-n).
\]

Then the error is the inner product

\[
E_N=\langle f,R_Ng\rangle.
\]

Since reflection preserves the `l^2` norm,

\[
|E_N|\le\|f\|_2\|g\|_2.
\tag{C2}
\]

No average over targets has been introduced.

## 3. Natural norm scale

For von Mangoldt on `[1,N]`,

\[
\sum_{n\le N}\Lambda(n)^2\asymp N\log N
\]

by the prime number theorem (the higher-prime-power contribution is lower order). Suppose the model satisfies the deliberately weak second-moment condition

\[
\sum_{n<N} r(n)^2\le C_r N\log N.
\tag{C3}
\]

Then by the triangle inequality in `l^2`, there is a constant `C=C_r` with

\[
\|f\|_2\|g\|_2\le C N\log N.
\tag{C4}
\]

Thus plain Cauchy misses an `O(N)` main term by only a logarithmic factor.

This observation is useful because the required new estimate can be stated as a small **correlation coefficient**, not as a square-root Fourier approximation.

## 4. A uniform correlation-coefficient criterion

Define

\[
\rho_N(r)=
\frac{|\langle \Lambda-r,R_N(\Lambda+r)\rangle|}
{\|\Lambda-r\|_2\,\|\Lambda+r\|_2},
\]

with `rho_N=0` if the denominator vanishes.

Assume also a positive model baseline

\[
(r*r)(N)\ge c_0 N
\tag{C5}
\]

for all sufficiently large even `N`, with fixed `c_0>0` (or more generally `c_0` replaced by a known positive local factor uniformly bounded below).

### Proposition

**[proved_lemma]** Under (C3) and (C5), there exists a constant `c_1=c_1(c_0,C_r)>0` such that the pointwise estimate

\[
\rho_N(r)\le \frac{c_1}{\log N}
\tag{C6}
\]

for every sufficiently large even `N`, with `c_1` chosen strictly small enough, implies

\[
(\Lambda*\Lambda)(N)\ge \frac{c_0}{2}N.
\tag{C7}
\]

In particular an estimate

\[
\boxed{\rho_N(r)=o(1/\log N)}
\quad\text{uniformly for even }N
\tag{C8}
\]

is more than sufficient.

### Proof

By (C1), (C4), and the definition of `rho_N`,

\[
|E_N|\le C\rho_N(r)N\log N.
\]

Choose `c_1<c_0/(2C)`. Then (C6) gives `|E_N|<c_0N/2`. Combining with (C5) yields (C7). QED.

## 5. Removing prime powers

A positive von-Mangoldt convolution could in principle be supported by prime powers. This does not obstruct the criterion above because (C7) is linear-size.

Let

\[
Q=\{p^k\le N:k\ge2\}.
\]

There are `O(N^(1/2))` such integers. The total weighted contribution to

\[
\sum_{a+b=N}\Lambda(a)\Lambda(b)
\]

from pairs with at least one member in `Q` is bounded crudely by

\[
O(N^{1/2}(\log N)^2).
\]

Indeed there are `O(sqrt N)` choices for the prime-power member and each product of von-Mangoldt weights is at most `(log N)^2`; double counting is harmless.

Therefore **[proved_lemma]** any lower bound `Lambda*Lambda(N) >= cN` with fixed `c>0` implies, for sufficiently large `N`, the existence of a representation `N=p+q` by two genuine primes.

Finite smaller `N` would remain a separate verification task.

## 6. Fourier form: exactly the phase-sensitive bilinear object

By Fourier inversion, the same error is

\[
E_N=
\int_0^1
\widehat{(\Lambda-r)}(\alpha)
\widehat{(\Lambda+r)}(\alpha)
 e(-N\alpha)\,d\alpha.
\tag{C9}
\]

The key point is that (C8) asks for cancellation in this **specific oscillatory product**. It does not ask for either factor to be small in an impossible global norm.

This independently matches G09's result. G09 proves that the naive attempt to cross the restriction endpoint `p=2` for an individual sparse prime weight is impossible at the needed scale by Parseval. It then formulates `BR2`, a target-uniform phase-sensitive bilinear minor-spectrum estimate. Equation (C9) is the parent route's physical-space form of the same missing input.

Thus two independent analyses converge on:

\[
\boxed{
\text{control the pair }(\Lambda-r,\Lambda+r)\text{ at the fixed reflection }n\mapsto N-n,
\text{ rather than either factor separately.}
}
\]

## 7. What is gained over the crude Fourier-sup criterion?

The earlier sufficient condition was roughly

\[
\|\widehat{\Lambda-r}\|_\infty
=o(\sqrt{N/\log N}).
\]

The present condition asks only for a `1/log N`-scale saving relative to the generic Cauchy bound for **one arithmetic pairing**.

These conditions are not logically comparable without extra hypotheses. In particular, (C8) may still encode essentially the hard binary Goldbach cancellation. The gain is conceptual and technical targeting:

- it shows square-root Fourier uniformity is not intrinsically required;
- it exposes the exact target-specific bilinear quantity that a dispersion/Vaughan/Heath-Brown argument should attack;
- it preserves the reflection phase instead of discarding it with global absolute values;
- it explains why G09's pair-specific `BR2` is the natural transference upgrade.

## 8. Relation to current child routes

### G09 — transference

G09's completed derivation shows:

- ternary transference has exponent room `2<q<3`;
- binary pointwise transference would naively need `q<2`;
- sparse normalized prime weights force large sub-2 Fourier norms, so that repair is impossible;
- an almost-all binary theorem recovers room by averaging against an exceptional-set indicator;
- therefore a pointwise theorem needs extra pair-specific cancellation such as BR2.

This is fully consistent with (C8)–(C9).

### G10/G11 — dispersion and divisor identities

The natural next analytic question is whether Vaughan/Heath-Brown decomposition of one or both factors can prove

\[
\langle \Lambda-r,R_N(\Lambda+r)\rangle
=o(N)
\]

(or merely `<c_0N`) uniformly in `N`, by averaging over the **internal divisor variables** rather than over the external target `N`.

That is more precise than asking generically whether Type I/II estimates “prove Goldbach”. G11 is currently deriving the fixed-`N` decomposition; G10 has a durable checkpoint for a dispersion/large-sieve attack.

## 9. Adversarial checks

- **No hidden target averaging.** The hypothesis is explicitly pointwise for every fixed even `N`.
- **Sign.** The correlation is bounded in absolute value, so no favorable unproved sign is assumed.
- **Parity.** The criterion does not claim to solve sieve parity; it replaces the missing parity/prime information by an arithmetic fixed-reflection cancellation hypothesis. Proving that hypothesis is the open problem.
- **Model dependence.** A useful `r` must simultaneously have a positive pointwise convolution baseline (C5), controlled second moment (C3), and a tractable correlation with primes. None is silently assumed from the word “Cramér”.
- **Prime powers.** Removed quantitatively in Section 5.
- **Uniformity.** `c_0`, second-moment constants, and the `1/log N` correlation saving must be uniform in all sufficiently large even targets.
- **Finite exceptions.** A sufficiently-large theorem still needs rigorous finite verification below its effective threshold. No finite computation is used here as an infinite proof.
- **Lean.** No local Lean compilation was run.

## 10. Research decision

**[open]** Promote the following as a concrete second-round target:

> Find a nonnegative arithmetic model `r_N` with `(r*r)(N) >= cN` and second moment `O(N log N)`, and prove a target-uniform fixed-reflection correlation saving
> \[
> |\langle \Lambda-r,R_N(\Lambda+r)\rangle|
> \le (c-\eta)N
> \]
> for some fixed `eta>0`, or more structurally the normalized bound `rho_N=O(1/log N)` with a sufficiently small constant.

A full `o(1/log N)` normalized correlation is sufficient but stronger than necessary.

The key question for G10/G11 is now sharply stated: **can internal-variable dispersion yield this logarithmic saving without averaging over the target `N`?**
