# G503 PROVISIONAL — independent primary-source audit before reading G486

Status: **PRE-G486 SOURCE-LEVEL DERIVATION. Goldbach OPEN.**

This file was written before reading `outputs/G486/RESULT.md` or `outputs/G486/TRACE.md`.

## Primary source actually read

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013).

Local primary copies inspected directly:

- `outputs/G483/sources/irving1301.6372.pdf`, SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`;
- extracted author TeX `outputs/G483/sources/irving-src/kloost_paper2.tex`, SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

I independently read the statement and proof of Irving Theorem 1.3 (the fixed-positive-numerator theorem, labelled `thm2` in the author TeX), Lemma 3.2 (`typeiinomax`), Lemma 3.4 (`typei`), and the Vaughan decomposition passage immediately preceding the theorem proofs.

The printed theorem is

\[
\sum_{q\sim Q}|S_q(a;x)|
\ll_\epsilon
\left(1+\frac{a}{xQ}\right)^{1/2}
\left(Q^{1/2}x^{11/8}+Q^{7/6}x^{2/3}\right)(aQ)^\epsilon,
\]

for fixed integer \(a>0\) and \(Q^{1/2}\le x\le Q^{4/3}\).

## Fixed positive cofactor theorem obtained by rerunning the proof

For a fixed integer \(r\ge1\), define the prime reciprocal sum

\[
S_{q,r}(a;X)
=
\sum_{p\sim X\atop (rp,q)=1}e_q(a\overline{rp}).
\]

The source proof can be rerun with the factor \(r\) kept inside the reciprocal denominator. The crucial point is to count the original Vaughan divisor variable, not to replace its sparse \(r\)-multiple support by a dense interval.

### Type II

For a Vaughan Type-II block \(LM\asymp X\), set

\[
W_{r,a,q}
=
\sum_{l\sim L,m\sim M\atop (rlm,q)=1}
\alpha_l\beta_m e_q(a\overline{rlm}),
\qquad |\alpha_l|,|\beta_m|\le1.
\]

Fixing \(l\), applying Cauchy, expanding in \(m_1,m_2\), and applying additive reciprocity exactly as Irving does changes the reciprocal Weil modulus from \(lm_1m_2\) to

\[
c=rlm_1m_2.
\]

The Archimedean derivative factor becomes

\[
1+\frac{a}{rLMQ}=1+\frac{a}{rXQ}.
\]

In the coprime-to-numerator stage, the diagonal remains \(QM\). The Weil square-root contribution becomes

\[
r^{1/2}L^{1/2}M^3,
\]

while the gcd average

\[
\sum_{m_1\sim M}\sum_{0<h\ll M}(h,rlm_1^2)
\]

is still \(\ll M^2(rlM)^\epsilon\); there is no fixed power of \(r\) from this term. The branch \(rLM^2\ge Q^2\) is already dominated by the trivial estimate, exactly as in Irving's original proof.

Therefore

\[
\sum_{q\sim Q}|W_{r,a,q}|
\ll_\epsilon
\left(1+\frac{a}{rXQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}r^{1/4}L^{5/4}M^{3/2}
\right)(arQ)^\epsilon.
\tag{P1}
\]

This is a literal proof-level extension of Irving 3.2. Importantly, the first term has no positive power of \(r\).

### Type I and the `beta_m=1` guardrail

Irving's Type-I lemma requires the long-variable coefficient to be literally \(\beta_m=1\). Therefore the fixed cofactor must not be encoded as a sparse weight on the \(m\)-variable.

Instead keep the original short Vaughan variable \(l\) and write the phase directly as \(e_q(a\overline{rlm})\). For fixed \(l\), the inner \(m\)-sum is exactly the same short Kloosterman sum as in Irving 3.4, with numerator \(a\overline{rl}\); since \((rl,q)=1\), its gcd with \(q\) is \((a,q)\). Thus the proof gives

\[
\sum_{q\sim Q}|W^{I}_{r,a,q}|
\ll_\epsilon
(LM+Q^{3/2}L)(arQ)^\epsilon,
\tag{P2}
\]

with **no fixed-power \(r\) loss**. Equivalently, if one formally writes \(l'=rl\), the coefficient on \(l'\) is supported only on multiples of \(r\), and Irving's proof sums only over that sparse support. Replacing it by all \(l'\sim rL\) is an unnecessary lossy enlargement.

### Common factors with the numerator

If \(g=(a,r)\), then for every theorem modulus \(q\) with \((q,r)=1\),

\[
a\overline{rlm}
\equiv
\frac ag\,\overline{(r/g)lm}
\pmod q.
\]

Hence common factors of \(a\) and \(r\) cancel exactly before the Irving argument. The remaining common factors of \(a/g\) with \(l,m\) are handled by Irving's own final divisor decomposition; this costs only \((ar)^\epsilon\), not a fixed power.

### Vaughan parameter and fixed-r theorem

The prime variable has size \(X\). Irving's standard decomposition uses \(U=V\le X^{1/3}\), Type I for \(L\le U\), and Type II for \(U\le L\le X/U\). In the present Route205/213 geometry \(X<Q\), so the admissible choice is

\[
U=Q^{-1/3}X^{2/3}.
\]

It satisfies \(1\le U\le X^{1/3}\) whenever \(X\ge Q^{1/2}\).

Using (P1), orienting Type II with \(L\ge X^{1/2}\), and using (P2), the proof yields

\[
\boxed{
\sum_{q\sim Q}|S_{q,r}(a;X)|
\ll_\epsilon
\left(1+\frac{a}{rXQ}\right)^{1/2}
\left(
Q^{7/6}X^{2/3}
+Q^{1/2}r^{1/4}X^{11/8}
\right)(arQ)^\epsilon.
}
\tag{P3}
\]

This remains source-legal for \(Q^{1/2}\le X\le Q^{4/3}\). The upper range is automatic in the Route213 regime.

## Route205/213 insertion

Use

\[
Q=P=N^\beta,
\qquad r\asymp R=N^\rho,
\qquad X\asymp N^{1/2-\rho},
\qquad 9/16<\beta<7/12,
\qquad 0\le\rho\le 2\beta-1.
\]

The source-range condition \(X\ge P^{1/2}\) is

\[
\rho\le\frac{1-\beta}{2},
\]

which is automatic on \(\rho\le2\beta-1\) because \(\beta<3/5\).

For one nonzero Route125 material frequency, \(a=|Nh|\) and \(|h|\ll H(\log N)^C\), with \(H=N^{\beta-1/2}\). Since \(rXP\asymp N^{1/2}P\),

\[
\left(1+\frac{a}{rXP}\right)^{1/2}
\ll (\log N)^{O(1)}.
\]

The material-frequency count cancels the inherited \(H^{-1}\) Poisson factor exactly as in Route205. Fixing a dyadic residual shell and restoring the \(r\)-family by absolute values costs \(R=N^\rho\). The two restored exponents from (P3) are therefore

\[
F_1
=
\rho+\frac{7\beta}{6}+\frac23\left(\frac12-\rho\right)
=
\boxed{\frac{7\beta}{6}+\frac13+\frac\rho3},
\tag{P4}
\]

and

\[
F_2
=
\rho+\frac\beta2+\frac\rho4+\frac{11}{8}\left(\frac12-\rho\right)
=
\boxed{\frac\beta2+\frac{11}{16}-\frac\rho8}.
\tag{P5}
\]

Throughout \(\beta<7/12\) and \(\rho\ge0\), the second branch already has a fixed power saving. The first branch is decisive:

\[
F_1<1
\iff
\boxed{7\beta+2\rho<4}.
\]

Thus the maximal strict fixed-power region produced by this proof-level positive-cofactor Irving insertion is

\[
\boxed{
\frac{9}{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{2}.
}
\tag{P6}
\]

The Route213 ambient bound \(\rho\le2\beta-1\) is weaker than (P6) throughout this beta interval.

## Prime powers, weights, and component guardrails

- Replacing the prime indicator by \(\Lambda\) introduces prime powers. For fixed \(r\), their modulus-averaged contribution is \(\ll P X^{1/2}N^{o(1)}\); after restoring \(R\) this has exponent \(\beta+1/4+\rho/2<1\) throughout the full Route213 strip.
- The physical condition \(q_{phys}=rp\asymp N^{1/2}\) gives, for each fixed \(r\), a dyadic interval for \(p=q_{phys}/r\). Its endpoints and smooth weights vary with \(r\) only by bounded variation; partial summation costs at most \(N^{o(1)}\).
- The reciprocity correction \(e(a/(rpn))\) depends on both the theorem modulus \(n\sim P\) and the prime variable. On material frequencies its scaled derivatives are polylogarithmic because \(|a|\ll rXP(\log N)^C\). Two-variable Abel/tensor separation therefore removes it before theorem use at \(N^{o(1)}\) cost, preserving coefficient independence from \(n\).
- Negative material frequencies are conjugate to positive numerator. The zero frequency \(h=0\) is outside Irving Theorem 1.3 and remains in the pre-existing zero/principal ledger.
- Principal/nonprimitive theorem moduli are allowed by Irving's proof. If desired, the subfamily \(n\mid a\) has only \(N^{o(1)}\) moduli and is trivially negligible after the physical family restoration.
- Every `epsilon`, divisor, Vaughan-coefficient, smooth-separation, and dyadic-partition loss is subpower. Therefore only strict fixed-positive margins in (P6) are certified. Equality and moving logarithmic collars are not.

## Pre-G486 verdict

**PROVISIONAL PASS for the positive-cofactor proof mechanism, but with a potentially larger source-legal region than a dense-support application would show:**

\[
9/16<\beta<4/7,
\qquad 0\le\rho<(4-7\beta)/2.
\]

The next step is to read G486 and locate whether it kept the sparse Type-I/Type-II support exactly or paid an avoidable factor of \(r\).
