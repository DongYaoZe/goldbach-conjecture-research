# G286 RESULT — hardness certificate for prime–Möbius pointwise lemmas

## Verdict

**Negative certificate, with two exact reusable transfer lemmas.**

The strongest exact implication found is not that the isolated `q=1` Route118 slice is literally Goldbach. Rather:

1. the **full dilation family**
   \[
   S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm)
   \]
   reconstructs the weighted binary Goldbach convolution exactly through
   \[
   \boxed{
   \sum_{q<N}(\log q)S_q(N)
   =\sum_{a+b=N}\Lambda(a)\Lambda(b).
   }
   \tag{286.1}
   \]
   Hence an all-`q` pointwise asymptotic at the natural `N/q` scale, with summable errors and a positive reconstructed main term, is literally Goldbach-strength.

2. the **isolated `q=1` atom** instead expands as
   \[
   \boxed{
   S_1(N)=\sum_{dk+m=N}\mu(d)\mu(m)\log k,
   }
   \tag{286.2}
   \]
   and ordinary `k` localization forces fixed-target affine two-Möbius correlations. For fixed `k=2`, `N=2M`,
   \[
   \boxed{
   \sum_d\mu(d)\mu(2M-2d)
   =-\sum_{M-d\text{ odd}}\mu(d)\mu(M-d),
   }
   \tag{286.3}
   \]
   on the same chosen `d` range. This is an exact parity-restricted reflected two-Möbius problem of generalized-Chowla strength, but it is **not** the standard fixed-shift Chowla sum.

The main blacklist conclusion is therefore: do not promote a theorem from the single signed Route118 selector aggregate to a pointwise/localization-uniform family unless one is deliberately assuming a Goldbach- or generalized-Chowla-strength statement.

## Averaging source

**None.** All proved implications here are pointwise at a fixed integer target `N` and use only finite coefficient rearrangements.

- In (286.1), the variable `q` is not averaged analytically; it is summed exactly because `Lambda=mu*log` coefficientwise.
- In (286.2)–(286.3), `N` remains fixed throughout.
- No target average, shift average, modulus average, or almost-all-`N` theorem is imported.

This is precisely why the certificate is relevant to the parent obstruction: fixing `N` is never relaxed.

## Fixed-N audit

### Full `S_q` family

At fixed `N`,
\[
\begin{aligned}
\sum_{q<N}(\log q)S_q(N)
&=\sum_{q,m:\,qm<N}\mu(m)(\log q)\Lambda(N-qm)\\
&=\sum_{b<N}\Lambda(N-b)\sum_{qm=b}\mu(m)\log q\\
&=\sum_{b<N}\Lambda(N-b)\Lambda(b).
\end{aligned}
\]
Thus the weighted Goldbach correlation is recovered **without any averaging in `N`**.

If the right side is bounded below by `cN/(log N)^C`, then proper-prime-power pairs cannot account for it. Indeed the number of proper prime powers below `N` is
\[
O(\sqrt N\log N),
\]
and every ordered weighted pair contributes at most `(log N)^2`, so the total contamination is
\[
\boxed{O(\sqrt N(\log N)^3).}
\tag{286.4}
\]
Hence a lower bound `\gg N/(\log N)^C` forces an actual prime+prime representation for all sufficiently large even `N`.

### Isolated `q=1`

The exact Goldbach reconstruction (286.1) gives coefficient `log 1=0` to `S_1`. Therefore **a bare estimate for `S_1(N)` alone does not imply Goldbach through this identity**. Calling it “equivalent to Goldbach” would be an overclaim.

Its hardness is instead the fixed-target affine two-sign structure in (286.2), coinciding with the Route111/117 core after the parent collar deletion.

### Fixed `k`

For a localizer selecting a fixed `k>=2`, define
\[
C_k(N;I)=\sum_{d\in I}\mu(d)\mu(N-kd).
\]
A theorem for the `q=1` residual that is stable under such `k` localization must control `(log k)C_k(N;I)` pointwise.

For Route121's hard interval, `I` has length `\asymp N` for fixed `k`; absolute values or Cauchy only give `O(N)`, whereas the localized parent target is `o(N/log N)`. The required cancellation is therefore genuine and cannot be recovered after discarding the two Möbius signs.

A further exact warning: if a proposed affine theorem is strengthened to
\[
\sum_{n\le X}\mu(n)\mu(H-kn)=o(X)
\]
uniformly for every fixed nonzero signed slope `k` **and** allows the intercept `H` to remain fixed as `X\to\infty`, then taking `k=-1,H=h` gives exactly
\[
\sum_{n\le X}\mu(n)\mu(n+h)=o(X),
\]
the binary fixed-shift Chowla statement. If the theorem instead requires `H\asymp X`, that specialization is illegal and only a generalized-Chowla-strength analogy may be claimed.

## Quantitative ledger

Let `L=log N`.

### Prime–Möbius family

- raw length of `S_q(N)`: `X_q\asymp N/q`;
- natural pointwise divisor-scale error template:
  \[
  |E_q(N)|\ll_A \frac{N}{qL^A};
  \]
- weighted accumulation in the exact Goldbach reconstruction:
  \[
  \sum_{q<N}(\log q)|E_q(N)|
  \ll_A \frac{N}{L^A}\sum_{q<N}\frac{\log q}{q}
  =O_A(NL^{2-A});
  \]
- therefore an arbitrary-log all-`q` asymptotic is summable with two logarithms of loss;
- any reconstructed positive main term `\gg N/L^C`, with `A>C+3`, dominates both the error and the proper-prime-power contamination (286.4), hence yields binary Goldbach for sufficiently large even `N`.

A zero-main bound of this shape cannot be asserted for all `q<N` even formally: when `q>N/2`, only `m=1` occurs, and
\[
S_q(N)=\Lambda(N-q).
\]
Taking `q=N-2` gives the exact counterexample
\[
\boxed{S_{N-2}(N)=\log2,}
\]
whereas `N/(qL^A)=O(L^{-A})`.

### Route118 selector family

Route118 supplies
\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\]
with only `q=1` and `R<q<=Q_A` relevant after exact low-`q` annihilation and the proven high-`q` tail.

Thus the stronger pointwise hypothesis
\[
|S_q(N)|\ll_A N/(qL^A)
\]
on every surviving selector `q` would imply
\[
\sum_{q\le Q_A}|c_R(q)S_q(N)|
\ll_A NL^{-A}(\log R)^2
=o(N/L)
\]
for a spare logarithm. This closes the Route118 reflected selector face, but is stronger than the single signed aggregate actually required.

### Fixed-k slice

For fixed `k>=2`, the hard Route121 interval has length `Theta(N)`.

- termwise absolute values: `O(N)`;
- Cauchy: `O(N)`;
- required localized scale inherited from the parent: `o(N/L)`.

So absolute values/Cauchy lose at least the necessary logarithmic saving and destroy the relevant cancellation.

## Primary-source ledger

**No external theorem is used in the proved statements of G286.** Consequently there is no imported theorem number/page/uniformity hypothesis to certify here.

The child independently inspected the project protocol/task and parent Routes111, 116, 117, 118, 120, 121, 122. External results mentioned inside those parent routes—maximal Möbius Bombieri–Vinogradov and the 2023/2026 polynomial-Möbius theorems—are **not invoked** in this RESULT.

Source hashes and the complete derivations are preserved in `TRACE.md`.

## Reusable statement

### G286-A — Goldbach transfer for the prime–Möbius dilation family

For every integer `N>=3`, define
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]
Then
\[
\boxed{
\sum_{q<N}(\log q)S_q(N)
=(\Lambda\oplus\Lambda)(N).
}
\]
Consequently, if for all `q<N`
\[
S_q(N)=M_q(N)+O_A\!\left(\frac{N}{q(\log N)^A}\right)
\]
uniformly, and for some fixed `c,C>0`
\[
\sum_{q<N}(\log q)M_q(N)\ge c\frac{N}{(\log N)^C},
\]
then choosing `A>C+3` proves binary Goldbach for all sufficiently large even `N`.

This is an **exact implication**. It certifies that a sufficiently uniform pointwise theorem for the whole family `S_q` is not a routine strengthening of Route118; it contains weighted Goldbach.

### G286-B — Localizer/Chowla no-free-lunch

Because Route121 has
\[
\operatorname{supp}c_R\subset\{1\}\cup(R,\infty),
\]
any theorem for the selector aggregate that is uniform under ordinary `q` localizers capable of separating `q=1` contains a standalone `q=1` theorem. If it is additionally uniform under `k` localizers after expanding `Lambda=mu*log`, it contains every fixed-`k` affine correlation
\[
\sum_d\mu(d)\mu(N-kd)
\]
on the corresponding hard interval.

For positive `k` and growing intercept `N`, this is a generalized-Chowla-strength fixed-target statement, not literally standard Chowla. If the claimed interface is further sign-uniform and permits fixed intercepts, standard binary Chowla is an exact special case at `k=-1`.

### Reusable blacklist

1. **All-q zero-main arbitrary-log bound:** false already at `q=N-2`.
2. **All-q divisor-scale asymptotic advertised as routine BV:** with summable main terms it evaluates weighted Goldbach exactly; a positive reconstructed main term proves Goldbach.
3. **Pointwise bounds for every surviving Route118 q:** sufficient but stronger than the needed signed selector aggregate and force the hard `q=1` atom separately.
4. **Uniform smooth/dyadic q-localization of the selector theorem:** the support gap isolates `q=1`; this is not a harmless robustness property.
5. **Uniform k-localization of q=1:** forces fixed-target affine two-Möbius estimates, including the exact parity-restricted `k=2` slice.
6. **Calling the positive-k slice “standard Chowla”:** inaccurate unless the theorem's slope/intercept uniformity legally includes `k=-1` with fixed intercept.
7. **Early Cauchy/termwise absolute values:** leave `O(N)` on a length-`Theta(N)` slice and cannot meet `o(N/log N)`.

## Goldbach

**OPEN.** G286 proves hardness/no-go interfaces only; it does not close Route118/117 or the binary Goldbach conjecture.
