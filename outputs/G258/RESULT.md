# G258 RESULT — constructive higher-order-uniformity audit for \((a,N-ab)\)

Date: 2026-08-30  
Durable child: `goldbach-g258-260830`  
Logical session: `s_67e2f3887228d1e67d7c5354`

## Verdict

**A precise low-complexity higher-order interface is available, but the published 2026 machinery audited here does not prove a new post-Bombieri–Vinogradov dyadic region for the fixed-target system \((a,N-ab)\). Goldbach remains OPEN.**

The useful positive conclusion is that the system does **not** require a full arbitrary-polynomial-pattern theorem. A single Cauchy–Schwarz step reduces the target to a very special one-sign, selected-residue fiber second moment. What is missing is a theorem transferring Möbius uniformity to that fixed-target hyperbolic fiber geometry. Published quantitative Gowers uniformity of Möbius and published quantitative polynomial box-norm concatenation do not presently supply that transfer.

Throughout let
\[
L=\log(3N),\qquad I_A=(A,2A],\qquad I_B=(B,2B],\qquad AB\asymp N,
\]
with
\[
A\ge N^{1/2}L^{-O(1)}.
\]
The cutoff \(W(a,b)\) is assumed to be a **predetermined** bounded dyadic/smooth weight of controlled complexity, independent of the Möbius signs. No theorem below is intended to be uniform over arbitrary adversarial \(|W|\le1\): such a class could itself encode the signs and make cancellation assertions meaningless.

Define the dyadic block
\[
S_{A,B}(N;W)
:=\sum_{a\in I_A}\sum_{b\in I_B}
\mu(a)\mu(N-ab)W(a,b).
\tag{1}
\]
Central restrictions such as \(N/L^C<ab<N-N/L^C\), already available from G238/Route117, may be absorbed into \(W\).

---

## 1. Exact generalized von Neumann interface: one hyperbolic fiber norm

Put
\[
\boxed{
\|g\|_{\mathrm{Hyp}_{N;A,B}(W)}^2
:=
\mathbb E_{a\in I_A}
\left|\mathbb E_{b\in I_B}g(N-ab)W(a,b)\right|^2.
}
\tag{2}
\]
This is the natural degree-one **hyperbolic fiber seminorm** for the map
\[
(a,b)\longmapsto N-ab.
\]
It is not a standard translation-invariant Gowers norm and not the ordinary dense box norm appearing in the published KKL theorem.

Since \(|\mu(a)|\le1\), one Cauchy–Schwarz inequality gives the exact generalized von Neumann bound
\[
\boxed{
\left|
\mathbb E_{a\in I_A}\mathbb E_{b\in I_B}
\mu(a)g(N-ab)W(a,b)
\right|
\le
\|g\|_{\mathrm{Hyp}_{N;A,B}(W)}.
}
\tag{3}
\]
Consequently
\[
\boxed{
|S_{A,B}(N;W)|\ll AB\,
\|\mu\|_{\mathrm{Hyp}_{N;A,B}(W)}.
}
\tag{4}
\]

Thus the outer Möbius sign can be discarded after **one** Cauchy–Schwarz step. In this precise sense the pair \(P_1(a,b)=a\), \(P_2(a,b)=N-ab\) has exceptionally low Cauchy–Schwarz complexity relative to the desired dyadic aggregate.

### Expansion of the fiber norm

Expanding (2),
\[
\|\mu\|_{\mathrm{Hyp}}^2
=
\mathbb E_{a,b_0,b_1}
\mu(N-ab_0)\mu(N-ab_1)
W(a,b_0)\overline{W(a,b_1)}.
\tag{5}
\]
The diagonal \(b_0=b_1\) contributes \(O(B^{-1})\). The off-diagonal is the very special two-form polynomial system
\[
Q_0(a,b_0,b_1)=N-ab_0,
\qquad
Q_1(a,b_0,b_1)=N-ab_1,
\tag{6}
\]
whose difference is
\[
Q_1-Q_0=-a(b_1-b_0).
\tag{7}
\]
Hence after one differencing the growing constant \(N\) disappears completely. Algebraically the surviving PET object is only bilinear/multilinear.

Writing \(h=b_1-b_0\), the off-diagonal has the schematic form
\[
\mathbb E_{a,b,h\ne0}
\mu(N-ab)\mu(N-a(b+h))\Omega(a,b,h).
\tag{8}
\]
The shift is \(ah\), of natural scale at most \(AB\asymp N\), but the base point satisfies the coupled congruence
\[
N-(N-ab)=ab\equiv0\pmod a.
\tag{9}
\]
That coupling is the essential distinction from a free-shift Chowla average.

---

## 2. A precise sufficient new theorem

A clean theorem interface, much weaker than full arbitrary polynomial-pattern control, is the following.

### Hyperbolic fiber second moment \(\mathrm{HF}(K)\)

For every fixed \(K>0\), uniformly for every fixed sufficiently large \(N\), every admissible dyadic \(A,B\) with \(AB\asymp N\), and every predetermined smooth dyadic weight \(W\) of bounded complexity,
\[
\boxed{
\sum_{a\in I_A}
\left|\sum_{b\in I_B}\mu(N-ab)W(a,b)\right|^2
\ll_K
AB+A B^2L^{-2K}.
}
\tag{10}
\]
The first term is the natural diagonal/random-size term; the second asks only logarithmic cancellation relative to the trivial \(AB^2\) bound.

From (3), (10) gives
\[
\boxed{
|S_{A,B}(N;W)|
\ll_K
AB\left(B^{-1/2}+L^{-K}\right).
}
\tag{11}
\]
Since \(AB\asymp N\), this becomes
\[
|S_{A,B}(N;W)|\ll_K
N\left(B^{-1/2}+L^{-K}\right).
\tag{12}
\]
Thus, for example, if \(B\gg L^{2+\varepsilon}\) and \(K>1\), (10) already gives \(o(N/L)\) on a single dyadic block; with the usual spare logarithms it is more than sufficient for finite/dyadic reassembly. For every fixed power-scale \(B=N^\beta\), \(\beta>0\), the diagonal term is automatically negligible.

An equivalent sufficient off-diagonal formulation is
\[
\boxed{
\left|
\mathbb E_{a}
\mathbb E_{\substack{b_0,b_1\in I_B\\b_0\ne b_1}}
\mu(N-ab_0)\mu(N-ab_1)
\Omega(a,b_0,b_1)
\right|
\ll_K L^{-2K},
}
\tag{13}
\]
for the product weights \(\Omega=W(a,b_0)\overline{W(a,b_1)}\), together with \(B\ge L^{2K}\) if one wants the final \(L^{-K}\) estimate by bounding the diagonal separately.

Statement (10), not a full multivariate polynomial theorem, is the most concrete theorem target produced by this child.

---

## 3. Sanity check: the interface exactly contains the known BV collar

For fixed \(a\), the inner sum in (10) is a Möbius sum in the single residue class
\[
n\equiv N\pmod a.
\]
For a smooth/bounded-variation \(W\), Abel summation reduces it to the maximal progression sum at modulus \(a\), up to harmless logarithmic/variation factors.

In the already-certified Route111 range
\[
a\le N^{1/2}L^{-B_*(K)},
\]
maximal Möbius Bombieri–Vinogradov gives a strong \(L^1\)-average in \(a\). Combining
\[
|M_a|^2\le B|M_a|
\]
with that maximal BV estimate yields (10) with arbitrary spare logarithms. Thus \(\mathrm{HF}(K)\) correctly reproduces the known square-root collar.

For the post-BV moduli relevant to G258, however, no audited published theorem gives (10). So this child does not claim a new unconditional region beyond Route111.

---

## 4. Why ordinary quantitative Gowers uniformity does not directly solve the fiber norm

Matthiesen–Teräväinen–Wang prove the published quantitative estimate
\[
\boxed{
\|\mu\|_{U^k[M]}\ll_A(\log M)^{-A}
}
\tag{14}
\]
for fixed \(k,A\) (their Proposition 4.1), and use it with a generalized von Neumann theorem for ordinary polynomial progressions.

The obstacle is not a lack of strong one-dimensional Möbius uniformity. It is the measure against which that uniformity would have to be transferred.

Indeed the pushforward of counting measure on the dyadic hyperbola is
\[
\mathbb E_{a,b}g(N-ab)
=
\frac1{|I_A||I_B|}
\sum_x g(x)\,d_{A,B}(N-x),
\tag{15}
\]
where
\[
d_{A,B}(m)
:=\#\{a\in I_A:a\mid m,\ m/a\in I_B\}.
\tag{16}
\]
This is a divisor-type, target-dependent measure, not uniform counting measure on an interval. After the one-CS expansion one additionally selects the same divisor \(a\) in both values. In \((x,h)\)-coordinates the weight remembers
\[
a\mid N-x,\qquad a\mid h.
\tag{17}
\]
So an ordinary additive \(U^k\)-bound for \(\mu\) does not by itself give the selected-residue second moment (10).

A tempting black-box statement of the form
\[
\|g\|_{\mathrm{Hyp}_{N;A,B}}
\lesssim
\|g\|_{U^s([N])}^{c}+\text{small error}
\tag{18}
\]
would be precisely the missing transference/concatenation step; it is **not** supplied by the papers audited here. For safety, G258 records the direct arithmetic target (10) rather than asserting a general inequality (18) for arbitrary bounded \(g\).

---

## 5. Exact audit of the published MTW 2026 theorem

Primary source checked: L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, published in **Mathematika 72 (2026), e70103**, DOI `10.1112/mtk.70103`; source archive arXiv:2405.12190 was read directly.

Their Möbius theorem (Theorem 1.2 in the published paper; `thm_mobius` in the source) concerns **fixed univariate polynomials**
\[
P_1,\ldots,P_k\in\mathbb Z[y]
\]
and the dense two-variable average
\[
\frac1{M^{d+1}}
\sum_{n\le M^d}\sum_{m\le M}
\prod_i\mu(n+P_i(m)),
\tag{19}
\]
under the stated top-degree separation condition. It gives arbitrary powers of logarithm.

Three points prevent direct insertion into G258.

1. **Common dense translate.** Every form is \(n+P_i(m)\), and the theorem averages over the common translate \(n\). G258 fixes \(N\) and has no independent dense translation variable.
2. **One scalar polynomial parameter.** The published theorem is not a theorem for arbitrary polynomial forms in \((a,b)\). The source explicitly remarks that the Tao–Ziegler result also works for multivariate polynomials and that extending MTW's Proposition 3.1 to multivariate polynomials would be needed before their quantitative theorem could plausibly be extended in that direction.
3. **Wrong algebraic shape even after multivariate wording.** \(a\) and \(N-ab\) are not two forms \(n+P_i(m)\) with a common coefficient-one translate. The coefficient of \(a\) in the second form is the variable \(-b\).

MTW's generalized von Neumann Proposition 3.1 also has a polynomial dependence on leading coefficients. That flexibility is useful for mild coefficient growth but does not convert the fixed-target selected-residue geometry into (19).

Therefore MTW provides the strong number-theoretic input (14), but not the combinatorial/transference estimate needed for (10).

---

## 6. Exact audit of Kravitz–Kuca–Leng 2026 quantitative concatenation

Primary source checked: N. Kravitz, B. Kuca, J. Leng, *Quantitative concatenation for polynomial box norms*, **Advances in Mathematics 489 (2026), 110820**, DOI `10.1016/j.aim.2026.110820`; source archive arXiv:2407.08636 was read directly.

Their main box-norm-control theorem treats counting operators of the form
\[
\sum_{\mathbf x\in\mathbb Z^D}
\mathbb E_{z\in[K]}
 f_0(\mathbf x)
 \prod_{j=1}^{\ell}f_j(\mathbf x+\mathbf p_j(z)),
\tag{20}
\]
where the \(\mathbf p_j\) are vector-valued polynomials in **one scalar parameter \(z\)**. The crucial feature is again a dense ambient \(\mathbf x\)-sum and translation by polynomial vectors with fixed coefficient directions. Their more general theorem allows coefficients bounded by \(V\) with the quantitative scale condition
\[
C\delta^{-C}\le K\le T(N/V)^{1/d}.
\tag{21}
\]

This is genuine multidimensional integer box-norm concatenation, but “multidimensional” refers to the ambient group \(\mathbb Z^D\); it does not cover a variable-direction map such as
\[
(a,b)\mapsto N-ab,
\qquad
b\mapsto b+h\Longrightarrow N-ab\mapsto N-ab-ah,
\tag{22}
\]
where the differencing direction is itself \(a h\) and is coupled to the basepoint through \(a\mid N-x\).

One can lift \(g(N-ab)\) to a function on \(\mathbb Z^2\), but then the arithmetic difficulty is simply moved into the pullback function; KKL's theorem does not assert that this pullback has small box norm merely because the original one-dimensional \(g=\mu\) has small additive Gowers norm.

Thus the KKL theorem is an excellent model for what a quantitative concatenation step should look like, but no theorem stated there supplies (10) for the fixed-target hyperbolic fibers.

---

## 7. PET/Cauchy–Schwarz complexity: low algebraically, nonstandard arithmetically

The answer to G258 question 2 is therefore nuanced.

- **Algebraic CS complexity:** very low. One CS gives (2), and one expansion gives only the pair (6). The constant \(N\) disappears from polynomial differences immediately.
- **PET degree:** at most bilinear degree 2; after the \(b\)-difference the new shift is \(a h\).
- **What remains nonstandard:** the progression direction \(a\) is variable and the basepoint is the selected residue \(N\bmod a\). Standard dense translation averaging has vanished.

So a theorem for this system can be substantially weaker than full arbitrary multivariate polynomial-pattern control. But “low PET degree” does not make the existing published translation-pattern theorems applicable.

A useful conceptual name for the missing ingredient is:

> **anisotropic selected-residue box-norm smoothing for the bilinear map \(ab\)**.

The direct quantitative version is (10).

---

## 8. Growing constant term \(N\) versus anisotropy

The role of \(N\) separates into two very different issues.

### 8.1 The large constant is algebraically harmless

Replacing \(g(x)\) by \(g_N(t)=g(N-t)\) removes the constant from the polynomial expression. Translation/reflection does not intrinsically worsen a standard Gowers norm on a correspondingly translated interval. In the PET difference (7), \(N\) vanishes exactly.

Thus there is no evidence that a coefficient of size \(N\) in the **constant term alone** is the higher-order obstruction.

### 8.2 Fixing the target is analytically decisive

MTW and KKL gain strength from averaging a common basepoint/translate. G258 has one prescribed Goldbach target \(N\). Equivalently, for each modulus \(a\), it chooses one residue \(N\bmod a\). This is the same selected-residue phenomenon that already prevented KMT variance results from extending Route111 in G238.

### 8.3 The anisotropy is genuine

Here
\[
A B\asymp N,
\qquad
A\ge N^{1/2}L^{-O(1)},
\qquad
B\le N^{1/2}L^{O(1)}.
\tag{23}
\]
After differencing, \(h\) ranges on scale \(B\) while \(a h\) ranges up to scale \(AB\asymp N\). A useful theorem must therefore keep the separate scales \(A\) and \(B\); an isotropic formulation that only records one box side loses the geometry needed at the square-root boundary.

---

## 9. Comparison with fixed-k Chowla and Route117's affine BDH target

### 9.1 Versus fixed-shift/fixed-k Chowla

The sufficient theorem (10) is deliberately much more averaged than pointwise two-point Chowla. It averages over the large modulus \(a\) and, after squaring, over two quotient variables \(b_0,b_1\). It does **not** demand a bound after localizing to a fixed \(a\), a fixed \(b\), or a fixed shift \(h\).

This distinction is essential. If \(B\) is bounded, the one-CS route loses the outer \(\mu(a)\) cancellation and (10) is not expected to yield a useful small norm merely from its diagonal/random term. Thus G258's interface is designed for \(B\to\infty\), especially \(B\ge\mathrm{polylog}(N)\), and does not secretly assert the hard fixed-slope \(b=2\) correlation highlighted by G238/G247/Route121.

The off-diagonal form (8) resembles an averaged two-point Chowla statement with growing shift \(ah\), but the basepoint and shift share the divisor \(a\). Existing averaged-shift Chowla theorems average free additive shifts and do not match this coupling.

### 9.2 Versus Route117 affine BDH

G238 proposed the much stronger-looking second moment
\[
\sum_{b\sim B}
\left|
\sum_{a\in I_b}\mu(a)\mu(N-ba)
\right|^2
\ll_\varepsilon N^\varepsilon AB.
\tag{24}
\]
This asks essentially random-scale second-moment cancellation while retaining **both Möbius signs** in the inner sum.

By contrast, (10) asks only
\[
\sum_{a\sim A}
\left|
\sum_{b\sim B}\mu(N-ab)W(a,b)
\right|^2
\ll AB+A B^2L^{-2K},
\tag{25}
\]
a logarithmic improvement over its trivial scale \(AB^2\), after the first sign has been discarded by Cauchy–Schwarz.

Therefore (25) is quantitatively far weaker than the random-size target (24). The two are not formal implications of one another because the roles of the variables and signs are different, but (25) is a substantially narrower theorem interface tailored to exactly what the original G258 block needs.

---

## 10. Can published MTW + published KKL prove a nonempty new exponent region?

**No post-BV region was found from the published theorem statements.** More precisely:

1. the Möbius \(U^k\) input with arbitrary logarithmic saving is available;
2. the KKL quantitative concatenation theorem with polynomial losses is available;
3. but the required bridge from ordinary additive \(U^k\) to the selected-residue hyperbolic norm (2) is not a theorem in either paper;
4. MTW itself does not state a quantitative theorem for this general polynomial-forms geometry, and its remark explicitly identifies even the multivariate translation extension of its GVN step as additional work;
5. KKL's ambient multidimensional translation theorem does not remove the target-dependent divisor weight (16) or the common-divisor coupling (17).

The only unconditional region recovered through (2) is the already-known Route111 maximal-BV collar. That is a consistency check, not a new higher-order gain.

Hence the constructive output of G258 is a **precise theorem interface rather than a new exponent region**.

---

## 11. Minimal next theorem worth attacking

A focused future child need not prove arbitrary multivariate polynomial Möbius patterns. It should attack the following directly.

> **Selected-residue hyperbolic Möbius second moment.** For every fixed \(K\), prove (10) uniformly for fixed \(N\), central smooth dyadic \(W\), \(AB\asymp N\), \(A\ge N^{1/2}L^{-O(1)}\), and at least \(B\ge L^{C(K)}\).

A stronger but conceptually revealing route would be to prove a **relative concatenation theorem** showing that the average of the progression-fiber box norms
\[
\mathbb E_{a\sim A}
\left|\mathbb E_{b\sim B}g(N-ab)W(a,b)\right|^2
\tag{26}
\]
is controlled by an arithmetic/relative Gowers norm compatible with the divisor measure \(d_{A,B}(N-x)\), and then prove that Möbius is quantitatively uniform in that relative norm.

What should **not** be assumed without proof is that the ordinary counting-measure \(U^s[N]\) norm alone automatically controls (26).

---

## Primary-source provenance

Independently read for this child:

- L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, DOI `10.1112/mtk.70103`; arXiv source `2405.12190`. Relevant source locations: Theorem `thm_mobius` around lines 175–181; multivariate-extension remark around line 163; generalized von Neumann Proposition `prop:GVNT3` around lines 338–347; quantitative Möbius \(U^k\) Proposition `prop:leng` around lines 466–478.
- N. Kravitz, B. Kuca, J. Leng, *Quantitative concatenation for polynomial box norms*, Advances in Mathematics 489 (2026), 110820, DOI `10.1016/j.aim.2026.110820`; arXiv source `2407.08636`. Relevant source locations: simplified box-norm theorem around lines 321–334; growing-coefficient theorem around lines 430–442.

Cached source hashes:

- `outputs/G258/sources/mtw_2405.12190.tar`  
  SHA-256 `49EE006A06881898376E03F111ED1BC708BB25448087A5369CF04F93E25B39E9`
- `outputs/G258/sources/kkl_2407.08636.tar`  
  SHA-256 `1AC0B040D42E3067E6E0A147CC44E7BB5306841F1F4E229FEC9E12FB4A7295FC`

Project sources read independently: `00_RESEARCH_PROTOCOL.md`, `tasks/G258.md`, Routes111/117/121, and G238/G247 RESULT+TRACE.

## Final classification

- exact one-CS generalized von Neumann bound (3): **PROVED LEMMA**;
- fiber expansion (5) and bilinear difference (7): **PROVED / exact**;
- BV collar satisfies the fiber interface: **PROVED from already-audited maximal Möbius BV**;
- post-BV hyperbolic second moment (10): **OPEN**;
- published MTW theorem directly applies to \((a,N-ab)\): **NO**;
- published KKL concatenation theorem directly converts ordinary Möbius \(U^k\) uniformity into (10): **NO**;
- a new post-BV dyadic exponent region is thereby proved: **NO**;
- the system requires full arbitrary polynomial-pattern technology: **NO; a much narrower selected-residue fiber theorem suffices**;
- Goldbach conjecture: **OPEN**.
