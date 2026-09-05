# Route444 — buffered asymmetric Vaughan reduction for the physical U1 packet

Date: 2026-09-05. Status: NEW COMPONENT REDUCTION PROVED FROM THE DECLARED INPUTS; THE SURVIVING RECIPROCAL COVARIANCE IS OPEN.

This parent continuation does not claim an independent blind audit or a proof of binary Goldbach. It starts at the accepted G1043 pre-Cauchy packet and changes its decomposition before any new positive covariance bound.

## 1. Main result

Fix a compact \(K\Subset(9/16,7/12)\), a fixed even target \(N\), and
\[
\beta\in K,\qquad P=N^\beta,\quad Q=N^{1/2},\quad H=P/Q.
\]
Assume the physical one-count, coefficient separation and restoration inputs listed in section 2.

For any fixed
\[
0<\eta\le1/36,\qquad
Z=N^{1/12+\eta},\qquad R=N^{1/6-2\eta},
\tag{1}
\]
the physical pre-Cauchy packet equals a finite separated superposition of genuine prime/divisor-coefficient packets
\[
\frac1H\sum_{q\in\mathcal Q_{\rm phys}}\sum_{h\ne0}
c(q,h)
\sum_{\substack{p>R,\ p\ {\rm prime}\\m>Z,\ pm\asymp P\\(pm,q)=1}}
(\log p)\,b_Z(m)\,w(p,m)\,
e_q(Nh\overline{pm}),
\tag{2}
\]
plus a total error
\[
O_K\bigl(N^{1-\eta+o(1)}\bigr).
\tag{3}
\]
Here the physical coefficients, separated one-variable weights and their inherited superposition are retained, and
\[
b_Z(m)=(\mu_{>Z}*\mathbf1)(m)
=-\sum_{\substack{d\mid m\\d\le Z}}\mu(d)
\quad(m>Z).
\tag{4}
\]

After orienting a dyadic atom by \(U\le V,\ UV\asymp P\), all survivors satisfy
\[
U\ge Z,\quad U\le P^{1/2},\qquad
V\ll QN^{-\eta},\qquad U/H\gg N^\eta.
\tag{5}
\]
Consequently, after the inherited truncation \(0<|h|\le H(\log N)^B\), every reduced fraction
\[
h/u=a/b,\qquad (a,b)=1,\quad b>0
\]
has
\[
b\ge N^{\eta-o(1)}.
\tag{6}
\]
Nonzero integer ratios and all subpower-denominator ratios are absent from the support.

When the prime \(p\) is the short variable \(u\), its ratio map is injective after the standard good-target-gcd restriction. This does not make the remaining reciprocal covariance small: the complete operator bound is still neutral.

A convenient balanced choice is
\[
\eta=1/36,\quad Z=R=N^{1/9},
\]
for which the deleted error is \(N^{35/36+o(1)}\). For a larger lower cutoff on the actual prime one can use
\[
\eta=1/72,\quad Z=N^{7/72},\quad R=N^{5/36},
\]
at error \(N^{71/72+o(1)}\). These are proved parameter choices, not optimized Goldbach representation exponents.

## 2. Inputs and what is new

The inherited inputs are:

- G857/G858/G912: one physical copy and fixed-depth Abel/Stieltjes/Fourier separation, with no arbitrary discrete selector on the hard variable outside the reciprocal kernel.
- G923/G981/G1043: the pre-split packet, fixed-target sign chronology, \(H^{-1}\) normalization, rapid \(h\)-decay, modular ratio lifting on compact strict cells, and the exact complete Kloosterman norm.
- The source Type-I estimate of [Irving, *Average Bounds for Kloosterman Sums Over Primes*](https://arxiv.org/abs/1301.6372), section 3. The local primary TeX was read directly, including lines 312--329 on the full Vaughan ranges.
- The standard divisor bound absorbs the fixed-depth coefficient and restoration growth in \(N^{o(1)}\).

The new deductions are the asymmetric cutoff family (1), keeping the entire Type-I range out of the missing covariance theorem, support buffer (5)--(6), injectivity on short prime-power support, removal of both proper-prime-power orientations, and the exact arithmetic support description of \(b_Z\).

All these statements are about descendants of the physical reciprocal packet. They do not assert that the factorized variable \(pm\) remains prime term by term; the equality is supplied by Vaughan's identity.

## 3. Exact identity with two different cutoffs

Let \(L_{\le R}(n)=\Lambda(n)1_{n\le R}\), and similarly define \(\mu_{\le Z}\). Then
\[
\Lambda
=\mu_{\le Z}*\log
-\mu_{\le Z}*\mathbf1*L_{\le R}
+L_{\le R}
+(\mu_{>Z}*\mathbf1)*L_{>R}.
\tag{7}
\]
Indeed \(\log=\mathbf1*\Lambda\) and
\[
\mu_{>Z}*\mathbf1
=\delta_1-\mu_{\le Z}*\mathbf1.
\]
Substituting these identities proves (7) by associativity of finite divisor sums.

The first Type-I short factor is at most \(Z\); the second is at most \(ZR\). The term \(L_{\le R}\) is absent from the hard dyadic interval \(n\asymp P\) for sufficiently large \(N\). The last term is the genuine Type-II term, with one factor above \(R\) carrying \(\Lambda\), and the other above \(Z\) carrying (4).

The usual reclassification of intermediate Type-I lengths as Type II is unnecessary here. We bound every Type-I length through \(ZR\) by the elementary source estimate.

## 4. Full Type-I deletion with the growing fixed numerator

For \(a=Nh\ne0\), Irving's pointwise Type-I estimate, with harmless logarithmic weights restored by partial summation, has the shape
\[
|W_{a,q}(D,M)|
\ll \left((a,q)(DM/q+D)+q^{1/2}D\right)N^{o(1)}.
\tag{8}
\]
The elementary bound
\[
\sum_{q\asymp Q}(a,q)\ll Q\,\tau(|a|)
\]
follows by summing divisors of \(a\). It is valid uniformly for our polynomially growing \(a\). Thus, since \(DM\asymp P\),
\[
\sum_{q\asymp Q}|W_{a,q}|
\ll \bigl(P+Q^{3/2}D\bigr)N^{o(1)}.
\tag{9}
\]
The normalized \(h\)-sum and the physical coefficient weights cost \(N^{o(1)}\) by the declared inputs. With \(D\le ZR=N^{1/4-\eta}\), this is
\[
N^{1-\eta+o(1)}.
\tag{10}
\]
No cancellation in the physical \(q\) coefficient is spent in the surviving Type-II packet by this deletion.

## 5. Support buffer and denominator lower bound

The exponents in (1) obey
\[
1/6-2\eta\ge1/12+\eta
\]
precisely because \(\eta\le1/36\). Thus both genuine Type-II variables exceed \(Z\). As \(\beta<7/12\),
\[
Z/H=N^{7/12+\eta-\beta}\ge N^\eta,
\]
and
\[
V/Q\ll P/(ZQ)=H/Z\le N^{-\eta}.
\]
This proves (5). In particular \(|h|<u\) for all retained \(h\) and all sufficiently large \(N\).

If \(h/u=a/b\) in lowest terms, then
\[
b=\frac{u}{(|h|,u)}\ge\frac{u}{|h|}
\gg N^\eta(\log N)^{-B},
\]
which proves (6). This exclusion is purely support geometry, not an estimate of a signed sum.

## 6. Good-gcd lifting and exact prime-power injectivity

Discard \(q\) with \((N,q)>N^{1/8}\) by the inherited divisor-sparse argument. There are at most \(QN^{-1/8+o(1)}\) such moduli. Their trivial restored contribution is
\[
QP\,N^{-1/8+o(1)}
=N^{\beta+3/8+o(1)}
\le N^{23/24+o(1)}.
\tag{11}
\]

For the remaining \(q\), put \(d=(N,q)\). A ratio collision
\[
Nh_1\bar u_1\equiv Nh_2\bar u_2\pmod q
\]
implies
\[
q/d\mid h_1u_2-h_2u_1.
\]
Writing \(H_*=H(\log N)^B\), the absolute difference is less than \(4H_*U\). On a compact strict cell,
\[
4H_*U\le4H_*P^{1/2}
=N^{3\beta/2-1/2+o(1)}
=o(N^{3/8})\ll q/d.
\]
Therefore the congruence lifts to equality over the integers.

Now restrict \(u\) to prime powers in one half-open dyadic interval \([U,2U)\). Two unequal prime powers of the same prime cannot both occur, because their ratio is at least 2. Two unequal surviving powers therefore have different prime bases and are coprime. If
\[
h_1u_2=h_2u_1,\qquad u_1\ne u_2,
\]
then \(u_1\mid h_1\), contradicting \(0<|h_1|<u_1\). Equal \(u\) forces equal \(h\). Thus the modular ratio map is injective on this support.

The restriction is essential: arbitrary composite integers can have a collision such as \(2/10=3/15\), even though both numerators are smaller than their denominators.

## 7. Delete proper powers when Lambda is short

There are \(O(U^{1/2}\log U)\) proper prime powers \(u\in[U,2U)\). Injectivity gives
\[
\|\Gamma_{\rm pp}\|_2^2
\ll HU^{1/2}N^{o(1)}.
\tag{12}
\]
The complementary Fourier vector satisfies Parseval:
\[
\|\widehat B\|_2^2\ll qV N^{o(1)}.
\tag{13}
\]
The exact completion formula has factor \(1/(Hq)\), and the complete Kloosterman matrix has norm \(q\). Hence
\[
|T_{q,\rm pp}|
\ll H^{-1}(HU^{1/2})^{1/2}(qV)^{1/2}N^{o(1)}
\ll qU^{-1/4}N^{o(1)},
\tag{14}
\]
using \(UV\asymp P=HQ\) and \(q\asymp Q\).

The short Lambda variable exceeds \(R\), so the restored contribution is at most
\[
NR^{-1/4}N^{o(1)}.
\]
But
\[
(1/6-2\eta)/4\ge\eta
\]
for \(\eta\le1/36\). Thus (14) fits the error (3).

## 8. Delete proper powers when Lambda is long

If the Lambda variable is \(v\asymp V\ge P^{1/2}\), a direct count is sufficient:
\[
|T_{q,\rm pp}|
\ll U V^{1/2}N^{o(1)}
=P V^{-1/2}N^{o(1)}
\le P^{3/4}N^{o(1)}.
\]
Positive restoration over \(q\asymp Q\) gives
\[
QP^{3/4}N^{o(1)}
\le N^{15/16+o(1)}.
\tag{15}
\]
Equations (10), (11), (14), and (15) prove that all listed deleted families fit (3). Only genuine primes remain on the Lambda factor.

## 9. Exact support anatomy of the remaining divisor coefficient

For \(m>Z\), the divisor identity \(\sum_{d\mid m}\mu(d)=0\) gives (4).

If \(m\) has no prime divisor at most \(Z\), then
\[
b_Z(m)=-1.
\tag{16}
\]
Since \(p>R\) and \(pm\asymp P\),
\[
m\ll P/R.
\]
The power gap
\[
\log_N(RZ^5)-7/12
=(1/6-2\eta)+5(1/12+\eta)-7/12
=3\eta>0
\]
shows that \(m<Z^5\) for sufficiently large \(N\). Thus every such rough \(m\) has at most four prime factors, counted with multiplicity.

Define the small-prime radical
\[
\operatorname{rad}_{\le Z}(m)=\prod_{\substack{p\mid m\\p\le Z}}p.
\]
If
\[
1<\operatorname{rad}_{\le Z}(m)\le Z,
\]
then every squarefree divisor built from these primes is included below \(Z\), and
\[
\sum_{\substack{d\mid m\\d\le Z}}\mu(d)
=\prod_{p\mid\operatorname{rad}_{\le Z}(m)}(1-1)=0.
\]
Therefore the coefficient support is contained in the disjoint union of:

- \(m\) rough above \(Z\), with \(\Omega(m)\le4\) and coefficient exactly \(-1\);
- \(\operatorname{rad}_{\le Z}(m)>Z\).

This is an exact algebraic split. The two pieces must remain signed in any estimate that uses their mutual cancellation.

## 10. Uniform additive tests, including the actual unit projector

For fixed positive \(\zeta,\delta,C\), let \(Z=N^\zeta\), \(Z<M\le N^C\), and \(q\le N^C\). Then for every fixed \(A>0\),
\[
\sup_{\alpha\in\mathbb R}
\left|\sum_{\substack{m\le M\\(m,q)=1}}
b_Z(m)e(\alpha m)\right|
\ll_{A,\zeta,C}M(\log N)^{-A}.
\tag{17}
\]
This includes the full large-modulus coprimality projector.

First prove the corresponding statement for \(\mu\) on \(X\ge N^\delta\). Let \(\mathcal S(q)\) be the multiplicative semigroup generated by primes dividing \(q\). Euler-factor algebra gives the exact identity
\[
\mu(n)1_{(n,q)=1}
=\sum_{\substack{d\mid n\\d\in\mathcal S(q)}}\mu(n/d).
\]
Thus its additive sum is a sum, over \(d\in\mathcal S(q)\), of ordinary Möbius additive sums at length \(X/d\).

For \(d\le X^{1/2}\), apply Davenport's uniform estimate with an arbitrarily large logarithmic exponent. The harmonic multiplier is
\[
\sum_{d\in\mathcal S(q)}d^{-1}
=\prod_{p\mid q}(1-p^{-1})^{-1}\ll_C\log N.
\]
An elementary bound suffices: for \(p\le\log N\), dominate the product by the telescoping product over all integers from 2 to \(\lfloor\log N\rfloor\); the number of larger prime divisors is \(O_C(\log N/\log\log N)\).

For \(d>X^{1/2}\), use
\[
\sum_{\substack{d\in\mathcal S(q)\\d>X^{1/2}}}d^{-1}
\le X^{-1/4}
\prod_{p\mid q}(1-p^{-1/2})^{-1}
=X^{-1/4}N^{o(1)}.
\]
The last Euler product is at most \(\exp(O_C(\sqrt{\log N}))\), by splitting its primes at \(\log N\). The tail contribution is therefore \(X^{3/4}N^{o(1)}\), which is negligible to every fixed logarithmic accuracy relative to \(X\). We have proved, uniformly in \(\alpha,q\),
\[
\sum_{\substack{n\le X\\(n,q)=1}}\mu(n)e(\alpha n)
\ll_{A,C,\delta}X(\log N)^{-A}.
\]

Now use the exact truncated-convolution expansion
\[
\sum_{\substack{m\le M\\(m,q)=1}}b_Z(m)e(\alpha m)
=\sum_{\substack{k\le M/Z\\(k,q)=1}}
\sum_{\substack{Z<d\le M/k\\(d,q)=1}}
\mu(d)e(\alpha kd).
\]
Apply the preceding estimate at both inner endpoints. Summing \(M/k+Z\) costs \(O(M\log N)\); request additional logarithmic powers at the original source. This proves (17). Ordinary interval and polylogarithmic bounded-variation versions follow by endpoint subtraction and partial summation.

The only new external input in this section is Davenport's uniform Möbius additive estimate, explicitly recalled in [Tao's primary research note on quantitative Gowers uniformity](https://terrytao.wordpress.com/2021/07/05/quantitative-bounds-for-gowers-uniformity-of-the-mobius-and-von-mangoldt-functions/). The projector and truncated-convolution deductions are given above. This section is not used to assert the power deletion in sections 3--8.

Equation (17) controls the actual additive Fourier vector of \(b_Z\), including units. It does not control its coupled reciprocal covariance with
\[
e_q(Nh\overline{pm}).
\]
In particular, zero-frequency cancellation can involve both pieces of section 9. Splitting them into separate positive norms would forfeit that information.

## 11. Exact remaining theorem and honest stopping boundary

For general surviving atoms the accepted energies are still
\[
\|\Gamma\|_2^2\ll HU N^{o(1)},\qquad
\|\widehat B\|_2^2\ll qV N^{o(1)}.
\]
Their product is
\[
\sqrt{HqUV}\,N^{o(1)}
=\sqrt{HqP}\,N^{o(1)}
\asymp HqN^{o(1)}.
\]
The complete Kloosterman norm consequently yields only
\[
|T_q|\ll qN^{o(1)},
\]
and restores to \(N^{1+o(1)}\). The support buffer alone does not improve this norm estimate.

The sufficient successor is to prove a fixed incremental saving for the actual joint packet (2), including its unit projectors and surviving physical \(q,h\) data:
\[
|\mathcal T_{\rm prime,b_Z}|
\ll_K N H^{-\theta}N^{o(1)}
\quad\text{for some fixed }\theta>0.
\tag{18}
\]
One may also seek a fully accounted logarithmic saving, but an unspecified \(o(1)\) or an unbudgeted log gain is insufficient.

The remaining proof may exploit prime denominators, the explicit truncated-divisor identity, the signed rough/radical interaction, or cross-modulus structure before positivity. No checked result in this continuation proves (18).

U1, the other principal covariance branches, and binary Goldbach remain OPEN.

## 12. Verification record

exact_checks.py uses only Python's standard library. It verifies:

- 50400 formal-log Vaughan identities, including asymmetric cutoffs;
- 16724 exact coefficient-support cases;
- 14400 exact unit-projector convolution identities;
- 40 modular lift configurations and 2238 injective ratio edges;
- every displayed rational exponent at representative exact parameter values;
- a composite-support collision that prevents extending prime-power injectivity to arbitrary coefficients.

The formal logarithms are independent prime basis vectors, not floating logarithms. All checks passed. The asymptotic conclusions rest on the proofs above and the named inputs, not on finite enumeration.

TRACE.md records U001--U015 chronologically, including the earlier symmetric choice and its later asymmetric extension. No frozen child result was edited; no new child wave was dispatched.
