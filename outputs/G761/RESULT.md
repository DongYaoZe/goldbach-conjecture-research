# G761 — Direct weighted upper bound for the Li–Liu semiprime branch

## Status

**Standalone uniform-upper-bound route: refuted.**

**Fixed-target parity-coupled route: open.**

**Goldbach remains OPEN.**

No unconditional fixed-`N` estimate of the requested form

\[
D_{\rm semi}(N)<0.0004\,C(N)\frac{N}{\log^2N}
\]

was obtained. More importantly, such an estimate cannot hold as a standalone theorem for every sufficiently large even `N`: the literal Li–Liu positive semiprime branch already has an unconditional average mass far above that scale, even on a small support box lying strictly inside their `r\le q^{9/10}` corridor. Thus a successful Goldbach upgrade cannot simply upper-bound the actual positive semiprime mass independently of the prime branch. It must use a condition/coupling that is special to the putative Goldbach-free target, or introduce a sign-preserving parity-sensitive observable before positivity erases the distinction.

This no-go uses target averaging **only as an explicitly classified comparison/no-go argument**, as allowed by the task protocol. No averaged statement is used as a positive theorem for the adversarial fixed target.

---

## 1. Primary source and version audit

Primary source used directly:

- Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2, current arXiv version last revised **2026-08-08**; the preserved v2 manuscript is dated **2026-08-11**. Current arXiv page checked 2026-09-01: `https://arxiv.org/abs/2606.05224`.
- Independently preserved local primary-text copy read at `outputs/G38/li_liu_2606.05224.txt`, SHA-256 `c94fe4c88cbd818a4b7ddb3e57411f595ac324a2926f5171e26b66bbfed7be7e`.

The paper defines

\[
D_{1,a}(N)=\#\{N=p+rq:\ p,q\text{ prime},\ r=1\text{ or prime},\ r\le q^{a-1}\}.
\]

For `a=1.9`, Theorem 1.1 proves, for every sufficiently large fixed even `N`,

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}.
\]

In the unconditional proof the final parameters are

\[
\alpha=\frac4{53},\qquad
\beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad
\tau=\frac9{19}-\varepsilon,
\]

with `0<epsilon<10^{-10}` in the paper.

---

## 2. Exact physical semiprime weight in the Li–Liu certificate

The Goldbach sequence is

\[
\mathcal A=\{N-p:p<(1-\varepsilon)N,\ p\text{ prime}\}.
\]

Li–Liu Proposition 4.1 introduces, for a lower cutoff `delta<tau`, the physical weight

\[
w_\delta(n)
=
1_{P^-(n)\ge N^\delta}
-1_{\Omega(n)=2}1_{P^-(n)\ge N^\tau}
+1_{\Omega(n)\ge3}1_{P^-(n)\ge N^\tau}
-1_{\Omega(n)\ge3}1_{P^-(n)\ge N^\delta}.
\]

On the two branches relevant here this is completely explicit:

- if `n` is prime, then `w_delta(n)=1`;
- if `n=rq` with primes `r<q`, then

\[
w_\delta(rq)=1_{N^\delta\le r<N^\tau}.
\]

Hence the base positive certificate does **not** suppress the semiprime branch; it gives it unit weight on the corridor.

Proposition 4.2 is obtained by nesting two such cutoffs `(kappa,sigma)`. Proposition 4.3 then adds the two nests

\[
(\kappa,\sigma)=(\alpha,1/3),\qquad(\kappa,\sigma)=(\beta,\gamma).
\]

If one **only adds the four underlying Proposition-4.1 pointwise weights** that enter the two Proposition-4.2 inequalities used to build Proposition 4.3, their semiprime multiplicity is

\[
W_{\rm base}(r)=
\begin{cases}
1,&N^\alpha\le r<N^\beta,\\
2,&N^\beta\le r<N^\gamma,\\
3,&N^\gamma\le r<N^{1/3},\\
4,&N^{1/3}\le r<N^\tau,\\
0,&\text{otherwise},
\end{cases}
\]

while a prime complement is present in all four base weights. This `1,2,3,4` profile is an **algebraic diagnostic of the pointwise weights before the later Buchstab/sifting manipulations**, not an exact branch decomposition of the final `G_i` inequality.

That distinction matters. Proposition 4.3 is one-sided: its derivation uses Buchstab expansions, `O(N^{1-\alpha})` exceptional pieces, upper/lower sieve replacements and deliberate dropping of nonnegative terms. Therefore the published final `G_i` expression cannot be assigned post hoc to exact prime and semiprime submasses. The post-independence frozen G760 audit independently confirms this interface. The rigorous no-go below avoids the issue completely: it uses only the exact Proposition-4.1 pointwise semiprime weight `+1`.

This is already enough to expose the parity obstruction in literal Li–Liu coordinates: the earliest exact positive certificate does not suppress the admitted semiprimes.

---

## 3. Exact support geometry

For the base Proposition-4.1 semiprime branch one has

\[
N=p+rq,\qquad p<(1-\varepsilon)N,
\]

with

\[
N^\alpha\le r<N^\tau,
\qquad q=\frac{N-p}{r}.
\]

Since `N-p>epsilon N`,

\[
q>\varepsilon N^{1-\tau}
=\varepsilon N^{10/19+\varepsilon}.
\]

With `tau=9/19-epsilon`, the paper's size condition gives

\[
r\le q^{9/10}.
\]

Thus the literal certificate already contains a macroscopic unbalanced semiprime corridor

\[
N^{4/53}\lesssim r<N^{9/19},\qquad q\gtrsim N^{10/19}.
\]

The `9/10` asymmetry is therefore a **support constraint**, not by itself a density deficit.

---

## 4. Rigorous average no-go for a standalone `0.0004` upper bound

### Lemma (comparison/no-go only)

Let `B_alpha(N)` count just the unit-weight Proposition-4.1 semiprime representations

\[
N=p+rq
\]

with `p,q,r` prime, `p<(1-epsilon)N`, and

\[
N^\alpha\le r<N^\tau.
\]

Then there are infinitely many even `N` for which

\[
B_\alpha(N)>0.0004\,C(N)\frac{N}{\log^2N}.
\]

Consequently no uniform standalone upper bound of the requested size can hold for the actual positive semiprime branch.

### Proof

Take a large parameter `X` and restrict to the completely interior box

\[
\frac X2\le p\le\frac{3X}{5},\qquad
X^{1/10}\le r\le X^{1/5},\qquad
\frac{X}{2r}\le q\le\frac{3X}{5r},
\]

with all three variables prime.

Then

\[
\frac X2\le rq\le\frac{3X}{5},
\qquad
X\le N=p+rq\le\frac{6X}{5}.
\]

For sufficiently large `X` this entire box lies strictly inside the Li–Liu certificate:

- `p/N<=3/5<1-epsilon`;
- `r>=X^{1/10}>N^{4/53}`;
- `r<=X^{1/5}<N^{9/19-epsilon}`;
- `q>>X^{4/5}>r`, so `P^-(rq)=r`;
- in fact `r<=q^{9/10}` holds with a large exponent margin.

Every triple therefore contributes one genuine unit-weight Li–Liu semiprime representation.

By the prime number theorem, uniformly on these compact scale intervals,

\[
\#\left\{p\in\left[\frac X2,\frac{3X}{5}\right]\right\}
\sim \frac{X}{10\log X},
\]

and for each such prime `r`,

\[
\#\left\{q\in\left[\frac{X}{2r},\frac{3X}{5r}\right]\right\}
\sim \frac{X}{10r\log(X/r)}.
\]

Partial summation over primes `r` gives

\[
\sum_{X^{1/10}\le r\le X^{1/5}}
\frac1{r\log(X/r)}
\sim
\frac1{\log X}
\int_{1/10}^{1/5}\frac{du}{u(1-u)}.
\]

The integral is exactly

\[
\int_{1/10}^{1/5}\frac{du}{u(1-u)}
=\log\frac94.
\]

Hence the number of selected triples is

\[
T(X)
\sim
0.01\log\frac94\,\frac{X^2}{\log^2X}
=
0.008109302162\ldots\frac{X^2}{\log^2X}.
\tag{A}
\]

Since `p,q,r` are odd for large `X`, every resulting `N` is even.

Now use Li–Liu's singular factor

\[
C(N)=C_2\prod_{\substack{\ell>2\\ \ell\mid N}}\frac{\ell-1}{\ell-2},
\qquad
C_2=\prod_{\ell>2}\frac{\ell(\ell-2)}{(\ell-1)^2}.
\]

Its mean over even integers is exactly `1`. Indeed, writing `N=2m` and expanding the Euler factors,

\[
\begin{aligned}
\mathbb E_{m}\,C(2m)
&=C_2\prod_{\ell>2}
\left(1+\frac1\ell\left(\frac{\ell-1}{\ell-2}-1\right)\right)\\
&=C_2\prod_{\ell>2}\left(1+\frac1{\ell(\ell-2)}\right)\\
&=1,
\end{aligned}
\]

because the second Euler factor is the reciprocal of the corresponding factor in `C_2`. The divisor expansion is absolutely controlled after any positive power saving, so the usual mean-value passage is rigorous.

Partial summation therefore yields

\[
\sum_{\substack{X\le N\le6X/5\\2\mid N}}
C(N)\frac{N}{\log^2N}
\sim
0.11\frac{X^2}{\log^2X}.
\]

Thus the summed proposed threshold is only

\[
0.0004\times0.11\frac{X^2}{\log^2X}
=0.000044\frac{X^2}{\log^2X}.
\tag{B}
\]

Comparing `(A)` and `(B)`,

\[
\frac{0.008109302162\ldots}{0.000044}
=184.3023\ldots.
\]

Therefore the inequality

\[
B_\alpha(N)\le0.0004\,C(N)\frac{N}{\log^2N}
\]

cannot hold for every sufficiently large even `N`.

For a deliberately conservative comparison, divide the selected exact unit-weight mass by `4` (the number of base pointwise weights combined in the Proposition-4.3 construction). Its resulting coefficient is still

\[
\frac14\,0.008109302162\ldots=0.002027325541\ldots,
\]

which still exceeds `(B)` by a factor

\[
46.07558\ldots.
\]

This proves the claimed standalone no-go. `□`

---

## 5. Hardy–Littlewood calibration (heuristic only)

This subsection is **not** used in the rigorous no-go above. It is only a scale diagnostic.

For fixed prime `r` not dividing `N`, the two linear forms in `q`,

\[
q,\qquad N-rq,
\]

have singular series

\[
2C(N)\frac{r-1}{r-2}.
\]

Consequently the standard prime-pair heuristic predicts for the **unit-weight** Proposition-4.1 semiprime corridor

\[
B_\alpha(N)
\sim
2(1-\varepsilon)C(N)\frac{N}{\log^2N}
\int_\alpha^\tau\frac{du}{u(1-u)}.
\]

As `epsilon->0`,

\[
2\int_{4/53}^{9/19}\frac{du}{u(1-u)}
=4.800330842666\ldots.
\]

For the **four-base-weight aggregate diagnostic** `1,2,3,4` described above (not an exact branch decomposition of the final `G_i` inequality), the analogous comparison constant is

\[
2\left(
\int_\alpha^\beta
+2\int_\beta^\gamma
+3\int_\gamma^{1/3}
+4\int_{1/3}^{9/19}
\right)
\frac{du}{u(1-u)}
=11.478123553595\ldots.
\]

After dividing by `4`, this is still

\[
2.869530888399\ldots,
\]

more than four orders of magnitude above `0.0004`.

So even an ideal dispersion theorem that recovered the natural main term with a tiny error would not help this standalone strategy: the obstruction is the positive main term itself, not the error term.

Numeric checks are preserved in `constant_check.py` and `constant_check.txt`.

---

## 6. Assessment of the requested analytic tools

### Prime-pair / Selberg upper sieves

They can give a fixed-target upper bound of the correct order `C(N)N/log^2 N` after summing over `r`, but their main term is a positive multiple of the same semiprime density. They cannot prove a universal `0.0004` bound for a branch that is demonstrably much larger on average.

### Dispersion and bilinear Kloosterman forms

These are useful for controlling remainders after detecting primality or for enlarging a level of distribution. Here that only improves the error around a positive semiprime main term. Without a signed observable or a hypothesis tying the semiprime branch to the absence of Goldbach representations, cancellation in transformed error terms does not translate into cancellation of the original positive count.

### The `r<=q^(9/10)` asymmetry

The asymmetry is already fully respected by the no-go box, where `r<=X^(1/5)` and `q>>X^(4/5)`. Hence the asymmetry alone cannot yield the required density deficit.

### Semiprime distribution

Better distribution of semiprimes likewise estimates a positive population; it does not distinguish `r=1` from `r` prime. It cannot by itself cross the parity barrier.

---

## 7. What remains a legitimate fixed-`N` target

The task's fixed adversarial `N` condition matters. The average no-go does **not** rule out a theorem that uses a special hypothesis such as

\[
D_{\rm prime}(N)=0
\]

and then derives an unexpectedly strong restriction on the weighted semiprime branch for that same `N`. No such theorem was found here.

Thus the viable interface is not

\[
\boxed{S_{\rm semi}(N)<0.0004\,C(N)N/\log^2N\quad\text{unconditionally for all }N,}
\]

which is false as a standalone program, but something parity-coupled, for example

\[
D_{\rm prime}(N)=0
\quad\Longrightarrow\quad
S_{\rm semi}^{\rm signed/final}(N)
<\text{Li--Liu certificate lower constant},
\]

or an exact signed identity in which the positive semiprime main term cancels against a term that is still physically linked to the prime branch.

That is precisely the kind of input sought by the neighboring parity-sensitive / signed-perturbation tasks; it cannot be manufactured by taking absolute values after dispersion.

---

## 8. Deliverable verdict

- Requested unconditional `<0.0004` standalone upper bound: **refuted as a universal route**.
- Constant-factor reduction of the actual positive branch toward `0.0004`: **not meaningful globally**, because the positive branch itself has much larger genuine density.
- Exact earliest Li–Liu pointwise semiprime weight: **proved from the primary proof**: `+1` on `N^alpha<=r<N^tau`; the `1,2,3,4` table is only the sum of the four underlying pointwise weights before later one-sided `G_i` manipulations.
- Rigorous no-go box entirely inside the `r<=q^(9/10)` support: **proved using PNT plus the exact mean of `C(N)`**.
- Fixed-target theorem conditional on absence of a Goldbach representation: **open**.
- Goldbach conjecture: **OPEN**.
