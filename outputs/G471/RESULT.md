# G471 RESULT — factorable squarefree modulus attack on U1 Type III

Status: **POSITIVE CANDIDATE FACTORABLE-MODULUS DELETION + EXACT COMPLEMENT ANATOMY. Requires hostile audit. Goldbach OPEN.**

## Verdict

On the Route200 primitive squarefree residual-free U1 Type-III packet
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12,
\]
with weighted balanced inverse variable
\[
n=d\ell k\asymp P,
\qquad d,\ell,k\asymp P^{1/3},
\]
there is a genuine post-`9/16` factorable-modulus attachment.

Write a deterministic one-count factorization
\[
q=ab,\qquad A=N^\theta,\qquad B=N^{1/2-\theta}.
\]
If the selected divisor exponent satisfies, by fixed positive margin,
\[
\boxed{
2\beta-1<\theta<\frac32-2\beta,
}
\tag{1}
\]
then the complete selected `q`-subfamily of this Type-III packet is power-saving after the full Route125 material-frequency restoration.

This region is nonempty throughout the whole Route200 strip `9/16<beta<7/12`.

The key mechanism is **not** direct CRT splitting. It is exact reciprocity followed by Irving Lemma 3.2 in the opposite orientation.

## Exact reciprocity orientation

For `(n,q)=1` and `q=ab`,
\[
\boxed{
 e_{ab}(K\overline n)
 =e_n(-K\overline{ab})
 e\!\left(\frac{K}{abn}\right).
}
\tag{2}
\]
The physical modulus factors `a,b` become the two reciprocal variables, while the balanced Type-III product `n=d\ell k~P` becomes the modulus.

At the primitive Route125 root the material frequency length is
\[
H\asymp\frac{QP}{N},
\]
and `K=Nh`, so for `|h|<=H`,
\[
|K|\ll QP\asymp ABP.
\tag{3}
\]
Hence the smooth reciprocity factor in (2) has bounded total variation and costs only `N^{o(1)}` by partial summation.

Grouping the weighted Type-III representations at fixed `n` gives a divisor/log-bounded coefficient
\[
|\eta_n|\le N^{o(1)}.
\tag{4}
\]
Thus no Type-III factor-family of polynomial size is restored after the theorem.

## Pair-mask Irving lemma

Irving's printed Lemma 3.2 is stated for separable coefficients `alpha_l beta_m`. Inspection of its proof gives the following stronger coefficient interface.

For arbitrary complex `gamma_{l,m}` with `|gamma_{l,m}|<=1`, define
\[
W_C(r)=
\sum_{l\asymp L}\sum_{m\asymp M\atop(lm,r)=1}
\gamma_{l,m}e_r(C\overline{lm}).
\]
Then the same proof yields
\[
\boxed{
\sum_{r\asymp R}|W_C(r)|
\ll_\varepsilon
\left(1+\frac{|C|}{LMR}\right)^{1/2}
\left(
RLM^{1/2}+R^{1/2}L^{5/4}M^{3/2}
\right)(|C|R)^\varepsilon.
}
\tag{5}
\]

Reason: after fixing `l`, Irving applies Cauchy; the coefficient occurs only as
\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]
and all subsequent steps use only its modulus `<=1`. The gcd-removal part also preserves this bound. No step needs `gamma_{l,m}` to factor.

This internally proved extension is what makes a true one-count modulus selector legal.

Primary source: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 and its proof. Local source SHA-256:
`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

## One-count selector and mu(q)

Let a squarefree `q~Q` have at least one divisor in a prescribed strict subwindow of (1). Choose one such divisor deterministically, for example the least numerical one:
\[
a=a(q),\qquad b=q/a.
\]
Define
\[
\Gamma(a,b)
=\mu(ab)\,1_{ab\sim Q}\,1_{a=a(ab)}.
\tag{6}
\]
Then
\[
|\Gamma(a,b)|\le1,
\]
and each physical modulus is represented **exactly once**. The original `mu(q)` sign is therefore retained exactly; there is no divisor multiplicity or `omega(q)` loss.

Because (5) accepts an arbitrary bounded pair mask, the selector in (6) does not have to factor into an `a`-sequence times a `b`-sequence.

## Quantitative ledger

Set
\[
L=A=N^\theta,
\qquad M=B=N^{1/2-\theta},
\qquad R=P=N^\beta.
\]
By (3), the conductor factor in (5) is `O(N^{o(1)})` uniformly in the full material-frequency family.

The two fixed-power terms are
\[
PAB^{1/2}=N^{E_1},
\qquad
P^{1/2}A^{5/4}B^{3/2}=N^{E_2},
\]
with
\[
\boxed{E_1=\beta+\frac14+\frac\theta2,}
\qquad
\boxed{E_2=\frac\beta2+\frac34-\frac\theta4.}
\tag{7}
\]
Therefore `max(E_1,E_2)<1` exactly on (1).

The exact savings are
\[
1-E_1
=\frac{(3/2-2\beta)-\theta}{2},
\qquad
1-E_2
=\frac{\theta-(2\beta-1)}{4}.
\tag{8}
\]

The optimal factor scale is
\[
\boxed{
\theta_*=\frac{2(1-\beta)}3,
}
\tag{9}
\]
where
\[
\boxed{
E_1=E_2=1-\delta_*(\beta),
\qquad
\delta_*(\beta)=\frac{5-8\beta}{12}.
}
\tag{10}
\]

Examples:
\[
\begin{array}{c|c|c}
\beta&\theta_*&\text{bound exponent}\\ \hline
9/16&7/24&23/24\\
23/40&17/60&29/30\\
7/12\ (\text{limit})&5/18&35/36
\end{array}
\]
At the hostile top this is
\[
N^{-1/36}=T^{-1/7}
\]
of saving, whereas Route200 requires only slightly more than `T^{-1/14}`.

The Route125 Poisson prefactor and the material frequency count `H=QP/N` cancel at fixed-power scale, so the exponents in (7) are the restored packet exponents, not per-frequency exponents missing an `H` factor.

## Why direct CRT / older Type III did not already give this

Literal CRT gives
\[
e_{ab}(K\overline n)
=e_a(K\overline{bn})e_b(K\overline{an}),
\]
which leaves each smaller-modulus phase coupled to the other factor. No literal one-modulus theorem attaches after treating the second factor as an arbitrary coefficient.

Direct Polymath Type III also has the wrong scale: relative to `P`,
\[
Q=P^{1/(2\beta)},
\]
whose exponent runs from `8/9` to `6/7`, far beyond the direct `~P^{2/3}` Type-III modulus regime. The reciprocity turn (2) changes the theorem orientation instead of trying to force this mismatch.

Using only Fouvry--Shparlinski Lemma 2.4 / Corollary 2.6 after the same reciprocity gives a nonempty factor window only for
\[
\beta<5/9<9/16,
\]
so it does not cross the Route200 wall. Irving Lemma 3.2 is the essential input.

## Exact complementary nonfactorable anatomy

Put
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\tag{11}
\]
Then throughout `9/16<beta<7/12`,
\[
\frac18<\lambda<\frac16,
\qquad
\frac13<\nu<\frac38,
\qquad
2\lambda<\nu.
\tag{12}
\]

At fixed-power resolution (dyadic constants contribute only `o(1)` to exponents), a squarefree `q~N^{1/2}` has no divisor with exponent in `(lambda,nu)` **if and only if**
\[
\boxed{
q=pr,
\qquad p\text{ prime},
\qquad \log_Np\ge\nu,
\qquad \log_Nr\le\lambda.
}
\tag{13}
\]
The prime `p` is unique.

Proof of the nontrivial direction: if no prime factor has exponent `>=nu`, then all prime factors are `<=lambda`. Multiply them until the partial-product exponent first exceeds `lambda`. It is then at most `2lambda<nu`, producing a forbidden divisor. Hence one giant prime exists; there cannot be two because `2nu>1/2`; its complementary residual has exponent at most `lambda`. The converse is immediate because divisors either lie inside `r` or contain `p`.

Thus after the factorable deletion, the first true numerical nonfactorable modulus is not an all-small composite. It is exactly a **giant prime times tiny residual**:
- near `beta=9/16`: `p >= N^{3/8-o(1)}`, `r <= N^{1/8+o(1)}`;
- near `beta=7/12`: `p >= N^{1/3-o(1)}`, `r <= N^{1/6+o(1)}`.

For a fixed theorem margin `eta`, divisors with
\[
\lambda+\eta\le\theta\le\nu-\eta
\]
are deleted. The remaining family is (13) plus the two `O(eta)` transition collars. Equality lines are retained.

## Scope / family ledger

- Fixed adversarial target `N`: preserved; no target averaging.
- Physical `mu(q)`: preserved exactly inside the one-count pair mask until the new modulus-average bound is applied.
- Selector multiplicity: exactly one per good `q`; no divisor-count loss.
- Selected-divisor dyadic cells: `O(log N)`.
- Type-III decomposition / smooth-separation families: polylogarithmic and absorbed in `N^{o(1)}`.
- Grouped `n=d\ell k` coefficient: divisor/log bounded, hence `N^{o(1)}` pointwise.
- Coprimality `(ab,n)=1`: exactly the inverse-condition required by Irving's sum.
- Zero/principal terms: not re-deleted sectorwise. G471 is an off-zero Route200 component attachment and relies on the already-certified global Route125/135 zero-mode bookkeeping.
- `beta=7/12` and both divisor equalities in (1): collars, not theorem points.

## Reusable statement

For every compact cell with
\[
9/16+\varepsilon_0\le\beta\le7/12-\varepsilon_0
\]
and a deterministic squarefree-modulus factorization
\[
q=ab,\qquad q\asymp N^{1/2},
\qquad
N^{2\beta-1+\varepsilon_1}\ll a
\ll N^{3/2-2\beta-\varepsilon_1},
\]
the Route200 balanced Type-III off-zero contribution of that one-count modulus subfamily is
\[
\boxed{
O(N^{1-\delta+o(1)})
}
\]
for
\[
\delta=\min\left\{
\frac{(3/2-2\beta)-\theta}{2},
\frac{\theta-(2\beta-1)}{4}
\right\}>0.
\]

The only squarefree `q` with no divisor in the open theorem window has the giant-prime/tiny-residual form (13).

## Goldbach

This does **not** close U1 or Goldbach. The giant-prime/tiny-residual modulus complement and the fixed-margin transition collars remain. The pair-mask extension and the inherited Route200 smooth/frequency mapping should be hostile-audited before parent promotion.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
