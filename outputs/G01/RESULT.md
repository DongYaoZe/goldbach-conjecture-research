# G01 RESULT — 2025–2026 binary Goldbach major arcs

Date of audit: 2026-08-28

## Executive conclusion

**[open]** This audit found no proof of the binary Goldbach conjecture and no literature result that supplies pointwise positivity for every sufficiently large even integer.

The 2026 Bhowmik–Grimmelt paper gives two especially useful interfaces:

1. **Pintz finite-bad-zero major arcs.** After generalized-singular-series sparsity, a sufficient major-arc inequality is Bhowmik–Grimmelt (6.10)

   \[
   \sum_{(\rho_1,\chi_1),(\rho_2,\chi_2)\in\mathcal E}^{\prime}
   N^{\Re\rho_1+\Re\rho_2-2}<1-2\varepsilon.
   \]

   Pintz proves the needed strict bound only after partitioning integers by the conductors that divide a bounded multiple of \(N\) and **discarding** classes whose conductor lcm exceeds \(X^\vartheta\). Zhao's 2026 preprint strengthens the surviving single-modulus weighted-zero estimate and claims an exceptional-set exponent \(7/10\), but it still does not remove this all-\(N\) obstruction.

2. **Bhowmik–Grimmelt all-zero smoothed formula.** Proposition 7.5 is a fully explicit expansion in the zeros, but its error control is only

   \[
   \sum_{N\le X}|\Delta_{BG}(N;R)|^2
   \ll \bigl(X^{3-\vartheta}+X^{13/5}\bigr)(\log X)^5,
   \]

   not a pointwise bound. Thus the first missing inequality at this interface is a **uniform** estimate such as \(|\Delta_{BG}(N;R)|=o(N)\), or more economically a uniform bound smaller than the positive margin left by the main and secondary terms.

**[open]** Even if either major-arc pointwise obstruction were solved, a full Goldbach proof would still need pointwise minor-arc control. The presently quoted Vinogradov–Vaughan/Parseval estimate is mean-square and allows an exceptional set of order \(X/R+X^{3/5}\) (up to \(X^\varepsilon\) factors in the power-saving setup).

So the cleanest answer to “what is the first genuinely open inequality?” is:

> **Inside the Pintz/Bhowmik–Grimmelt power-major-arc reduction, the first explicit arithmetic gap is an all-even-\(N\), fixed-margin version of (6.10), without discarding the large conductor-lcm classes.**
>
> **If one starts instead from Bhowmik–Grimmelt Proposition 7.5, an even earlier analytic interface is the missing pointwise residual bound \(|\Delta_{BG}(N;R)|\ll cN\) (ideally \(o(N)\)) for every even \(N\).**

Neither statement is claimed here to be sufficient by itself for binary Goldbach; pointwise minor arcs remain downstream.

---

## 1. Primary 2025–2026 literature audited

### 1.1 Bhowmik–Grimmelt 2026

**[literature]** Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2, submitted 29 Jul 2026, revised 13 Aug 2026; comment: “Typographic errors corrected. To appear in Analysis Mathematica.”

- arXiv: https://arxiv.org/abs/2607.27282
- v2 HTML: https://arxiv.org/html/2607.27282v2
- arXiv DOI: 10.48550/arXiv.2607.27282

The paper explicitly says binary Goldbach remains unanswered. Its new Section 7 result is a smooth, all-zero explicit major-arc formula in mean square; Section 8 gives a new sparse-Hardy–Littlewood implication for exceptional zeros.

### 1.2 Zhao 2025–2026 preprint

**[literature]** (preprint claim; not independently re-proved in this audit) Genheng Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631v2, submitted 7 Nov 2025, revised 23 Jan 2026.

- arXiv: https://arxiv.org/abs/2511.05631
- v2 HTML: https://arxiv.org/html/2511.05631v2
- arXiv DOI: 10.48550/arXiv.2511.05631

Theorem 1.1 claims
\[
E(X)=O(X^{7/10}),
\]
with ineffective implied constant, corresponding to \(\delta=0.30\).

Caution: the later Bhowmik–Grimmelt v2 (13 Aug 2026), which is marked to appear in Analysis Mathematica, still presents Pintz's \(\delta=0.28\) as its explicit power-saving baseline and contains no Zhao citation in the version checked. I therefore do **not** promote \(7/10\) to a settled peer-reviewed baseline here.

### 1.3 Grimmelt–Teräväinen 2025–2026 related Fourier technology

**[literature]** Lasse Grimmelt and Joni Teräväinen, *The Exceptional Set in Goldbach's Problem with two Chen Primes*, arXiv:2508.16400v2, submitted 22 Aug 2025, revised 29 Jul 2026.

- arXiv: https://arxiv.org/abs/2508.16400
- arXiv DOI: 10.48550/arXiv.2508.16400

This is not a binary-Goldbach theorem, but Theorem 7.9 supplies a relevant power-saving Fourier approximation of primes by a Cramér rough-number model.

---

## 2. Foundational explicit formula imported by the 2026 papers

### Pintz Part I

**[literature]** János Pintz, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem*.

- arXiv:1804.05561, submitted 16 Apr 2018: https://arxiv.org/abs/1804.05561
- Acta Arithmetica 210 (2023), 53–94
- DOI: 10.4064/aa220728-31-3
- Published online: 7 Jun 2023

The publisher abstract explicitly describes an **approximative** major-arc formula, not necessarily an asymptotic, expressed using a bounded number of generalized exceptional zeros.

### Pintz Part II

**[literature]** János Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2.

- https://arxiv.org/abs/1804.09084
- arXiv DOI: 10.48550/arXiv.1804.09084

It proves, for sufficiently large \(X\), the power-saving exceptional-set bound \(E(X)<X^{0.72}\) (with the ineffectivity inherited by the method as described in the later survey).

---

## 3. Exact Bhowmik–Grimmelt/Pintz major-arc statements

Let
\[
r_2(N)=\sum_{n_1+n_2=N}\Lambda(n_1)\Lambda(n_2).
\]
The classical singular series is Bhowmik–Grimmelt (2.10)
\[
\mathfrak S(N)=\prod_p\left(1+\frac{c_p(N)}{(p-1)^2}\right).
\]
For even \(N\), equivalently
\[
\mathfrak S(N)=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}\ge 2C_2>0.
\]

**[proved_lemma]** Therefore local congruence factors do not create a zero main term for any even \(N\). This is only local/major-arc positivity; it does not imply \(r_2(N)>0\).

### 3.1 Generalized singular series

For primitive \(\chi_i\pmod{r_i}\), Bhowmik–Grimmelt (6.4) define
\[
\mathfrak S(\chi_1,\chi_2,N)
=\sum_{\substack{q\ge1\\[r_1,r_2]\mid q}}
\frac{\tau(\overline{\chi_1\chi_0^{(q)}})\tau(\overline{\chi_2\chi_0^{(q)}})}{\varphi(q)^2}
 c_{\chi_1\chi_2\chi_0^{(q)}}(N).
\]

**[literature]** Pintz's Main Lemma yields the sharp bound (6.5)
\[
|\mathfrak S(\chi_1,\chi_2,N)|\le \mathfrak S(N).
\]
For every sufficiently small \(\eta>0\), there is an integer \(C(\eta)\) such that (6.6)
\[
|\mathfrak S(\chi_1,\chi_2,N)|\le\eta
\]
unless all three conditions (6.7) hold:
\[
r_1\mid C(\eta)N,\qquad r_2\mid C(\eta)N,\qquad
\operatorname{cond}(\chi_1\overline{\chi_2})<\eta^{-3}.
\]

**[refuted]** The tempting inference “the generalized singular series inherits the positive sign of \(\mathfrak S(N)\)” is false. Bhowmik–Grimmelt (8.1) gives, when an exceptional real character \(\widetilde\chi\) of conductor \(\widetilde r\) satisfies \(\widetilde r\mid N\),
\[
\mathfrak S(\widetilde\chi,\widetilde\chi,N)
=\widetilde\chi(-1)\mathfrak S(N),
\]
so the secondary coefficient may have either sign.

### 3.2 Theorem 6.3: finite bad-zero formula

Define \(\mathcal E(H,T,R,X)\) by Bhowmik–Grimmelt (6.2)–(6.3): pairs \((\rho,\chi)\) where \(\chi\) is primitive, \(\operatorname{cond}(\chi)\le R\),
\[
\Re\rho\ge1-\frac{H}{\log X},\qquad |\Im\rho|\le T,
\]
with \(H,T\) sufficiently large fixed constants depending on \(\varepsilon\). A log-free density estimate makes this a finite set of size \(O(e^{2H})\).

**[literature]** Theorem 6.3 (Pintz, as recorded by Bhowmik–Grimmelt): if
\[
0<\varepsilon<\vartheta<\frac49-\varepsilon,\qquad R=X^\vartheta,
\]
then for **every even** \(N\in[X/2,X]\),
\[
E_{\mathfrak M}(N)=
\sum_{(\rho_1,\chi_1),(\rho_2,\chi_2)\in\mathcal E}
\mathfrak S(\chi_1,\chi_2,N)
\frac{\Gamma(\rho_1)\Gamma(\rho_2)}{\Gamma(\rho_1+\rho_2)}
N^{\rho_1+\rho_2-1}
+O\!\left(Xe^{-cH}+\frac{X}{\sqrt T}+X^{1-\varepsilon}\right).
\]
Equation (6.9) gives, for these near-1 zeros,
\[
\left|\frac{\Gamma(\rho_1)\Gamma(\rho_2)}{\Gamma(\rho_1+\rho_2)}\right|
\le1+O(1/\log X).
\]

Thus the dangerous terms really can be on the same scale as \(N\mathfrak S(N)\).

### 3.3 Where the exceptional set enters

Using (6.5)–(6.7), Bhowmik–Grimmelt state that the major-arc positivity problem reduces to (6.10):
\[
\sum{}' N^{\Re\rho_1+\Re\rho_2-2}<1-2\varepsilon,
\]
where \(\sum'\) is restricted to pairs satisfying (6.7).

For a conductor class with
\[
q=\operatorname{lcm}(\operatorname{cond}\chi:\chi\in R')\le X^\vartheta,
\]
this becomes (6.11)
\[
S_0=\sum{}'' q^{-(\delta_1+\delta_2)/\vartheta}<1-2\varepsilon,
\qquad \delta_k=1-\Re\rho_k,
\]
and (6.12) reduces it to
\[
S_0\le \sum_\nu S_\nu^2,
\qquad
S_\nu=\sum_{\rho\in\mathcal H_\nu}q^{-\delta/\vartheta}.
\]

**[literature]** Pintz proves a strict bound for \(\vartheta<0.28\) on the retained classes, but classes whose lcm \(q(R')>X^\vartheta\) are discarded; there are \(O(X^{1-\vartheta})\) integers in them. Combining with minor arcs yields the \(0.72\) exceptional-set exponent.

**[open] First major-arc pointwise inequality.** Remove the discard step and prove uniformly, for every sufficiently large even \(N\),
\[
\boxed{\sum{}'_N N^{-\delta_1-\delta_2}\le1-c}
\]
for some fixed \(c>0\) (with the precise bad-zero/conductor restrictions of the explicit formula). A signed estimate could in principle be weaker than this absolute-value criterion, but no favorable sign is available for free.

---

## 4. Zhao's 2026 claimed improvement and its exact relation to (6.11)

Write a near-1 zero for a single modulus \(q\) as
\[
1-\rho=\frac{\lambda+i\mu}{\log q}.
\]
Then the weight in (6.11) satisfies the exact identity
\[
q^{-\delta/\vartheta}=e^{-\lambda/\vartheta}.
\]

**[literature]** Zhao Theorem 1.2: let \(q,H\ge1\), \(c_0>0\), and let \(\{\mathcal K_i\}\) be pairwise disjoint sets of characters modulo \(q\). Set \(\mathcal Z_i=\mathcal Z(\mathcal K_i,H)\), and suppose within each class
\[
\max_{(\chi,\chi')\in\mathcal K_i^2}\operatorname{cond}(\bar\chi\chi')\le c_0^{-1},
\qquad
\min_{\rho\in\mathcal Z_i}\lambda\ge c_0.
\]
Then for \(q\ge q(H,c_0)\),
\[
\sum_i\left(\sum_{\rho\in\mathcal Z_i}e^{-(10/3)\lambda}\right)^2\le1-c_1,
\]
where \(c_1>0\) depends only on \(c_0\).

Zhao says Pintz had \(25/7\) in place of \(10/3\). Since
\[
\frac1{0.28}=\frac{25}{7},\qquad \frac1{0.30}=\frac{10}{3},
\]
the improvement is algebraically exactly what is needed to move the retained-class threshold from \(\vartheta<0.28\) to \(\vartheta<0.30\), hence from \(X^{0.72}\) to \(X^{0.70}\) exceptional-set size.

**[proved_lemma]** The exponent conversion above is an exact algebraic check.

**[open]** It does not make the estimate all-\(N\): the conductor-class/exceptions mechanism remains. I did not independently reproduce Zhao's numerical zero-density case analysis, and the later Bhowmik–Grimmelt v2 does not incorporate this preprint claim.

---

## 5. What Bhowmik–Grimmelt's “fully explicit formula” actually proves

Choose \(\phi\in C_c^\infty(1/5,4/5)\), \(\phi\ge0\), normalized by
\[
\int_0^1\phi(t)\phi(1-t)\,dt=1,
\]
and define
\[
r_\phi(N)=\sum_{n_1+n_2=N}\Lambda(n_1)\phi(n_1/N)\Lambda(n_2)\phi(n_2/N).
\]

### Smooth major-arc scale

**[literature]** Lemma 7.2 takes
\[
T_q=\eta Nq/R,\qquad 0<\eta\le1,\qquad 10R^2\le\eta N,
\]
and constructs a smooth Ramanujan major-arc weight whose Fourier transform is \(1+O(\eta^2)\) on the major arcs, with rapidly decaying separation errors.

**[literature]** Lemma 7.3, for \(R=X^\vartheta\), \(0<\vartheta<1/2\), gives only the second moment
\[
\sum_{N\le X}\left|r_\phi(N)-I_R(N)\right|^2
\ll (R^{-1}+X^{-2/5}+\eta^4)X^3(\log X)^5,
\]
where \(I_R(N)\) is the smoothed major-arc integral. With \(\eta=R^{-1/4}\), the constraint becomes \(R\le(X/10)^{4/9}\).

### All-zero character formula

**[literature]** Lemma 7.4 gives, for primitive \(\chi\) and smooth compactly supported \(\Psi\),
\[
\sum_{n\ge1}\Lambda(n)\chi(n)\Psi(n)
=\mathbf1_{\chi=\chi_0^{(1)}}\int\Psi
-\sum_\rho\int\Psi(t)t^{\rho-1}\,dt+O_A(S^{-A}),
\]
where the sum includes all trivial and nontrivial zeros and is explicitly stated to converge absolutely.

**[literature]** Proposition 7.5 then defines the pole–zero term \(\mathcal M(N;R)\) in (7.15) and zero–zero term \(\mathcal Z(N;R)\) in (7.16), and proves for \(0<\vartheta<4/9\)
\[
\boxed{
\sum_{N\le X}
|r_\phi(N)-N\mathfrak S(N)-\mathcal M(N;R)-\mathcal Z(N;R)|^2
\ll (X^{3-\vartheta}+X^{13/5})(\log X)^5.}
\]

Lemma 7.6 supplies the archimedean decay
\[
|I_q^\phi(N;\rho_1,\rho_2)|
\ll_A N^{\Re(\rho_1+\rho_2)-1}
\left(1+(|\Im\rho_1|+|\Im\rho_2|)T_q/N\right)^{-A},
\]
and the beta-type approximation (7.20) in the regime
\(|\Im(\rho_1+\rho_2)|T_q\le N\).

### The hidden-averaging barrier

Define
\[
\Delta_{BG}(N;R)=r_\phi(N)-N\mathfrak S(N)-\mathcal M(N;R)-\mathcal Z(N;R).
\]

**[proved_lemma]** Chebyshev applied to Proposition 7.5 gives, for fixed \(c>0\), at most
\[
O_c\!\left((X^{1-\vartheta}+X^{3/5})(\log X)^5\right)
\]
integers with \(|\Delta_{BG}(N;R)|\ge cX\). This is an exceptional-set statement, not a uniform bound.

**[refuted]** Proposition 7.5 cannot be upgraded merely by taking square roots: for one coefficient it would only give a vacuous scale as large as \(X^{13/10}\) from the \(X^{13/5}\) term.

**[open] First Section-7 pointwise interface.** One needs a new estimate of the form
\[
\boxed{|\Delta_{BG}(N;R)|\le c_0N\quad\text{for every sufficiently large even }N,}
\]
where \(c_0\) is below the positive margin after controlling \(\mathcal M+\mathcal Z\); the conceptually clean target is \(\Delta_{BG}(N;R)=o(N)\) uniformly.

This is not a consequence of the present second-moment argument.

---

## 6. Exceptional-zero sign test

**[literature]** Bhowmik–Grimmelt Proposition 8.1: let \(2/5\le\vartheta<4/9\), \(R=X^\vartheta\), and suppose a primitive real character \(\widetilde\chi\) of conductor \(\widetilde r\le R\) has a real zero \(\widetilde\beta=1-\widetilde\delta\) with \(0<\widetilde\delta<h/\log X\). Then, for every \(\varepsilon>0\) and all but \(O_\varepsilon(X^{3/5+\varepsilon})\) even \(N\in[X/2,X]\),
\[
\begin{aligned}
r_2(N)=&\ \mathfrak S(N)N
+\mathfrak S(\widetilde\chi,\widetilde\chi,N)
B(\widetilde\beta,\widetilde\beta)N^{2\widetilde\beta-1}\\
&+O(\mathfrak S(N)X(\widetilde\delta\log X)^{c'})
+O\!\left(\mathfrak S(N)N\frac{\widetilde r}{\varphi(\widetilde r)^2}\right)
+O(X^{1-\varepsilon_0}).
\end{aligned}
\]

When \(\widetilde r\mid N\), the secondary term is asymptotically \(\widetilde\chi(-1)\mathfrak S(N)N\) if the zero is extremely close to 1. It can therefore nearly double or nearly cancel the classical main term.

**[open]** Any proposed pointwise major-arc positivity argument must explicitly handle this sign, not merely bound the generalized series by the positive classical series.

---

## 7. Independent minor-arc blocker

Bhowmik–Grimmelt use
\[
r_2(N)=r_{\mathfrak M}(N)+r_{\mathfrak m}(N).
\]

**[literature]** Their Lemma 4.2, from Vinogradov–Vaughan and Parseval, says for \(R<X^{1/2-\varepsilon}\)
\[
\sum_{N\le X}|r_{\mathfrak m}(N)|^2
\ll (X^2/R+X^{8/5})X(\log X)^5.
\]
Consequently a strong pointwise minor-arc bound is obtained only outside an exceptional set. In Proposition 8.1 the quoted exceptional count is
\[
O_\varepsilon(X^{1+\varepsilon}/R+X^{3/5+\varepsilon}).
\]

**[open]** To prove Goldbach for every sufficiently large even \(N\), one needs a pointwise inequality preventing the minor-arc coefficient from cancelling the positive major-arc margin. Existing mean-square control does not do this.

This is logically independent of improving Pintz/Zhao weighted-zero constants.

---

## 8. Related Cramér-model Fourier approximation

**[literature]** Grimmelt–Teräväinen Theorem 7.9 assumes
\[
e^{\sqrt{\log N}}\le R^{40}\le P\le N^{1/5}.
\]
In the no-exceptional-zero case it constructs \(E\) with
\[
\|\Lambda^*-r_P-E\|_\infty^{\wedge}\ll NR^{-1/3}
\]
(7.21), plus a pointwise bound for \(E(n)\). The exceptional-zero case has the corrected model
\(r_P(1-n^{\widetilde\beta-1}\widetilde\chi)\) and a larger explicit Fourier error (7.23).

**[proved_lemma]** The parameter restriction implies \(R\le N^{1/200}\), so the displayed unexceptional Fourier error is at best about \(N^{599/600}\) at exponent level. This is far from the square-root-scale discrepancy that a naive convolution perturbation argument would need to yield a uniform \(o(N)\) error.

**[heuristic]** Structured frequency localization might lower that naive requirement, so \(N^{1/2}\) should be viewed as a benchmark for the crude norm argument, not a theorem saying every future approach must reach it.

---

## 9. Adversarial checklist

- **Hidden averaging — [refuted as proof route].** Proposition 7.5 and Lemma 4.2 are second-moment statements. They cannot be silently turned into all-\(N\) bounds.
- **Sign — [open].** Generalized singular series can be negative/complex; exceptional real characters exhibit a full-size sign explicitly.
- **Uniformity — [open].** The constants/quantifiers are tied to \(\vartheta<4/9\), fixed \(H,T\), or fixed \(H,c_0\) in Zhao. No audited theorem is uniform under arbitrary growth of those auxiliary parameters.
- **Parity — [open].** Positive local singular series does not solve the binary parity/global-cancellation problem.
- **Convergence — [literature].** The smoothed all-zero formula explicitly has absolute zero-sum convergence; Lemma 7.6 provides rapid height decay. No unsmoothed infinite zero-pair rearrangement beyond the stated theorems was assumed here.
- **Prime powers — [proved_lemma].** Since \(\Lambda\) counts higher prime powers, mere positivity of \(r_2\) need not immediately certify prime+prime. However a lower bound \(r_2(N)\ge cN\) does: representations involving at least one higher prime power contribute crudely only \(O(N^{1/2}(\log N)^2)\).
- **Finite exceptions/effectivity — [open].** Power-saving exceptional sets can still contain isolated arbitrarily large counterexamples. Pintz/Zhao bounds are not “eventually zero,” and ineffectivity prevents combining them with finite computation to close all integers.

---

## 10. Recommended next research target

**[open]** The most sharply formulated major-arc subproblem for a follow-up child is:

> Fix the Pintz bad-zero setup with \(R=X^\vartheta\). Can one prove, for every sufficiently large even \(N\in[X/2,X]\), a strict bound
> \[
> \sum{}'_N N^{-\delta_1-\delta_2}\le1-c
> \]
> with \(c>0\), using the special condition that both conductors divide \(C N\), **without grouping by a common lcm \(q\le X^\vartheta\) and discarding the classes with larger lcm**?

Possible directions to test, without assuming success:

- exploit the arithmetic of the fixed integer \(N\) more directly than the class-counting argument;
- search for signed cancellation in \(\mathfrak S(\chi_1,\chi_2,N)B(\rho_1,\rho_2)N^{i(\gamma_1+\gamma_2)}\) instead of the triangle-inequality majorant (6.10);
- determine whether Zhao's improved single-modulus inequality can be reformulated for a family of divisors of \(CN\) without passing to an lcm;
- separately pursue a genuinely pointwise minor-arc coefficient bound, because improving the major-arc zero sum alone cannot finish Goldbach.

No item above is a `candidate_breakthrough` yet.

---

## 11. Unresolved blockers

1. **[open]** Uniform all-\(N\) bad-zero weighted-pair bound replacing the exceptional-class step in (6.10)–(6.12).
2. **[open]** Uniform pointwise control of the Bhowmik–Grimmelt Section-7 residual, rather than its L2 norm.
3. **[open]** Pointwise minor-arc coefficient control with a margin below the major-arc contribution.
4. **[open]** Full sign-sensitive treatment of possible near-1 real zeros in a pointwise argument.
5. **[open]** Effectivity/finite-threshold closure if a future theorem is only “sufficiently large.”
6. **[literature/preprint-status]** Independent validation/publication status of Zhao's claimed \(E(X)=O(X^{7/10})\) improvement.

## Final status

**[open] Binary Goldbach remains unresolved.** G01 identifies exact current formulas and the earliest pointwise inequalities missing from the 2025–2026 major-arc frontier, without promoting an exceptional-set estimate or an averaged formula into an all-integers proof.
