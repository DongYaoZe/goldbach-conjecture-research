# G03 RESULT — Pintz-style exceptional sets and the individual-exception obstruction

## Bottom line

**[literature]** The strongest scholarly primary-source bound located in this audit is Genheng Zhao, arXiv:2511.05631v2 (23 Jan 2026), Theorem 1.1:

\[
E(X)=O(X^{7/10}),
\]

where \(E(X)\) is the number of even integers up to \(X\) that are not sums of two primes, and the implied constant is ineffective. This improves Pintz's 2018 \(E(X)<X^{0.72}\).

**[candidate_breakthrough]** A 18 Jul 2026 website-hosted, unrefereed manuscript by Lorenzo Schiavone claims \(E(X)\ll_\varepsilon X^{23/33+\varepsilon}\), where \(23/33\approx0.696969<0.7\). Its own landing page says that the analytic correspondence with Zhao and Pintz still requires independent specialist verification. I found no arXiv record or independent scholarly validation during this audit, so it is **not** used as the current dependable record.

**[refuted]** Pintz/Zhao arithmetic structure plus positivity of the *classical* singular series does **not** rule out every individual Goldbach exception. Two genuine almost-all/cardinality steps remain, and the generalized singular-series secondary terms can have the opposite sign from the classical main term.

No proof or disproof of the binary Goldbach conjecture is obtained here.

---

## 1. Current exponent and how Zhao improves Pintz

### Pintz 2018

**[literature]** János Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2 (24 Apr 2018), Theorem 1:

\[
E(X)<X^{0.72}
\]

for all sufficiently large \(X\), with ineffective threshold.

Pintz's reduction chooses a major-arc/conductor scale \(P\asymp X^\vartheta\). Two sources of discarded integers have the natural size \(X^{1-\vartheta}\):

1. the minor-arc estimate is pointwise small except for \(O((X/P)\log^{10}X)\) values;
2. conductor classes with lcm \(q>X^\vartheta\) are discarded by divisibility counting.

For retained classes \(q\le X^\vartheta\), the major-arc problem becomes a weighted zero-sum problem modulo one \(q\), with weight exponent \(A=1/\vartheta\). Pintz's numerical zero analysis corresponds to \(A=25/7\), i.e.

\[
\vartheta=\frac{7}{25}=0.28,
\qquad
1-\vartheta=\frac{18}{25}=0.72.
\]

### Zhao 2026 v2

**[literature]** Genheng Zhao, *The exceptional set of Goldbach problem and Linnik’s constant*, arXiv:2511.05631v2 (23 Jan 2026), Theorem 1.1:

\[
E(X)=O(X^{7/10}),
\]

ineffectively.

**[literature]** Zhao Theorem 1.2 proves, under the single-modulus character-class hypotheses inherited from Pintz's reduction,

\[
\sum_i\left(\sum_{\rho\in\mathcal Z_i}e^{-(10/3)\lambda}\right)^2\le 1-c_1.
\]

Zhao explicitly notes that Pintz had \(25/7\) in place of \(10/3\).

**[proved_lemma]** Since \(A=1/\vartheta\), Zhao's \(A=10/3\) corresponds to

\[
\vartheta=\frac{3}{10},
\qquad
1-\vartheta=\frac{7}{10}.
\]

This explains the exponent in Zhao Theorem 1.1 within the Pintz architecture.

### Status qualification

**[literature]** Zhao v2 is an arXiv preprint. I did not locate a peer-reviewed publication for this result. Thus the precise conclusion of this audit is:

> The sharpest **scholarly primary-preprint theorem statement located** is Zhao's \(E(X)=O(X^{7/10})\).

It should not be silently described as a peer-reviewed published record.

---

## 2. The arithmetic structure exposed by Pintz's explicit formula

Let \(N\in[X/2,X]\) be even. Pintz keeps near-\(1\) zeros of primitive Dirichlet \(L\)-functions explicitly in the major-arc formula. Their coefficients are generalized singular series

\[
\mathfrak S(\chi_1,\chi_2,N).
\]

The cleanest current statement is in Bhowmik–Grimmelt 2026, equations (6.6)–(6.7), restating Pintz's structural input.

**[literature]** For every sufficiently small \(\eta>0\), there is a fixed integer \(C(\eta)\) such that

\[
|\mathfrak S(\chi_1,\chi_2,N)|\le \eta
\]

unless all three conditions hold:

\[
r_1\mid C(\eta)N,
\qquad
r_2\mid C(\eta)N,
\qquad
\operatorname{cond}(\chi_1\overline{\chi_2})<\eta^{-3},
\]

where \(r_i=\operatorname{cond}(\chi_i)\).

So a **non-negligible major-arc zero pair** has very rigid arithmetic support:

- both bad character conductors divide a bounded multiple of \(N\);
- the two characters differ only by a bounded-conductor twist.

Pintz then partitions \(N\) according to the subset \(R'\) of generalized exceptional characters whose conductors divide \(C_1(\varepsilon)N\), and defines

\[
q(R')=\operatorname{lcm}(\operatorname{cond}\chi:\chi\in R').
\]

**[proved_lemma]** Because each conductor in \(R'\) divides the same integer \(C_1N\),

\[
q(R')\mid C_1N.
\]

Equivalently,

\[
\frac{q(R')}{\gcd(q(R'),C_1)}\mid N.
\]

Thus a class with \(q>X^\vartheta\) forces \(N\) to be a multiple of a divisor \(>X^\vartheta/C_1\), and a fixed such class contains only

\[
O(C_1X/q)=O(X^{1-\vartheta})
\]

integers in the scale \(N\asymp X\).

**[literature]** This is exactly why Pintz can *discard* the classes \(q>X^\vartheta\). The number of relevant generalized exceptional characters, hence the number of classes, is bounded after the auxiliary parameters are fixed.

At Zhao's improved value \(\vartheta=3/10\), the structural dichotomy is therefore:

- \(q\le X^{3/10}\): the retained single-modulus zero packet is controlled by Zhao's weighted-zero gap;
- \(q>X^{3/10}\): the class is not proved empty; it is merely small because \(q\mid C_1N\), contributing \(O(X^{7/10})\) possible \(N\)'s overall.

### Important qualification: this is not a universal structure theorem for every exception

**[open]** One must not conclude that every hypothetical Goldbach exception automatically satisfies \(q\mid C_1N\) for a large bad \(q\). The Pintz/Zhao proof also has a separate set of minor-arc outliers. The divisibility structure describes the surviving **major-arc obstruction** after the generalized singular-series reduction.

A correct statement is:

> **[proved_lemma]** Within the Pintz–Zhao proof architecture, for sufficiently large \(X\), an even \(N\asymp X\) that is outside the minor-arc exceptional set and still survives the major-arc argument must lie in a large-lcm conductor class, with \(q>X^{3/10}\) and \(q\mid C_1N\) (up to the fixed \(C_1\)).

That is strong arithmetic sparsity, but not an individual contradiction.

---

## 3. Why classical singular-series positivity does not close the argument

For even \(N\), the Hardy–Littlewood singular series is

\[
\mathfrak S(N)
=2\prod_{\substack{p\ge3\\p\nmid N}}
\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p\ge3\\p\mid N}}
\left(1+\frac1{p-1}\right),
\]

and is bounded away from \(0\).

It is tempting to try:

> `positive singular series` + `restricted bad conductors` 
> \(\Longrightarrow\) `positive representation count for each N`.

That implication is false with the present inputs.

### 3.1 Sign obstruction

Pintz's major-arc formula is not only the positive pole-pole term \(\mathfrak S(N)N\). It contains secondary terms from near-\(1\) Dirichlet zeros, with generalized singular-series coefficients.

**[literature]** Bhowmik–Grimmelt equation (8.1) gives an especially transparent case. For a primitive real exceptional character \(\widetilde\chi\) of conductor \(\widetilde r\), when \(\widetilde r\mid N\),

\[
\mathfrak S(\widetilde\chi,\widetilde\chi,N)
=\widetilde\chi(-1)\mathfrak S(N).
\]

If \(\widetilde\chi(-1)=-1\), its secondary term has the opposite sign. If the associated real zero \(\widetilde\beta\) is very close to \(1\), its size contains \(N^{2\widetilde\beta-1}\asymp N\), so it can live on the same scale as the positive main term.

**[refuted]** Therefore

\[
\mathfrak S(N)>0
\]

does **not** imply positivity of the full major-arc expression. Pintz 2018 explicitly identifies the possibility \(\mathfrak S(\chi_1,\chi_1,N)=-\mathfrak S(N)\) as a reason the naive positive lower bound can break down in the Siegel-zero case.

### 3.2 Large-\(q\) classes are counted, not eliminated

**[literature]** The proof deletes \(q>X^\vartheta\) classes because each has \(O(X^{1-\vartheta})\) elements.

**[refuted]** A bound on the number of members of a class cannot imply that the class is empty. At Zhao's \(\vartheta=3/10\), this is exactly an \(O(X^{7/10})\) exceptional-set contribution.

### 3.3 Minor arcs are almost-all, not pointwise for every \(N\)

**[literature]** Pintz's equation (2.6) controls the minor-arc term for all but

\[
O\!\left(\frac XP\log^{10}X\right)
\]

values. Bhowmik–Grimmelt's exposition similarly displays minor-arc exceptional sets in its variants.

**[refuted]** This leaves another set that is small in cardinality but not known empty. An individual hypothetical Goldbach exception can fall into this bucket without being forced into the major-arc bad-modulus structure.

---

## 4. What would be needed to turn this route into an individual theorem?

The present audit isolates three missing pointwise ingredients.

1. **[open] Pointwise minor arcs.** Replace the almost-all minor-arc estimate by a bound sufficiently small for every relevant even \(N\), or by another argument that covers every remaining minor-arc outlier.
2. **[open] Eliminate rather than count large bad-modulus classes.** Show that \(q>X^{3/10}\), \(q\mid C_1N\), with \(q\) built from the relevant exceptional-character conductors, cannot occur for a Goldbach exception; merely proving there are \(O(X^{7/10})\) such \(N\) is not enough.
3. **[open] Signed zero-term control.** Obtain a pointwise lower bound on the complete explicit formula, including generalized singular-series secondary terms, strong enough to survive possible near-\(1\) real zeros. Classical \(\mathfrak S(N)>0\) alone does not supply this.

A genuine advance on one of these could be valuable even without proving Goldbach. In particular, a theorem converting the large-lcm divisibility condition into impossibility, rather than sparsity, would directly attack one of the two places where Pintz/Zhao currently spend exceptional-set cardinality.

---

## 5. Stress-test checklist

- **Hidden averaging — [open].** Present in the minor-arc exceptional set and in deletion/counting of large-\(q\) conductor classes.
- **Parity — [proved_lemma].** All positivity claims used are restricted to even \(N\), as required.
- **Uniformity — [open].** Zhao's bound is ineffective; Theorem 1.2 has a threshold \(q\ge q(H,c_0)\). No explicit finite cutoff is produced here.
- **Sign — [refuted].** Generalized singular-series terms can oppose the pole-pole term; the exceptional-real-character formula gives an explicit \(\pm\mathfrak S(N)\) identity.
- **Convergence — [literature].** The standard classical singular series is a convergent positive Euler product for even \(N\); generalized explicit-formula facts are imported from Pintz rather than re-proved.
- **Finite exceptions — [open].** Exceptional-set asymptotics do not imply emptiness, and ineffectivity prevents a finite exhaustive closure from these theorems alone.
- **Prime versus weighted formulations — [proved_lemma].** No step here promotes an averaged/von-Mangoldt statement to an individual prime representation without the literature's own error control.

---

## 6. Primary sources

1. **Genheng Zhao**, *The exceptional set of Goldbach problem and Linnik’s constant*, arXiv:2511.05631v2 [math.NT], revised **23 Jan 2026**. Theorems **1.1** and **1.2**.  
   URL: https://arxiv.org/abs/2511.05631  
   Versioned HTML: https://arxiv.org/html/2511.05631v2  
   DOI: https://doi.org/10.48550/arXiv.2511.05631

2. **János Pintz**, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2, submitted **24 Apr 2018**. Theorem **1**; Section 2, Theorem **A**, equations **(2.6), (2.10)–(2.13), (2.26)–(2.34)**.  
   URL: https://arxiv.org/abs/1804.09084  
   Versioned HTML: https://arxiv.org/html/1804.09084v2  
   DOI: https://doi.org/10.48550/arXiv.1804.09084

3. **János Pintz**, *A new explicit formula in the additive theory of primes with applications I. The explicit formula for the Goldbach problem and the Generalized Twin Prime Problem*, **Acta Arithmetica 210 (2023), 53–94**, published online **7 Jun 2023**.  
   DOI: https://doi.org/10.4064/aa220728-31-3  
   arXiv:1804.05561.

4. **Gautami Bhowmik and Lasse Grimmelt**, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 [math.NT], revised **13 Aug 2026**, stated as to appear in *Analysis Mathematica*. See Section **6**, equations **(6.6)–(6.7)**, Theorem **6.3**, Proposition **6.4**, and Section **8**, equation **(8.1)**, Proposition **8.1**, Theorem **8.2**.  
   URL: https://arxiv.org/abs/2607.27282  
   Versioned HTML: https://arxiv.org/html/2607.27282v2  
   DOI: https://doi.org/10.48550/arXiv.2607.27282

5. **Lorenzo Schiavone**, *A computer-assisted 23/33 + ε bound for the exceptional set in the binary Goldbach problem*, **18 Jul 2026**, unrefereed website-hosted manuscript.  
   URL: https://goldbach-nine.vercel.app/  
   **Status in this audit:** [candidate_breakthrough], not accepted as a dependable literature theorem because the source itself identifies unverified analytic correspondence as its principal review boundary.

---

## 7. Final claim-status summary

- **[literature]** Zhao v2: \(E(X)=O(X^{7/10})\), ineffective — strongest dependable scholarly primary-preprint bound located.
- **[proved_lemma]** In a fixed dangerous conductor class, \(q=\operatorname{lcm}(r_i)\mid C_1N\); if \(q>X^{3/10}\), divisibility alone yields \(O(X^{7/10})\) candidates in that class.
- **[literature]** Significant generalized-singular-series pairs require their conductors to divide a bounded multiple of \(N\) and their quotient character to have bounded conductor.
- **[refuted]** Positivity of the classical singular series does not imply positivity of the complete major-arc formula.
- **[refuted]** Small exceptional-set cardinality does not rule out an individual exception.
- **[open]** Pointwise minor-arc control and elimination of large-\(q\) classes remain missing.
- **[candidate_breakthrough]** The claimed \(23/33+\varepsilon\) exponent is numerically stronger but not independently validated enough to replace Zhao in this audit.
- **[open]** Binary Goldbach remains unresolved by this route.
