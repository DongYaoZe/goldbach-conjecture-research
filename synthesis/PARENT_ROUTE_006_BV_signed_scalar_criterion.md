# Parent Route 006 — repaired BV-hyperbola signed scalar criterion for binary Goldbach

Date: 2026-08-28

Status: **[proved_lemma: conditional reduction]** for the implication stated below, subject to independent adversarial audit before any stronger label such as `candidate_breakthrough`. This is **not** a proof of Goldbach: the signed scalar estimate isolated here is open.

## 1. Goal

The earlier Route 004 tried to weaken Huang–Li/Cantarini's `L^1` twisted-EH hypotheses to one signed aggregate over complementary moduli, but accidentally used the rectangular version of Huang–Li equation (18) as an exact identity. Route 005 identified the missing wedge.

The key observation here is that Route 004 had already chosen the divisor cutoff at the Bombieri–Vinogradov hyperbola with logarithmic slack. At that cutoff, **the wedge is itself an ordinary prime-distribution term inside Bombieri–Vinogradov**. Hence it can be controlled unconditionally, and the signed scalar criterion survives after repair.

This produces a substantially weaker-looking sufficient condition than full `EH_mu` or diagonal `dEH_{mu,log}`:

- no average over Goldbach targets;
- moduli only up to `sqrt(N)` times a fixed power of `log N`;
- only one signed linear functional of the two discrepancy channels;
- only its **negative part** must be negligible.

## 2. Parameters

Fix a large constant `L>0` and put

\[
\alpha=\frac{N^{1/2}}{(\log N)^L},
\qquad
K=\frac{N-1}{\alpha}\asymp N^{1/2}(\log N)^L.
\tag{2.1}
\]

Fix a desired large logarithmic saving exponent `A_0` (for the final Goldbach implication, any fixed value larger than 2 is enough; take `A_0=10` for definiteness). Let

\[
B=(\log N)^C
\]

with `C` fixed and large enough for the square-divisor tails. Choose `L` sufficiently large, depending on `A_0,C`, so that

\[
\alpha B^2
\le
\frac{N^{1/2}}{(\log N)^{D(A_0)}},
\tag{2.2}
\]

where `D(A_0)` is a logarithmic-loss exponent for the standard maximal Bombieri–Vinogradov theorem. Then

\[
\sum_{q\le \alpha B^2}
\max_{y\le N}\max_{(a,q)=1}
\left|
\sum_{n\le y,n\equiv a(q)}\Lambda(n)-\frac{y}{\phi(q)}
\right|
\ll_{A_0}\frac{N}{(\log N)^{2A_0+O(1)}}.
\tag{2.3}
\]

Only the existence of arbitrary fixed logarithmic savings is used.

## 3. Goldbach decomposition

Let

\[
R(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n).
\]

After the usual squarefree replacement of the second von Mangoldt factor,

\[
R(N)=S_1(\alpha)+S_2(\alpha)
+O(N^{1/2}(\log N)^3),
\tag{3.1}
\]

where

\[
S_1(\alpha)=
\sum_{n<N}\Lambda(n)\mu^2(N-n)
\sum_{d\mid N-n,d\le\alpha}\mu(d)\log(1/d),
\tag{3.2}
\]

and `S_2` is the analogous sum over `d>alpha`.

The prime-power error in (3.1) is `o(N/log^2 N)`.

## 4. Low divisor term is unconditional at this cutoff

Expand

\[
\mu^2(N-n)=\sum_{b^2\mid N-n}\mu(b).
\]

The Huang–Li `S_1` calculation then involves moduli

\[
q=[b^2,d],
\qquad d\le\alpha.
\]

Truncate `b<=B`; the `b>B` tail is

\[
O(N(\log N)^4/B),
\]

and the terms `(bd,N)>1` contribute

\[
O(\alpha B(\log N)^2)=o(N/(\log N)^{A_0}).
\]

For `b<=B`, (2.2) places every `q=[b^2,d]` inside maximal Bombieri–Vinogradov. Grouping by `q` has multiplicity at most `tau_3(q)` and the same Cauchy–Schwarz argument as Huang–Li gives arbitrary fixed logarithmic saving.

The main term is the same Euler product as Huang–Li Lemma 3. Their Lemma 2 applies at `R=alpha` because

\[
\log\alpha=(1/2+o(1))\log N,
\]

so `log N << log alpha`. Consequently

\[
\boxed{
S_1(\alpha)=\mathfrak S(N)N+o(N/\log^2 N)
}
\tag{4.1}
\]

uniformly for even `N`.

This step is unconditional, relying only on standard Bombieri–Vinogradov and the zeta zero-free region used in the elementary coefficient lemma.

## 5. Exact high-divisor rectangle plus wedge

Let

\[
K=(N-1)/\alpha.
\]

The exact complementary-divisor transformation is triangular:

\[
S_2(\alpha)=
\sum_{n<N}\Lambda(n)
\sum_{k\mid N-n,\;k<(N-n)/\alpha}
\mu(N-n)\mu(k)\log\frac{k}{N-n}.
\tag{5.1}
\]

Let `Rect_2(alpha)` denote the rectangular sum obtained by replacing the inner condition with

\[
k<K,\qquad n<N,\qquad n\equiv N\pmod k.
\]

Then the exact finite identity is

\[
\boxed{
Rect_2(\alpha)-S_2(\alpha)=W_\alpha(N),
}
\tag{5.2}
\]

where

\[
W_\alpha(N)=
\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_{k<K}\mu^2(dk)\Lambda(N-dk).
\tag{5.3}
\]

This identity has also been independently finite-checked in `outputs/PARENT/huang_li_eq18_identity_check.py`; the proof is purely algebraic and does not depend on the computation.

## 6. The wedge is also unconditional by Bombieri–Vinogradov

Expand `mu^2(dk)` by square divisors. With `n=N-dk`,

\[
W_\alpha(N)=
\sum_{d\le\alpha}\mu(d)\log(1/d)
\sum_b\mu(b)
\sum_{\substack{N-dK<n<N\\n\equiv N\pmod{[b^2,d]}}}
\Lambda(n).
\tag{6.1}
\]

The `b>B` and non-coprime tails are no worse than in Section 4. For `b<=B`, the interval progression error is

\[
E(N;[b^2,d],N)-E(N-dK;[b^2,d],N),
\]

where

\[
E(y;q,N)=
\sum_{n\le y,n\equiv N(q)}\Lambda(n)-\frac{y}{\phi(q)}.
\]

Because Bombieri–Vinogradov is maximal in `y`, both endpoints are controlled simultaneously. The same `tau_3` grouping and Cauchy–Schwarz estimate gives

\[
E_W=o(N/\log^2 N).
\tag{6.2}
\]

For the wedge main term, extending the finite `b`-sum to infinity introduces an error bounded by

\[
\ll
K\log N
\sum_{d\le\alpha}\frac d{\phi(d)}
\sum_{b>B}\frac{(b,d)}{b\phi(b)}.
\]

The gcd expansion `(b,d)=sum_{r|(b,d)} phi(r)` gives

\[
\sum_{d\le\alpha}\frac d{\phi(d)}
\sum_{b>B}\frac{(b,d)}{b\phi(b)}
\ll
\frac{\alpha\log B\log\log(3B)}{B}.
\]

Since `K alpha<=N`, this is `o(N/log^2 N)` for a fixed sufficiently large `C`.

The infinite `b`-sum factors as

\[
\mathcal A(N)g_N(d),
\]

so the remaining wedge main term is

\[
K\mathcal A(N)
\sum_{d\le\alpha,(d,N)=1}
\frac{\mu(d)\log(1/d)d g_N(d)}{\phi(d)}.
\tag{6.3}
\]

Abel summation applied to Huang–Li Lemma 2, with the boundary term at `alpha^(1/2)` retained, yields

\[
\mathcal A(N)
\sum_{d\le\alpha,(d,N)=1}
\frac{\mu(d)\log(1/d)d g_N(d)}{\phi(d)}
\ll
\alpha e^{-c\sqrt{\log\alpha}}
+\alpha^{1/2}(\log N)^3\log\log(3N).
\tag{6.4}
\]

Multiplying by `K<=N/alpha` makes (6.3) `o(N/log^2 N)`.

Therefore

\[
\boxed{
W_\alpha(N)=o(N/\log^2 N)
}
\tag{6.5}
\]

**unconditionally** for the BV-hyperbola choice (2.1), once `L` is chosen with enough logarithmic slack.

## 7. The single signed complementary-modulus functional

For `g=mu` and `g=mu log`, define the endpoint diagonal discrepancies

\[
\Delta_g(k;N)=
\sum_{n<N,n\equiv N(k)}\Lambda(n)g(N-n)
-\frac1{\phi(k)}\sum_{n<N}\Lambda(n)g(N-n).
\tag{7.1}
\]

Define one scalar

\[
\boxed{
\mathcal E_{sc}(N;K)=
\sum_{\substack{k<K\\(k,N)=1}}
\mu(k)
\left(
\log k\,\Delta_\mu(k;N)
-\Delta_{\mu\log}(k;N)
\right).
}
\tag{7.2}
\]

Combining the two channels before absolute values,

\[
\mathcal E_{sc}(N;K)=
\sum_{\substack{k<K\\(k,N)=1}}\mu(k)
\left[
\sum_{n<N,n\equiv N(k)}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-\frac1{\phi(k)}
\sum_{n<N}\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
\right].
\tag{7.3}
\]

There is no averaging over `N`.

## 8. Exact high-side evaluation in terms of the scalar

The rectangular high-divisor sum is

\[
Rect_2=S_3-S_4+o(N/\log^2 N),
\]

after removing `(k,N)>1`, whose contribution is

\[
O((N/\alpha)(\log N)^2)=o(N/\log^2 N).
\]

By definition of `E_sc`,

\[
S_3-S_4=
C_\mu(N)
\sum_{k<K,(k,N)=1}\frac{\mu(k)\log k}{\phi(k)}
-C_{\mu\log}(N)
\sum_{k<K,(k,N)=1}\frac{\mu(k)}{\phi(k)}
+\mathcal E_{sc}(N;K),
\tag{8.1}
\]

where

\[
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n).
\]

Goldston–Yildirim/Huang–Li Lemma 1 gives, because `log K asy log N`,

\[
\sum_{k<K,(k,N)=1}\frac{\mu(k)\log k}{\phi(k)}
=-\mathfrak S(N)+O(e^{-c\sqrt{\log K}}),
\tag{8.2}
\]

and

\[
\sum_{k<K,(k,N)=1}\frac{\mu(k)}{\phi(k)}
=O(e^{-c\sqrt{\log K}}).
\tag{8.3}
\]

Using the trivial bounds `C_mu=O(N)` and `C_{mu log}=O(N log N)`, the exponential remainders are `o(N/log^2N)`. Hence

\[
Rect_2(\alpha)=
-\mathfrak S(N)C_\mu(N)
+\mathcal E_{sc}(N;K)
+o(N/\log^2 N).
\tag{8.4}
\]

Subtracting the unconditional wedge (6.5),

\[
\boxed{
S_2(\alpha)=
-\mathfrak S(N)C_\mu(N)
+\mathcal E_{sc}(N;K)
+o(N/\log^2 N).
}
\tag{8.5}
\]

## 9. Pointwise Goldbach lower bound

Combining (4.1), (8.5), and (3.1),

\[
\boxed{
R(N)=
\mathfrak S(N)(N-C_\mu(N))
+\mathcal E_{sc}(N;K)
+o(N/\log^2 N).
}
\tag{9.1}
\]

Unconditionally, the squarefree reflected mass

\[
U(N)=\sum_{n<N}\Lambda(n)\mu^2(N-n)
\]

satisfies, by the usual square-divisor expansion plus Bombieri–Vinogradov,

\[
U(N)=\mathcal A(N)N+o(N/\log^2 N).
\tag{9.2}
\]

Since `|mu|<=mu^2`,

\[
|C_\mu(N)|\le U(N).
\tag{9.3}
\]

Huang–Li's elementary product argument gives

\[
1-\mathcal A(N)\gg \frac1{(\log N)^2},
\tag{9.4}
\]

while `mathfrak S(N)>=2C_2>0` for even `N`. Therefore

\[
\boxed{
R(N)\ge
\mathfrak S(N)(1-\mathcal A(N))N
+\mathcal E_{sc}(N;K)
+o(N/\log^2 N).
}
\tag{9.5}
\]

The first term is uniformly `>>N/log^2N`.

## 10. Repaired signed-scalar sufficient criterion

### Proposition BV-SC Goldbach

**[proved_lemma: conditional implication]** Fix `L` sufficiently large for Sections 4 and 6. Suppose that, uniformly for every sufficiently large even `N`, with

\[
K=N^{1/2}(\log N)^L(1+o(1)),
\]

the **negative part** of the single scalar satisfies

\[
\boxed{
\max(0,-\mathcal E_{sc}(N;K))
=o\left(\frac{N}{(\log N)^2}\right).
}
\tag{SC-}
\]

Then every sufficiently large even integer is a sum of two primes.

#### Proof

Equation (9.5) gives

\[
R(N)\gg N/\log^2N-o(N/\log^2N)>0.
\]

The contribution to `R(N)` from pairs in which at least one summand is a proper prime power is

\[
O(N^{1/2}(\log N)^2)=o(N/\log^2N).
\]

Thus a genuine prime-prime pair remains for every sufficiently large even `N`. QED.

A stronger but simpler sufficient condition is

\[
|\mathcal E_{sc}(N;K)|=o(N/\log^2N).
\]

The one-sided form `(SC-)` is the actual sign-sensitive target.

## 11. Why this is strictly less information than diagonal twisted EH

Cantarini-style diagonal twisted EH separately bounds

\[
\sum_{k<K}|\Delta_\mu(k;N)|,
\qquad
\sum_{k<K}|\Delta_{\mu\log}(k;N)|
\]

with arbitrary log savings (and normally at a power level). By the triangle inequality those hypotheses imply `(SC-)` immediately.

The converse is false as a statement of functional information: `(SC-)` constrains only one signed linear functional, allows cancellation between different moduli, allows cancellation between the `mu` and `mu log` channels, ignores the positive part entirely, and asks only for a logarithmic enlargement of the square-root modulus range.

Thus the open target has been reduced from a full family of absolute discrepancy inequalities to one pointwise signed scalar.

## 12. Relation to the G10/G11 high-modulus bottleneck

The scalar (7.2) is the complementary-variable form of the same hyperbola exposed by G10:

- `d<=alpha`: ordinary prime distribution, now completely handled by BV;
- `d>alpha`: write `N-n=dk` with `k<K`;
- squarefree support converts the high-divisor Möbius coefficient to the reflected parity sign `mu(N-n)mu(k)`;
- after centering local densities, only the signed internal-modulus aggregate remains.

This is precisely where a dispersion/bilinear argument should be aimed. A proof need not establish `EH_mu`; it need only prevent a large **negative** value of one scalar at each fixed target `N`.

## 13. What remains open

The unresolved mathematical statement is `(SC-)`. No known theorem presently gives it pointwise for every large even `N`.

Promising next questions:

1. Can the `k`-sum in `E_sc` be decomposed dyadically and attacked by Type-II dispersion while preserving the outer Möbius sign?
2. Can one prove `(SC-)` from a second-moment estimate plus a deterministic sign/positivity mechanism, without averaging over `N`?
3. Can the part `k<=sqrt(N)/log^M N` be controlled by an existing Möbius-prime correlation theorem, leaving only a narrow logarithmic transition band?
4. Is there a reciprocity/Vaughan-identity transformation that converts `E_sc` into G10's fixed-reflection bilinear form with a provable logarithmic saving?

No local Lean compilation was used.
