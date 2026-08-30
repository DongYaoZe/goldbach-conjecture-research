# Parent Route 053 — reciprocal high-divisor pairing turns the canonical P1 derivative into a logarithmic first difference

Date: 2026-08-29

Status: **[exact algebraic progress, independently discovered/audited by G70; analytic closure open]**.

## 1. Exact physical involution

In the Route006 high-divisor physical sum let

\[
m=N-n=kd
\]

be squarefree.  The ordered term with complementary modulus `k` and high divisor `d` has coefficient

\[
\mu(k)\mu(m)\log(k/m)=-\mu(d)\log d.
\]

If also `k>alpha`, the swapped ordered factorization `(d,k)` is itself present in the original high-divisor sum.  Thus on the mutual-high sector

\[
\alpha<k,d<K=N/\alpha
\]

the two *actual Route006 physical terms* have combined coefficient

\[
\boxed{C_{\leftrightarrow}(k,d)=-\mu(d)\log d-\mu(k)\log k.}
\tag{1}
\]

No inequality, auxiliary sieve weight, or conjectural distribution statement is used.

## 2. Canonical ordered residual P1 versus P2

Use the Wu/G54 ordered complement dictionary with

\[
d=p_1p_2,
\]

the two-smallest-prime pair.

### Residual P1

If

\[
k=p_3
\]

is prime, then `mu(d)=+1`, `mu(k)=-1`, and (1) becomes

\[
\boxed{C_{P1}(d,k)=\log(k/d).}
\tag{2}
\]

At the root-adjacent hyperbola

\[
\alpha=\frac{\sqrt N}{(\log N)^L},\qquad K=\sqrt N(\log N)^L,
\]
we have

\[
|\log(k/d)|\le \log(K/\alpha)=2L\log\log N+O(1).
\tag{3}
\]

If `k,d` lie in the same dyadic factor block, then

\[
\boxed{|\log(k/d)|\le\log2.}
\tag{4}
\]

Thus the canonical root `P1` pair loses the full derivative-size `Theta(log N)` coefficient *before Cauchy*.

### Residual P2

If instead `k=p_3p_4` is squarefree semiprime, then both parities are even and

\[
\boxed{C_{P2}(d,k)=-\log(dk)=-\log m.}
\tag{5}
\]

So the first difference is specific to opposite parity.  The four-prime branch retains the full derivative logarithm, consistently with the Wu/G54 `P1` versus `P2` distinction.

## 3. Why this is not the invalid literal Wu transport

Wu Lemma 2.2 is a one-sided lower-bound certificate.  Its canonical `P1` coefficient zero cannot legally be multiplied by Route006's changing-sign `-mu(d)log d` or by a centered discrepancy.  G70 hostilely verified that this literal transport fails at that first step.

Equation (1), by contrast, pairs two terms already present in the exact Route006 physical sum.  It is therefore sign-preserving and legal.

It is best regarded as a Route006-native analogue of the Wu parity distinction, not as a consequence of multiplying Wu's inequality by a new weight.

## 4. Centering and localization

The involution is a statement about the **physical divisor terms**.  The centered mean has no pointwise complementary divisor because its `-1/phi(k)` term exists even when `k` does not divide `m`.

This does not immediately kill the route: in the root band the whole unpartitioned mean is already `O_A(N/log^A N)` by the Route011/Huang--Li zero-free-region argument.  A legal workflow is therefore:

1. remove/evaluate the whole block mean first;
2. reorganize only the physical sum by `(k,d)<->(d,k)`;
3. split the reorganized physical sum into canonical/noncanonical factor sectors.

It is invalid to invent a factor-restricted centered mean and assume the same cancellation.

Similarly, standard dyadic `k` localization preserves (2) internally only when `k` and `d` lie in the same block.  Across different blocks the pairing is recovered only after transposed factor boxes are recombined.  Blockwise absolute values destroy it.

## 5. Where the large logarithm goes in the Omega=3 complement

For

\[
m=p_1p_2p_3,
\]
with `p_1,p_2~N^(1/4)` and `p_3~N^(1/2)` in the critical geometry, pairing `d=p_1p_2` with `d=p_3` gives the mutual-high coefficient

\[
\log\frac{p_3}{p_1p_2}.
\]

The other high divisors have small complementary moduli `1,p_1,p_2`; together their coefficient is `-log p_3`.  Hence the complete fixed-`m` high-divisor coefficient is still

\[
\log\frac{p_3}{p_1p_2}-\log p_3=-\log(p_1p_2),
\]
matching G54 exactly.

Therefore Route053 does **not** erase the derivative globally.  It transports it from the self-reciprocal root pair into low-complement-modulus pieces.  This is analytically useful only if those low-modulus pieces can be controlled more strongly than the original balanced-root pair.

## 6. Immediate analytic target

The next target is now sharper than the generic F4 endpoint:

> Prove that, after the whole root-block mean is removed, the physical Omega=3 complement may be decomposed into
> (i) a mutual-high transpose-paired piece carrying only `log(k/d)=O(loglog N)` (or `O(1)` in self-reciprocal boxes), and
> (ii) low-complement-modulus pieces whose remaining derivative `~log N` is treatable by existing sub-root distribution/switching/upper-sieve estimates,
> with total dangerous negative mass `o(N/log^2 N)` or below the Route010/014 constant budget.

For the canonical Omega=4 physical branch, G57/Route035 already proves absolute `o(N/log^2 N)` once it is isolated.  Thus the critical unresolved part is the low-complement remainder and its noncanonical analogues.

## 7. Classification

- reciprocal physical pairing (1): **exact**;
- canonical `P2 x P1` coefficient `log(k/d)`: **exact**;
- same-block derivative reduction to `O(1)`: **exact**;
- full root-band derivative reduction to `O(loglog N)`: **exact**;
- canonical `P2 x P2` coefficient `-log m`: **exact**;
- literal Wu certificate can be multiplied into Route006: **refuted**;
- centered mean has a pointwise reciprocal involution: **refuted**;
- whole root-block mean can be treated before physical pairing: **available from existing parent route in the fixed-power/root band**;
- the full Omega=3 derivative disappears after pairing: **refuted; it is transferred to low-complement terms**;
- those low-complement terms are already globally proved harmless: **not yet**;
- Goldbach conjecture: **open**.
