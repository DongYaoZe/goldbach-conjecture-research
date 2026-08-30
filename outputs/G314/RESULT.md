# G314 — Primary literature mining: bivariate fixed-target Möbius on affine/product forms

**Verdict:** negative literature certificate, with one reusable exact reduction. Among the primary results audited below I found no unconditional theorem that legally gives the required cancellation for
\[
\sum_{a\asymp A}\sum_{b\asymp B}\mu(a)\mu(N-ab)w(a,b),\qquad AB\asymp N,
\]
for **every prescribed even** `N`. The first exact obstruction is a coefficient/uniformity mismatch: after a legal gcd stratification the two Möbius factors can be folded into one Möbius value of a bivariate polynomial, but that polynomial is nonhomogeneous and has a coefficient `M=N/g` that grows with the adversarial Goldbach target. Existing pointwise binary-form parity theorems freeze their form/coefficient data; the strongest recent varying-coefficient theorems average the coefficients and allow exceptional forms; polynomial-progression results average a common translation; shifted-prime results average the shift; Tao's two-point theorem is logarithmically weighted; affine sieve is a nonnegative almost-prime theorem and does not estimate the sign.

**Claim status:** the gcd-fold identity below is a `proved_lemma`, with a finite checker as corroboration. All imported theorem statements are `literature`. The conclusion that the audited corpus does not provide the needed interface is a theorem-interface `negative certificate`, not an impossibility theorem for future methods. **Goldbach remains OPEN.**

---

## 1. Exact gcd-fold lemma: the two signs become one target-dependent polynomial sign

Work away from the endpoint `N=ab`, which is outside the positive-complement interior used in Routes117/118. Fix `N>0`, and put
\[
g=(a,N),\qquad a=gu,\qquad M=N/g,\qquad v=M-ub.
\]
Then
\[
N-ab=g(M-ub)=gv.
\]
Since `(u,M)=1`, we also have
\[
(u,v)=(u,M-ub)=(u,M)=1.
\]
Hence, exactly,
\[
\boxed{
\mu(a)\mu(N-ab)
=1_{\mu(g)\ne0}\,1_{(u,g)=1}\,1_{(v,g)=1}\,\mu(uv).
}
\tag{314.1}
\]
Indeed, if `g` is squarefree and both local coprimality conditions hold, then
\[
\mu(gu)\mu(gv)=\mu(g)^2\mu(u)\mu(v)=\mu(uv),
\]
because `(u,v)=1`. If `g` is not squarefree, or a prime of `g` also divides `u` or `v`, the corresponding original Möbius factor is zero, exactly matching the indicator on the right.

Thus on the `g=(a,N)` stratum the signed kernel is one Möbius value
\[
\boxed{
P_M(u,b)=u(M-ub)=Mu-u^2b,
\qquad M=N/g,
}
\tag{314.2}
\]
subject to the local selectors `(u,g)=(M-ub,g)=1` and the original dyadic/smooth support.

This is the closest honest bridge I found from H1 of Route126 to the literature on multiplicative functions on polynomial/binary-form values. It also exposes why the bridge stops:

1. `P_M` has total degree 3 but is **not homogeneous** in `(u,b)`.
2. Its natural homogenization is the **ternary** cubic
   \[
   F_M(u,b,z)=u(Mz^2-ub),
   \]
   whereas the Goldbach sum is the thin slice `z=1`, not a three-variable average.
3. The coefficient `M=N/g` is not fixed as the box grows; it ranges with the prescribed target. In the principal `g=1` stratum, `M=N`.
4. The local coprimality selectors must remain; expanding them costs divisor families depending on `g|N`, and a theorem used after expansion must be uniform in those residue/lattice data as well.

### Finite checker
A self-contained exact checker tested (314.1) on the actual positive-complement domain for every even `4<=N<=120`, every `1<=a<N`, and `1<=b<=24` with `N-ab>0`. It also checked `(u,M)=(u,v)=1`. Result:

`all positive-complement gcd-fold checks passed: 12949 tuples; even N<=120, a<N, b<=24, N-ab>0`.

The checker is corroboration only; the proof above is exact.

---

## 2. What a literature theorem would actually have to provide

For a smooth dyadic H1 block with `A B \asymp N`, a directly useful fixed-fiber polynomial theorem would need a statement of the following shape, uniformly for every relevant divisor `g|N`, `M=N/g`, local congruence/coprimality data, and anisotropic box inherited from `(a,b)`:
\[
\sum_{u\asymp A/g}\sum_{b\asymp B}
1_{(u,g)=(M-ub,g)=1}\mu(P_M(u,b))W(u,b)
\ll_C \frac{AB/g}{(\log N)^C}
\tag{314.3}
\]
for arbitrarily large fixed `C` (or a quantitatively specified sufficiently large `C` after restoring all outer losses).

The outer `g` family itself is only `\tau(N)=N^{o(1)}`, and expanding squarefree local selectors costs at most `2^{O(\omega(g))}=N^{o(1)}`. These are not fixed-power losses, but they make **uniformity in the growing coefficient and lattice data essential**. A theorem with an implied constant depending arbitrarily on the polynomial `P_M` cannot be summed as `M` changes with `N`.

At the root block `A,B\asymp N^{1/2}`, (314.3) is an order-`N` two-dimensional cancellation problem. This is also where Routes124/125 give genuine partial regions by reciprocal-fraction methods; G314 is asking whether an already-published polynomial/binary-form theorem bypasses the remaining fixed-target core. The answer from the audit is no.

---

## 3. Primary-source audit

### 3.1 Helfgott: parity for fixed homogeneous cubic forms — extremely close, but coefficients are frozen

**Primary sources.** H. A. Helfgott, *The parity problem for reducible cubic forms*, J. London Math. Soc. (2) 73 (2006), 415–435; arXiv:math/0408142. See Theorem 3.3, printed p. 10, and Theorem 4.2, printed p. 14. Companion: *The parity problem for irreducible cubic forms*, arXiv:math/0501177, Main Theorem, printed p. 10.

For a **fixed** product of three integer linear forms, Theorem 3.3 states, for a convex `S subset [-X,X]^2` and lattice coset `L`,
\[
\sum_{(x,y)\in S\cap L}
\lambda((a_{11}x+a_{12}y)(a_{21}x+a_{22}y)(a_{31}x+a_{32}y))
\ll_{(a_{ij}),\alpha}
\frac{\log\log X}{\log X}\frac{\operatorname{Area}(S)}{[\mathbf Z^2:L]}
+\frac{X^2}{(\log X)^\alpha}.
\tag{314.4}
\]
Theorem 4.2 gives the analogous bound for a fixed irreducible quadratic factor times a fixed linear factor. The irreducible-cubic Main Theorem gives, for fixed irreducible homogeneous cubic `f`, convex `S` of area `>X^2(log X)^{-A}` and lattice coset of polylogarithmic index, a relative bound
\[
\ll_{f,A,\varepsilon}
\frac{(\log\log X)^4(\log\log\log X)^\varepsilon}{\log X}
\]
for `lambda(f)`, `mu(f)`, or `(-1)^{omega(f)}`; its proof explicitly has constants depending on the fixed cubic field/form data.

**Why it does not transfer.** The folded polynomial (314.2) is not a fixed homogeneous binary cubic. Homogenizing produces the ternary form `u(Mz^2-ub)`, and restricting to `z=1` destroys the binary homogeneous setup. More decisively, `M=N/g` grows with the target; Theorem 3.3's implied constant is explicitly allowed to depend on all linear-form coefficients. There is no coefficient-height uniformity in the theorem that permits `M\asymp N` while `u,b\asymp N^{1/2}`. This is the first exact literature obstruction.

### 3.2 Frantzikinakis–Host: fixed norm/linear homogeneous systems

**Primary source.** N. Frantzikinakis and B. Host, *Higher order Fourier analysis of multiplicative functions and applications*, J. Amer. Math. Soc. 30 (2017), 67–157, DOI 10.1090/jams/857; Theorem 2.6.

For an aperiodic multiplicative function `f`, fixed positive-definite binary quadratic norm form `Q` equivalent to their `Q_d`, integer `r>=0`, and fixed integer linear forms `L_j` satisfying the stated linear-independence condition, Theorem 2.6 proves the two-dimensional average of
\[
f(Q(m,n)^r)\prod_j f(L_j(m,n))
\]
tends to zero. The paper explicitly describes this as a class of **homogeneous** two-variable polynomial Chowla systems; it also records open extensions beyond its norm-form architecture.

**Mismatch.** This is a fixed-form homogeneous theorem. `P_M(u,b)` is nonhomogeneous, not a positive-definite norm-form/linear system, and its coefficient `M` grows with the adversarial target. No uniformity in such an `M` is stated. It therefore does not imply (314.3).

### 3.3 Matomäki–Radziwiłł–Tao–Teräväinen–Ziegler: multivariate polynomial parameters, but a long common translation is averaged

**Primary source.** K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Ann. of Math. 197 (2023), 739–857; Theorem 1.10, printed p. 10.

For fixed `P_1,...,P_k in Z[x_1,...,x_r]` of degree at most `d` with pairwise nonconstant differences and fixed `0<epsilon<1/d`, Theorem 1.10 gives
\[
\mathbb E_{m\in[X^\varepsilon]^r}
\left|\mathbb E_{n\le X}
\lambda(n+P_1(m))\cdots\lambda(n+P_k(m))\right|=o(1).
\tag{314.5}
\]
The polynomial parameter is genuinely multivariate, but the theorem retains a macroscopic **common additive variable `n`** and averages it.

**Mismatch.** Setting that common translation to `n=N` is not a specialization of an averaged theorem. Taking `n=N-ab` or `n=a` makes another form depend multiplicatively on an averaging variable and leaves the `n+P(m)` architecture. Thus the theorem has exactly the wrong quantifier for a prescribed Goldbach target.

### 3.4 Matthiesen–Teräväinen–Wang 2026: arbitrary-log quantitative polynomial progressions, same common-shift architecture

**Primary source.** L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, DOI 10.1112/mtk.70103; Theorem 1.2 and Proposition 3.1.

Theorem 1.2 gives quantitative Möbius cancellation with arbitrary powers of logarithm along a fixed collection of polynomial progressions. Proposition 3.1 is their quantitative generalized von Neumann input for the published one-parameter polynomial setup, with explicit coefficient-size hypotheses. The authors explicitly remark after Theorem 1.1 that Tao–Ziegler's qualitative prime result works for multivariate polynomials and that extending Proposition 3.1 to multivariate polynomials would be needed for the analogous quantitative extension.

**Mismatch.** The gain is quantitatively strong enough in logarithms, but the architecture still uses the long common translation/averaging variable of polynomial progressions. It does not give a pointwise value at `n=N`, nor a bivariate fixed-fiber estimate for `(u,M-ub)` with `M` growing like the target. An almost-all/common-translation statement cannot be promoted to every even `N`.

### 3.5 Diao 2026: varying coefficients, but only almost all forms and at a tiny coefficient-height scale

**Primary source.** Y. Diao, *Liouville function, von Mangoldt function, and norm forms at random binary forms*, Glasgow Math. J. (2026), DOI 10.1017/S0017089526101074; Theorem 1.2, printed p. 2.

Let `d,A>=1` and `0<c<5/(31d)`. For a combinatorial coefficient cube `C subset Z^{d+1}` of side `H` and dimension at least two, Theorem 1.2 says that for all but at most
\[
\#C/(\log H)^A
\]
degree-`d` **homogeneous binary forms** `g` with coefficients in `C`, uniformly for `x in [H^c,2H^c]`,
\[
\frac1{x^2}\left|\sum_{u,v\le x}\lambda(g(u,v))\right|
\le (\log H)^{-A}.
\tag{314.6}
\]

This is the strongest audited theorem that genuinely varies polynomial coefficients and gives arbitrary-log saving. But it still fails twice over:

* it is an **almost-all coefficient** theorem, so a sparse adversarial family such as the forms indexed by every prescribed Goldbach `N` can lie inside the exceptional set;
* for a cubic coefficient height `H\asymp N`, `d=3` permits only `c<5/93≈0.05376`, while the H1 root geometry requires variables on the order of `N^{1/2}`. The exponent gap is about `0.446` per root-scale variable.

Additionally, (314.2) is nonhomogeneous; its homogenization is ternary, so it is not itself one of Diao's binary forms. Thus even removing the exceptional-set problem would not directly fit the geometry.

### 3.6 Tao 2016: fixed affine two-point Chowla, but logarithmic weights only

**Primary source.** T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016), e8, DOI 10.1017/fmp.2016.6.

For fixed affine data `a_1,a_2,b_1,b_2` with nonzero determinant, Tao proves the two-point Chowla/Elliott cancellation with the harmonic weight `1/n` over a logarithmic interval (equivalently the logarithmically averaged formulation in the title/main theorem). This is precisely the kind of fixed affine sign correlation that diagnoses the localized core, but the result is **logarithmically weighted**.

There is no legal partial-summation step turning this into the required unweighted `o(X)` fixed-target correlation: that transfer would itself require uniform control of unweighted partial sums at all endpoints. So this source must be rejected under G314's explicit “no logarithmic weight without transfer” rule.

### 3.7 Lichtman 2022: strong Möbius cancellation on shifted primes, but the shift is averaged

**Primary source.** J. D. Lichtman, *Averages of the Möbius Function on Shifted Primes*, Q. J. Math. 73 (2022), 729–757, DOI 10.1093/qmath/haab054; Theorem 1.1.

If `H<X` and `log H/log_2 X -> infinity`, Theorem 1.1 proves
\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)),
\tag{314.7}
\]
and for `H=X^theta`, `0<theta<1`, the right side is
\[
\ll_{\theta,\delta} H\pi(X)/(\log X)^{1/3-\delta}.
\]

**Mismatch.** The outer `h`-average is essential. The paper itself notes that cancellation for each fixed shift is conjectural. A fixed Goldbach target cannot be selected from (314.7), and averaging `N` is forbidden here.

### 3.8 Affine sieve: unconditional almost primes, not signed parity cancellation

**Primary source.** J. Bourgain, A. Gamburd, P. Sarnak, *Affine linear sieve, expanders, and sum-product*, Invent. Math. 179 (2010), 559–644; Theorem 6.2, printed p. 636/637 in the article pagination.

In its unconditional orbit settings, Theorem 6.2 proves finite saturation number `r_0(O,f)<infinity` for an integral, primitive, nonconstant polynomial on the specified Zariski-dense affine orbit. The paper's sieve framework is built from a **nonnegative** sequence and produces Zariski-dense almost-prime values (for example, their `f=x_1x_2` example).

**Mismatch.** Saturation/almost-primality does not estimate the signed average of `mu(P_M)`. Discarding the Möbius signs is precisely the parity loss that Routes117/118/126 forbid. Affine sieve therefore supplies no legal bridge for H1.

---

## 4. The `b=2` atom is still the decisive stress test

Route126 requires every localization-stable proposal to confront `q=1/b=2`. In the present gcd coordinates, take the principal `g=1` stratum and freeze `b=2`. Then
\[
\mu(a)\mu(N-2a)=\mu(a(N-2a))
\quad\text{whenever }(a,N)=1,
\tag{314.8}
\]
with the corresponding local restrictions. This is an **unweighted, every-target, one-variable reducible quadratic/two-point Chowla-type correlation**.

Tao's 2016 theorem controls its logarithmically averaged analogue, not the unweighted fixed-target sum. MRTTZ explicitly note, immediately after Corollary 1.11, that taking their short average parameter bounded would amount to settling Chowla's conjecture. Lichtman similarly records fixed-shift Möbius-on-shifted-prime cancellation as conjectural before proving the shift-averaged theorem.

Therefore any purported theorem from the audited classes that is stable under ordinary `b` localization and claims to close H1 would already have to deliver a currently unavailable fixed two-point Chowla-strength estimate. This is not a lower bound on the atom; it is the exact theorem-interface no-go required by Route126.

---

## 5. Uniformity and family-count ledger

The failures above occur before any delicate outer summation, but for completeness the required ledger is:

* **target:** `N` stays fixed throughout; no averaging over `N`, a translation parameter later identified with `N`, or a coefficient box containing `N` is legal unless the theorem is uniform for every member;
* **gcd layers:** `g=(a,N)`, hence at most `tau(N)=N^{o(1)}` strata;
* **local primitive/nonprimitive data:** (314.1) imposes `(u,g)=(M-ub,g)=1`; Möbius inversion over these conditions costs at most subpower divisor multiplicity, but the imported theorem must be uniform in the resulting lattice/residue data;
* **polynomial coefficient:** `M=N/g`, as large as `N`, and cannot be absorbed into a theorem constant depending on a “fixed” form;
* **box scales:** root cells have `u,b=N^{1/2+o(1)}` in the principal stratum; anisotropic cells elsewhere must also be allowed;
* **weight:** the parent requires ordinary smooth dyadic weights, not a harmonic `1/n` replacement;
* **signs:** both Möbius signs are preserved exactly through (314.1); affine sieve/nonnegative Cauchy is not a substitute;
* **endpoints/zero input:** `N=ab` is excluded before defining `mu(N-ab)`; the certified parent central residual already has positive complement. Any use outside that interior must restore its boundary separately;
* **saving:** after `N^{o(1)}` families, a robust imported theorem should provide arbitrary logarithmic saving (or a fully audited fixed power of `log` sufficient for the exact parent bookkeeping). Helfgott's fixed-form `1/log` saving is not even reached uniformly because the coefficient dependence fails first.

Diao gives a useful numerical near-miss ledger. At coefficient height `H~N` and degree `d=3`, its permitted variable exponent is `<5/93`, versus the required root exponent `1/2`. Even if the exceptional-coefficient issue were removed, the published theorem is far from the root-scale family.

---

## 6. Frozen first obstruction and reusable missing theorem

The first exact obstruction is therefore:

> **Coefficient-uniform fixed-fiber gap.** Gcd stratification legally converts the H1 kernel into Möbius on `P_M(u,b)=u(M-ub)` with `M=N/g`, but the closest pointwise binary-form parity theorems require a fixed homogeneous form and permit constants depending on its coefficients. The theorems that do vary coefficients are almost-all coefficient results, while polynomial-progressions/shifted-prime theorems average a variable that Goldbach requires to remain fixed. Consequently none of these results gives a uniform every-`N` estimate for the principal `M=N` stratum, let alone the restored gcd/lattice family.

A clean new theorem that would genuinely change the interface is something like:
\[
\boxed{
\sup_{1\le M\le X^{O(1)}}
\left|
\sum_{u\asymp U}\sum_{b\asymp B}
\mu(u(M-ub))W(u,b)
\right|
\ll_C UB(\log X)^{-C},
}
\tag{314.9}
\]
uniformly in the relevant local coprimality/lattice restrictions and anisotropic ranges (with a formulation adjusted for zero factors), at least in a nonempty region reaching the Route126 H1 root core. A weaker theorem for the **single parent signed aggregate** could also suffice if it is not localization-stable and exploits additional cross-cell structure; G314 does not rule that out.

No audited primary theorem supplies (314.9) or an equivalent fixed-target statement.

---

## 7. Sources audited

1. H. A. Helfgott, *The parity problem for reducible cubic forms*, J. London Math. Soc. (2) 73 (2006), 415–435; arXiv:math/0408142. Theorems 3.3 and 4.2.
2. H. A. Helfgott, *The parity problem for irreducible cubic forms*, arXiv:math/0501177. Main Theorem, printed p. 10.
3. N. Frantzikinakis, B. Host, *Higher order Fourier analysis of multiplicative functions and applications*, J. Amer. Math. Soc. 30 (2017), 67–157, DOI 10.1090/jams/857. Theorem 2.6.
4. K. Matomäki, M. Radziwiłł, T. Tao, J. Teräväinen, T. Ziegler, *Higher uniformity of bounded multiplicative functions in short intervals on average*, Ann. of Math. 197 (2023), 739–857. Theorem 1.10, printed p. 10.
5. L. Matthiesen, J. Teräväinen, M. Wang, *Quantitative asymptotics for polynomial patterns in the primes*, Mathematika 72 (2026), e70103, DOI 10.1112/mtk.70103. Theorem 1.2, Proposition 3.1, and the multivariate-extension remark after Theorem 1.1.
6. Y. Diao, *Liouville function, von Mangoldt function, and norm forms at random binary forms*, Glasgow Math. J. (2026), DOI 10.1017/S0017089526101074. Theorem 1.2, printed p. 2.
7. T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum Math. Pi 4 (2016), e8, DOI 10.1017/fmp.2016.6.
8. J. D. Lichtman, *Averages of the Möbius Function on Shifted Primes*, Q. J. Math. 73 (2022), 729–757, DOI 10.1093/qmath/haab054. Theorem 1.1.
9. J. Bourgain, A. Gamburd, P. Sarnak, *Affine linear sieve, expanders, and sum-product*, Invent. Math. 179 (2010), 559–644. Theorem 6.2.

No sibling independent-duplicate `RESULT.md` or `TRACE.md` was used. Parent Routes116–126 were read directly as required.

**Final status:** negative certificate. The primary literature contains powerful neighboring theorems, but the surviving Goldbach object is still an every-target coefficient-uniform fixed-fiber Möbius problem. Goldbach remains OPEN.
