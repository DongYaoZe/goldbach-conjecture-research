# G731 RESULT — 2026 literature raid for H4 moving quadratic-discriminant / sparse Liouville covariance

Date: 2026-09-01
Literature cutoff: 2026-08-31
Durable child: `goldbach-g731-260831`

## Verdict

**NEGATIVE LITERATURE CERTIFICATE / SHARPER MISSING-THEOREM INTERFACE.**

G731 directly audited current primary literature against the exact Route362/G708/G729 H4 object. As of 2026-08-31, no unconditional theorem found in the raid literally supplies the required logarithmic or subpower saving at the fixed adversarial H4 scale.

The closest results are genuinely strong in their own quantifiers, but each misses at least one indispensable H4 requirement: fixed adversarial target, growing affine coefficients, sparse `2P` root/shift lattice, weighted Liouville covariance, one-count restoration, and no exceptional physical scale.

No literature theorem is promoted as an H4 closure. No new H4 collar is deleted. **Goldbach remains OPEN.**

---

## 1. Exact literature-facing H4 object

Route362/G708 gives the primitive two-Liouville packet

\[
\boxed{\lambda(M)\lambda(M+c_2s)}
\]

subject to the exact moving perfect-square discriminant

\[
\boxed{(c_2-Ps)^2-4PM=z^2},
\qquad P=akgh.
\tag{1}
\]

This square condition is an exact one-count reparametrization of populated physical tuples, not a rare event imposed on an ambient box.

Let

\[
C_-=c_2-Ps,\qquad C_+=c_2+Ps.
\]

Then the same physical sign is

\[
\boxed{
\lambda(C_--z)\lambda(C_-+z)
\lambda(C_+-z)\lambda(C_++z).
}
\tag{2}
\]

G729 supplies the sharper fixed-target reflection coordinate

\[
R_{2c_2}(x):=\lambda(x)\lambda(2c_2-x).
\]

For the physical root coordinate `x`,

\[
\boxed{
\lambda(M)\lambda(M+c_2s)
=R_{2c_2}(x)R_{2c_2}(x+2Ps).
}
\tag{3}
\]

Along one exact target line, write

\[
B(t)=R_{2c_2}(x_0-2Pt).
\]

Then the sign is

\[
\boxed{B(t)B(t+s).}
\tag{4}
\]

Equivalently,

\[
B(t)B(t+s)=\lambda(Q_{\omega,s}(t)),
\]

with the moving reducible quartic

\[
\boxed{
Q_{\omega,s}(t)=
(x_0-2Pt)(2c_2-x_0+2Pt)
(x_0-2P(t+s))(2c_2-x_0+2P(t+s)).
}
\tag{5}
\]

Thus the issue is not merely ``Liouville at a polynomial''. The polynomial itself moves with the adversarial target and physical H4 state, and it is sampled with the exact physical kernel and sparse lattice.

---

## 2. Closest exact polynomial theorem: Teräväinen — no uniform moving-coefficient interface

Directly inspected primary source:

Joni Teräväinen, *On the Liouville function at polynomial arguments*, arXiv:2010.07924v4 / American Journal of Mathematics 146 (2024).

Its results for polynomials factoring into affine linear factors over `Q` are the closest literal algebraic match to (5). For a **fixed** such polynomial, the source proves non-extremality/sign-distribution statements of positive lower-density type.

However the source explicitly treats the affine coefficients/shifts as fixed and permits constants to depend on them. In its pretentious theorem, the nontrivial constant depends on the fixed polynomial as well.

H4 instead produces a sequence of quartics whose slope/intercepts contain growing `P,c_2,x_0,s`. Without an explicit lower bound for the source constant in terms of coefficient height, one cannot deduce any uniform power of `log N`.

\[
\boxed{
\text{fixed reducible polynomial theorem}
\not\Rightarrow
\text{uniform moving-H4 quartic theorem}.}
\]

**Classification:** literature near-match / **NO ATTACH**.

---

## 3. Strongest current free-shift raid hit: Menon 2026 — sparse lattice costs `P`

Directly inspected primary source:

Siddarth Menon, *Improved bounds for multiplicative functions in almost all short intervals*, arXiv:2607.15574 (2026).

Its averaged Chowla result gives a quantitative logarithmic saving after averaging absolute correlations over a complete shift box. Schematically,

\[
\sum_{1\le h_2,\ldots,h_k\le H}
\left|\sum_{n\le X}\lambda(n)\lambda(n+h_2)\cdots\lambda(n+h_k)\right|
\]

\[
\ll
H^{k-1}X
\left(
\frac{\log\log H}{\log H}
+
\frac{(\log\log X)^2}{\log X}
\right).
\tag{6}
\]

H4 only uses the sparse same-slope shifts

\[
h=2Ps.
\]

For any positive full-shift estimate

\[
\sum_{h\le H}|C(h)|\le HX\varepsilon,
\]
restriction to multiples of `2P` and normalization by the number of surviving shifts yields only

\[
\boxed{
\frac1{\lfloor H/(2P)\rfloor}
\sum_{m\le H/(2P)}|C(2Pm)|
\ll PX\varepsilon.
}
\tag{7}
\]

The factor `P` is not an artifact: a correlation profile supported entirely on multiples of `2P` saturates this density loss. Menon's logarithmic saving therefore does not generally survive a moving `P`.

Even where `P` is unusually small, the free-shift theorem does not by itself preserve the fixed-target reflection and physical H4 kernel.

**Classification:** quantitative literature near-match / **NO ATTACH**.

---

## 4. Tao–Teräväinen quantitative affine correlation — three independent mismatches

Directly inspected primary source:

Terence Tao and Joni Teräväinen, *Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739.

The source supplies logarithmic quantitative cancellation for two affine multiplicative/Liouville forms in a controlled polylogarithmic parameter range, outside a common exceptional set of scales.

It does not attach because:

1. H4's slope contains `2P` and its intercepts contain macroscopic `c_2`, outside the source's small affine-parameter range in general;
2. (5) has four linked affine factors, not two;
3. H4 is at a prescribed fixed adversarial scale, so an exceptional-scale set cannot be discarded.

**Classification:** literature near-match / **NO ATTACH**.

---

## 5. Random forms/polynomials — powerful cancellation with the wrong averaging variable

### Diao

Directly inspected primary source:

Yujiao Diao, *Liouville function, von Mangoldt function and norm forms at random binary forms*, arXiv:2506.18065.

The source obtains arbitrary-log Liouville cancellation for almost all binary forms in coefficient families with at least two free coefficient dimensions, on dense two-variable boxes. Coefficient averaging is an essential part of the theorem/proof interface.

H4 supplies one deterministic adversarial coefficient vector per physical state and a sparse one-dimensional exact root lattice. An almost-all form theorem gives no guarantee for that one prescribed form.

### Kravitz–Woo–Xu

Directly inspected primary source:

Noah Kravitz, Kevin Woo, Max Wenqiang Xu, *The distribution of prime values of random polynomials*, arXiv:2512.03292.

Its polynomial Liouville/Chowla statements likewise average over polynomial coefficients. The H4 coefficient vector is fixed by `c_2,P,s,x_0`; averaging it would average away the fixed-target problem.

Hence

\[
\boxed{
\text{random/almost-all coefficient theorem}
\not\Rightarrow
\text{one fixed adversarial H4 form}.}
\]

**Classification:** literature near-matches / **NO ATTACH**.

---

## 6. Liouville sign changes in APs — existential information is too weak

Directly inspected primary sources:

- Kaisa Matomäki and Joni Teräväinen, *Linnik's problem for multiplicative functions*, arXiv:2605.27833;
- Kevin Ford and Maksym Radziwiłł, *Sign changes of the Liouville function in arithmetic progressions*, arXiv:2605.03349.

These give strong results on finding both multiplicative/Liouville signs in progression classes, with scales roughly `q^{2+o(1)}` in the former subject to its pretentious alternative, and `q^{5/2+epsilon}` for prime moduli in the latter.

But existence of both signs does not imply covariance cancellation. A length-`T` sign sequence with `T-1` entries `+1` and one `-1` contains both signs while its average is

\[
1-\frac2T.
\]

Thus AP sign-change theorems are compatible with nearly maximal correlation and cannot deliver the required logarithmic deficit.

**Classification:** literature AP near-matches / **NO ATTACH**.

---

## 7. Mangerel fixed-target Liouville Goldbach — closest target geometry, insufficient deficit

Directly inspected primary source:

Alexander P. Mangerel, *On a Goldbach-type problem for the Liouville function*, arXiv:2404.12117 / IMRN.

For all sufficiently large targets it proves

\[
\boxed{
\left|\sum_{1\le n<N}\lambda(n)\lambda(N-n)\right|<N-1.
}
\tag{8}
\]

This is the closest fixed-target reflection theorem in the raid.

However (8) is strict non-extremality, not a quantitative growing deficit. It is compatible with a one-unit improvement over the trivial bound. H4 needs at least a logarithmic/subpower saving on a sparse arithmetic sublattice, with an additional covariance shift and physical kernel.

The source itself treats stronger quantitative deficits as a further direction rather than a consequence of its main theorem.

**Classification:** literature near-match / **NO ATTACH; closest fixed-target source**.

---

## 8. Square/spectral detection cannot be used after the signs are spent

Equation (1) may suggest a square sieve or spectral square detector. But every physical tuple already satisfies the square equation exactly. Proving that perfect squares are sparse in a larger ambient `(M,s)` box does not produce saving relative to the exact physical image unless the theorem couples that detector to the signed physical coefficient.

If one first takes absolute values, Cauchy, or another positive norm and thereby erases

\[
\lambda(M)\lambda(M+c_2s),
\]
then those signs cannot later be reused to claim Liouville cancellation.

Therefore any viable discriminant theorem must combine square detection and Liouville covariance **before positivity**.

**Classification:** proved structural no-go / sign-budget guardrail.

---

## 9. Compatibility table

| Literature direction | Closest feature | Fatal H4 mismatch |
|---|---|---|
| Teräväinen fixed reducible polynomial | exact product-of-linear-factors shape | coefficients/shifts fixed; constants depend on them |
| Menon 2026 averaged Chowla | quantitative free-shift cancellation | sparse `2P` restriction costs `~P` |
| Tao–Teräväinen quantitative affine | explicit log saving | small affine parameters, two-point, exceptional scales |
| Diao random binary forms | arbitrary-log Liouville cancellation | coefficient/form averaging essential |
| Kravitz–Woo–Xu random polynomials | polynomial Chowla moments | random coefficient average, not fixed target |
| Matomäki–Teräväinen / Ford–Radziwiłł | moving AP sign changes | existence only, no covariance norm |
| Mangerel | fixed-target Liouville reflection | strict non-extremality only, no log deficit |
| square/spectral detection | moving discriminant geometry | physical square is one-count identity; positivity spends signs |

No audited theorem survives all of the literal H4 parameter gates.

---

## 10. Exact missing pointwise theorem

A clean sufficient current-theorem interface would be a **uniform moving reducible-polynomial Chowla theorem** for the exact H4 family:

\[
\boxed{
\sum_t\lambda(Q_{\omega,s}(t))W_{\omega,s}(t)
\ll
T_{\omega,s}(\log N)^{-\delta},
}
\tag{9}
\]

where `Q_{omega,s}` is exactly (5), uniformly over the actual H4 ranges of `P,c_2,x_0,s`.

The theorem must retain or uniformly absorb the physical localizers and congruence selectors, have no exceptional prescribed N-scale, and not average the fixed target or polynomial coefficients.

Teräväinen's theorem is the closest existing algebraic shape, but G731 found no coefficient-height-uniform version strong enough for (9).

**Classification:** open theorem target.

---

## 11. Weaker and more faithful missing theorem

Pointwise (9) is stronger than necessary. The natural aggregate target remains the G729 covariance

\[
\boxed{
\sum_{\omega\in\Omega_{\rm H4}(d,e)}
\sum_{t,s\ne0}
B_\omega(t)B_\omega(t+s)\mathcal K_\omega(t,s)
\ll
\mathfrak S_{d,e}(\log N)^{-\delta}.
}
\tag{10}
\]

This formulation preserves the entire signed physical family and may exploit cancellation between states rather than demanding a theorem for each quartic separately.

G731 found no current unconditional theorem with this literal interface.

**Classification:** open theorem target.

---

## 12. Validation and source ledger

Primary arXiv source archives for the eight principal raid hits are preserved under `outputs/G731/sources/`; exact hashes are recorded in `SOURCE_HASHES.txt`. The detailed literal compatibility ledger is `LITERATURE_MATRIX.md`.

`CHECKER.py` is stdlib-only and reports:

```text
PASS reflection-polynomial identities=407746
PASS discriminant/one-count identities=47376
PASS sparse-shift factor tests=24
PASS existential-sign toy tests=197
PASS nonextremality-deficit toy tests=198
ALL G731 DIAGNOSTIC CHECKS PASSED
```

The finite checks are diagnostic only.

---

## Parent-facing conclusion

G731 should be integrated as a **current-literature no-attachment certificate** for Route362/G729, not as a negative theorem about future methods.

The sharp takeaway is:

\[
\boxed{
\begin{array}{l}
\text{fixed-polynomial results lack growing-coefficient uniformity;}\\
\text{free-shift averages lose the sparse-lattice density }P;\\
\text{random-form results average the forbidden fixed coefficients;}\\
\text{AP sign-change results are existential, not covariance estimates;}\\
\text{fixed-target reflection currently gives only strict non-extremality;}\\
\text{square detection must be coupled to Liouville signs before positivity.}
\end{array}}
\]

The route therefore remains blocked precisely at a **moving fixed-target sparse Liouville covariance theorem**, preferably in the aggregate form (10).

No H4 closure and no binary Goldbach proof is obtained.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
