# Parent Route 062 — general small-prime dilation identity and subpower hyperbola boundary

Date: 2026-08-29

Status: **proved exact divisor identity; independently hostile-audited by G108 with boundary support improvement.** G108 confirms the formulas for a selected **prime** divisor `p<=alpha`, proves the subpower low-`k` boundary physical packet is `N^{1/2+o(1)}`, and confirms the whole-block Route011 wedge after a top-block correction. Analytic interior/centering closure remains open. Goldbach remains open.

## 1. Exact setup

Let `m` be squarefree composite and write

\[
m=pr,
\qquad p\mid m,\quad p\text{ prime},
\qquad p\le\alpha,
\qquad (p,r)=1,
\qquad r>1.
\]

Define the physical high-divisor logarithmic coefficient

\[
H_\alpha(m)
:=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d.
\]

No assumption is made that `p` is the unique small prime factor.

## 2. Pair the Boolean divisor lattice across p

Every divisor of `m` is uniquely either `e` or `pe` with `e|r`. Hence

\[
H_\alpha(pr)
=-\sum_{\substack{e\mid r\\e>\alpha}}\mu(e)\log e
-\sum_{\substack{e\mid r\\pe>\alpha}}\mu(pe)\log(pe).
\]

Since `mu(pe)=-mu(e)`, the second sum is

\[
\sum_{\substack{e\mid r\\e>\alpha/p}}
\mu(e)(\log p+\log e).
\]

Subtracting the two logarithmic tails gives the exact identity

\[
\boxed{
H_\alpha(pr)
=(\log p)
\sum_{\substack{e\mid r\\e>\alpha/p}}\mu(e)
+
\sum_{\substack{e\mid r\\\alpha/p<e\le\alpha}}
\mu(e)\log e.
}
\tag{2.1}
\]

Because `r>1`, `sum_{e|r}mu(e)=0`, so equivalently

\[
\boxed{
H_\alpha(pr)
=-(\log p)
\sum_{\substack{e\mid r\\e\le\alpha/p}}\mu(e)
+
\sum_{\substack{e\mid r\\\alpha/p<e\le\alpha}}
\mu(e)\log e.
}
\tag{2.2}
\]

This is a finite exact identity. It is the general form of Route060's unique-small-prime pairing.

## 3. What the identity localizes

The original high coefficient is a sum of terms `mu(d)log d` with `d` potentially as large as `N`; an individual derivative is `Theta(log N)`.

After (2.1), every explicit logarithm is bounded by

\[
\log p\le\log\alpha,
\qquad
\log e\le\log\alpha.
\]

Thus the large logarithmic derivative has been replaced by:

1. a truncated Möbius divisor sum at level `alpha/p`, multiplied by `log p`;
2. a boundary Möbius-log sum over the short multiplicative interval
   \[
   \alpha/p<e\le\alpha.
   \]

The parity difficulty has not disappeared; it has been pushed into **subpower divisor truncations**.

A crude pointwise corollary is

\[
|H_\alpha(m)|
\le 2\tau(r)\log\alpha,
\tag{3.1}
\]

which is not by itself summable sharply enough for Goldbach, but confirms that no explicit `log N` derivative remains after choosing one small prime.

## 4. Checks against special cases

### Rough remainder

If `P^-(r)>alpha`, then every nontrivial divisor of `r` exceeds `alpha`; (2.1) gives

\[
H_\alpha(pr)
=(\log p)\sum_{e|r,e>1}\mu(e)
=-\log p,
\]

recovering Route060.

### Two small primes

If `r=q s` with `q<=alpha` and the remaining `s` rough, the boundary term in (2.1) explicitly records whether `q`, `pq`, or other small-core divisors cross `alpha`. Thus the unique-small-prime formula must not be applied blindly once a second small factor is present.

### Rough composite with no small p

Route059's case `P^-(m)>alpha` is outside the assumption `p<=alpha`; there `H_alpha(m)=0` directly.

## 5. Subpower choice

If the candidate Route061 zero-free extension survives and one may take

\[
\alpha=\exp((\log\log N)^3),
\]

then (2.1) has only

\[
O((\log\log N)^3)
\]

explicit logarithmic coefficients. Relative to the old root-hyperbola derivative `Theta(log N)`, this is an almost-full-logarithm gain.

The remaining objects are divisors `e<=alpha=N^{o(1)}`. This makes several analytic mechanisms plausible but not automatic:

- ordinary BV for AP moduli built only from `e` and polylog square factors;
- divisor switching in the boundary range;
- a recursive least-prime/Buchstab decomposition;
- packet estimates that preserve the p-dilation sign before Cauchy.

## 6. Moving-modulus interpretation

For a paired divisor `e`/`pe`, write `r=eh`. The two Route006 complementary moduli are

\[
ph\quad\text{and}\quad h.
\]

When both divisors are high, their physical coefficient collapses to `mu(e)log p`. The second sum in (2.1) consists precisely of **boundary pairs** for which

\[
e\le\alpha<pe,
\]

so the `e` orientation is not high but the `pe` orientation is.

For such a boundary term the high divisor satisfies

\[
\alpha<pe\le p\alpha\le\alpha^2.
\tag{6.1}
\]

Under a subpower hyperbola, every boundary high divisor is itself `N^{o(1)}`. If its complementary modulus is below the Route011 root wedge, then the total complement satisfies

\[
m=dk
\ll \alpha^2\sqrt N(\log N)^R
=N^{1/2+o(1)}.
\tag{6.2}
\]

Thus boundary terms admit a natural dichotomy:

- `k` above the root/polylog threshold: potentially Route011-BV controlled at the **unfiltered block** level;
- `k` below it: the total complement is at most `N^{1/2+o(1)}`, suggesting power-negligible treatment after restoring all weights.

G108 upgrades this support reduction. With `K_BV=sqrt(N)(log N)^R`, every boundary incidence has either `k>=K_BV`, in which case it is already contained in a legal **whole unfiltered** Route011 block, or `m<alpha^2 K_BV=N^{1/2+o(1)}`. Restoring all divisor/logarithmic multiplicities still gives total low-`k` boundary **physical** mass `N^{1/2+o(1)}=O_A(N/log^A N)` for every fixed `A`. This does not license a factor-restricted centered Route011 invocation; the original whole mean must be preserved.

## 6A. G108 multiplicity correction

For each selected small prime `p|m`, (2.1) equals the same complete `H_alpha(m)`. If `m` has `s_alpha(m)` prime divisors at most `alpha`, summing the complete identity with unit weight over all such `p` gives `s_alpha(m)H_alpha(m)`. A global packetization must therefore choose `p` canonically (for example `p=P^-(m)`) or use a partition of unity. Boundary divisors can likewise admit several small-prime representations.

G108 also checks the subpower Route011 top blocks where `alpha<D<2alpha`: the correct `U_N,V_N` formula plus G106-style zero-free estimates at `R>=alpha` handles them, so the whole-block high-`k` wedge remains valid.

## 7. Circularity and centering warnings

Equation (2.2) is still an exact rewriting of the high divisor coefficient. Summing all low-divisor boundary terms back together can reconstruct `-W_low` and hence the original Goldbach identity. Therefore:

- no contradiction follows from the mere smallness of each displayed logarithm;
- truncated Möbius sums cannot be replaced by their complete value without checking the cutoff;
- physical p-dilation cancellation does not imply the corresponding centered means cancel;
- any use of Route011 on boundary terms must respect its unfiltered dyadic-block hypothesis.

## 8. New theorem target

The sharpened analytic target after Routes061–062 is:

> Bound the complete Route006 centered packet after grouping physical high divisors by one small complement prime `p<=alpha` and applying (2.1), while retaining the whole relevant mean blocks. Exploit that the remaining explicit logarithms and boundary divisors are only subpower-sized. A successful theorem must control the truncated divisor-Möbius sums rather than completing them into the tautological low side.

## 9. Classification

- identity (2.1)/(2.2): **proved exact**;
- unique-small-prime Route060 as a special case: **verified algebraically**;
- every explicit derivative becomes at most `log alpha`: **proved**;
- boundary high divisors satisfy `d<=alpha^2`: **proved**;
- boundary terms below root k have total complement `<=sqrtN alpha^2 polylog`: **proved support bound**;
- subpower low-`k` boundary **physical packet** is `N^{1/2+o(1)}` and arbitrary-log negligible: **proved by G108**;
- factor-restricted centered boundary is automatically negligible: **not implied**; keep the original whole mean;
- truncated Möbius divisor sums are small by algebra alone: **false / parity-sensitive**;
- subpower-alpha analytic advantage: **conditional on Route061 audit**;
- Goldbach conjecture: **open**.

## Bottom line

Once a small prime factor of the complement is exposed, the high-divisor logarithmic derivative admits an exact discrete-difference identity. The price of crossing the small prime `p` is only `log p`, and all failures of the pairing are forced into a divisor boundary at `e<=alpha`. With a subpower hyperbola this moves every explicit large derivative into `N^{o(1)}` data. The outstanding problem is no longer coefficient size; it is controlling the resulting truncated Möbius boundary packet without collapsing it back into the original parity identity.