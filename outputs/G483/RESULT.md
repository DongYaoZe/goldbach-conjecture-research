# G483 RESULT — hostile source/weight audit of Route205 pair-mask Irving attachment

Date: 2026-08-30
Status: **HOSTILE SOURCE/WEIGHT GATE PASS on the exact Route200 off-zero component. Goldbach OPEN.**

## Verdict

G483 independently re-read A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 and its proof, **before** reading G471/Route205.

The central claim survives hostile checking:

\[
\boxed{
\text{Irving Lemma 3.2 extends to an arbitrary bounded pair array }\gamma_{l,m}.
}
\]

Consequently the deterministic one-count factor mask used by Route205 is source-compatible. I found no hidden polynomial loss or coefficient mismatch in the grouped Type-III coefficient, `mu(q)` sign, coprimality, additive reciprocity, Archimedean factor, source dyadic ranges, material-frequency restoration, or zero/principal bookkeeping.

Thus the assigned G483 **source/weight gate passes**. This does not by itself promote the entire parent route beyond any independent blind/end-to-end gates still required by the parent.

---

## 1. Primary source and exact pair-mask lemma

Irving Lemma 3.2 states, for bounded separable coefficients `alpha_l beta_m`,

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon,
\tag{1}
\]

where

\[
W_{a,q}=\sum_{l\sim L}\sum_{m\sim M\atop(lm,q)=1}
\alpha_l\beta_m e_q(a\overline{lm}).
\]

Primary PDF SHA-256:

`E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.

The proof really yields the stronger statement with arbitrary

\[
|\gamma_{l,m}|\le1.
\]

For fixed `l`, Cauchy expansion introduces only

\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]

which is immediately bounded in modulus by `1`; all subsequent reciprocity, partial summation, Lemma 2.1 and gcd estimates are unchanged.

The final removal of coprimality with the fixed numerator also survives. Irving writes

\[
(l,a)=u,
\qquad (m,a/u)=v,
\qquad a=uvc,
\]

so the transformed pair coefficient is merely

\[
\gamma_{uk,vj}.
\]

It remains bounded by `1`, while

\[
\frac{c}{(L/u)(M/v)Q}=\frac{a}{LMQ},
\]

and both main size terms only decrease. Summing the possible `a=uvc` factorizations costs `a^{o(1)}`.

Therefore:

\[
\boxed{
\sum_{q\sim Q}\left|
\sum_{l\sim L,m\sim M\atop(lm,q)=1}
\gamma_{l,m}e_q(a\overline{lm})
\right|
\ll (1)
}
\]

with the right side exactly as in (1), up to the same epsilon factor.

Classification: **proved_lemma from Irving's literal proof**.

---

## 2. Route205 variable map is source-legal

On the Route200 packet,

\[
Q=N^{1/2},\qquad P=N^\beta,
\qquad 9/16<\beta<7/12,
\]

and

\[
n=d\ell k\asymp P.
\]

Choose one physical factorization

\[
q=ab,
\qquad A=N^\theta,
\qquad B=N^{1/2-\theta}.
\]

Exact additive reciprocity gives

\[
 e_{ab}(K\overline n)
 =e_n(-K\overline{ab})
 e\!\left(\frac{K}{abn}\right).
\tag{2}
\]

Irving Lemma 3.2 is applied with

\[
L=A,
\qquad M=B,
\qquad Q_{\rm Irving}=P,
\qquad a_{\rm Irving}=|K|.
\tag{3}
\]

This map is legal. In particular Lemma 3.2 has no `L,M<=Q` hypothesis and does not require `(K,n)=1`.

Even the nontrivial proof branch `LM^2<=Q_{Irving}^2` is automatic in the Route205 window:

\[
AB^2=N^{1-\theta}<N^{2\beta}=P^2.
\]

---

## 3. Grouped Type-III coefficient

For the balanced cell

\[
d,\ell,k\asymp P^{1/3},
\]

group at fixed `n=d\ell k`:

\[
\eta_n=
\sum_{d\ell k=n}
\mu(d)\Lambda(\ell)c(k)W(d,\ell,k).
\]

The inherited arithmetic/smooth weights are divisor/log bounded, hence

\[
\boxed{|\eta_n|\le \tau_3(n)(\log n)^C=N^{o(1)}.}
\]

There is no polynomial representation-family restoration after grouping. The coefficient is independent of the physical one-count pair mask; only its pointwise bound is needed after absolute values in the new modulus `n`.

**PASS.**

---

## 4. One-count selector, `mu(q)`, and coprimality

At the primitive Route125 root the physical modulus carries the exact Möbius coefficient `mu(q)`, so its support is squarefree.

For each good squarefree `q`, choose one divisor in the strict theorem window and write

\[
a=a(q),\qquad b=q/a.
\]

Then

\[
\Gamma(a,b)
=\mu(ab)1_{ab\sim Q}1_{a=a(ab)}
\]

satisfies

\[
|\Gamma(a,b)|\le1
\]

and represents every good physical modulus **exactly once**. There is no divisor multiplicity and the original `mu(q)` sign is preserved exactly.

Because `q` is squarefree, `(a,b)=1`. The inverse condition

\[
(ab,n)=1
\]

is exactly Irving's source condition `(lm,q_{Irving})=1` under (3).

**PASS.**

---

## 5. Archimedean reciprocity factor

For

\[
F_n(a,b)=e(K/(abn)),
\]

on `a~A,b~B,n~P`, the natural variation parameter is

\[
\kappa=\frac{|K|}{ABP}.
\]

The Route125 material length is

\[
H\asymp QP/N,
\qquad K=Nh,
\]

so

\[
\kappa\asymp |h|/H.
\]

Thus `kappa=O(1)` on the fixed-power material range, and only polylogarithmic on the standard enlarged material range. First and mixed derivatives of `F_n` have integrated dyadic variation `N^{o(1)}`.

Two-dimensional Abel summation removes this factor with only subpower cost; rectangular truncations remain legal because the pair coefficient is arbitrary.

**PASS.**

---

## 6. Material-frequency and zero/principal ledger

For each fixed nonzero material frequency `h`, the numerator

\[
K=Nh
\]

is fixed across the whole new-modulus family `n~P`, exactly as required by Irving.

The Route125 Poisson prefactor is `H^{-1}` at power scale. There are `H N^{o(1)}` material frequencies, and the Irving conductor factor is uniformly `N^{o(1)}`. Therefore

\[
H^{-1}\times H\times N^{o(1)}=N^{o(1)},
\]

so the per-frequency fixed-power exponents are the fully restored packet exponents.

The large-frequency Fourier tail remains rapidly negligible.

The zero frequency `h=0` is not reprocessed by Route205; it stays in the hostile-certified Route125/135 zero-mode bookkeeping.

If `n|K`, the reciprocal phase modulo `n` is principal. Irving Lemma 3.2 already permits such nonprimitive numerators. Independently, there are only `N^{o(1)}` such `n`, so even trivial payment of the one-count physical pair family is only

\[
N^{1/2+o(1)}
\]

per frequency.

No hidden zero/principal component reappears.

**PASS.**

---

## 7. Exact exponent window

Under (3), Irving's two terms are

\[
PAB^{1/2}=N^{E_1},
\qquad
P^{1/2}A^{5/4}B^{3/2}=N^{E_2},
\]

with

\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\]

Hence

\[
\boxed{
E_1,E_2<1
\iff
2\beta-1<\theta<\frac32-2\beta.
}
\tag{4}
\]

Both equalities are genuinely critical:

\[
E_2=1\quad\text{at}\quad \theta=2\beta-1,
\]

\[
E_1=1\quad\text{at}\quad \theta=3/2-2\beta.
\]

They must remain strict endpoint collars.

The optimal interior scale is

\[
\theta_*=\frac{2(1-\beta)}3,
\]

with saving

\[
\boxed{
\delta_*(\beta)=\frac{5-8\beta}{12}.
}
\]

At the limiting hostile top `beta=7/12`, the Irving exponent is `35/36`, still leaving `N^{-1/36}`. Nevertheless `beta=7/12` itself remains outside the inherited strict Route200 packet and is not newly promoted here.

`checker.py` independently verifies these identities and the reciprocity formula (`PASS`).

---

## 8. Complement anatomy spot check

Let

\[
\lambda=2\beta-1,
\qquad
\nu=3/2-2\beta.
\]

Since `2lambda<nu` and `2nu>1/2` throughout the strip, a squarefree `q~N^{1/2}` with no divisor in `(lambda,nu)` is exactly

\[
\boxed{
q=pr,
\qquad p\text{ unique prime},
\qquad \log_Np\ge\nu,
\qquad \log_Nr\le\lambda,
}
\]

up to the inherited fixed-margin collars. Route205's giant-prime/tiny-residual complement description is therefore correct.

---

## 9. Reusable certification statement

For every compact Route200 cell with

\[
9/16<\beta<7/12
\]

and a deterministic one-count physical squarefree-modulus factorization

\[
q=ab,
\qquad
2\beta-1+\varepsilon_1
<\log_N a
<3/2-2\beta-\varepsilon_1,
\]

the Route205 proof-level coefficient/source interface is valid. Irving Lemma 3.2 with the arbitrary bounded pair-mask extension yields the fully restored off-zero component bound

\[
\boxed{O(N^{1-\delta+o(1)})}
\]

with

\[
\delta=\min\left\{
\frac{(3/2-2\beta)-\theta}{2},
\frac{\theta-(2\beta-1)}{4}
\right\}>0.
\]

G483 certifies this **source/weight gate**. Any remaining promotion requirement is outside G483's assigned scope.

## Goldbach

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
