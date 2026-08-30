# Parent Route 103 — first-moment and reduced-AP cancellation of the Route102 boundary coefficient

Date: 2026-08-30
Status: **certified after hostile G227 audit, with a larger safe reduced-AP range and a sharp nonprimitive counterexample; coupled prime kernel still open.**

This route studies the Route102 coefficient
\[
M_R(m):=\sum_{\substack{d\mid m\\d\le R}}\mu(d)
       =(\mu_{\le R}*\mathbf 1)(m),
\qquad R=\exp((\log\log(3N))^3).
\tag{103.1}
\]
It records a real source of cancellation, but also an explicit reason why that cancellation cannot yet be inserted into the Route102 two-prime kernel without a new coupled estimate.

Put
\[
L=\log N,\qquad \ell=\log\log(3N).
\]
Throughout the macroscopic applications below `X` satisfies `log X\asymp log N`.

---

## 1. Exact complete first moment

For `X>=R`, interchange the finite divisor sums:
\[
\begin{aligned}
\sum_{m\le X}M_R(m)
&=\sum_{m\le X}\sum_{\substack{d\mid m\\d\le R}}\mu(d)\\
&=\sum_{d\le R}\mu(d)\Big\lfloor\frac Xd\Big\rfloor.
\end{aligned}
\tag{103.2}
\]
Hence, with
\[
A(R):=\sum_{d\le R}\frac{\mu(d)}d,
\tag{103.3}
\]
one has the exact elementary estimate
\[
\boxed{
\sum_{m\le X}M_R(m)=X A(R)+O(R).
}
\tag{103.4}
\]
The error is literally bounded by `sum_{d<=R}|mu(d)|<=R`.

The Dirichlet series behind `A(R)` is
\[
\sum_{d\ge1}\frac{\mu(d)}{d^{1+s}}=\frac1{\zeta(1+s)}.
\tag{103.5}
\]
Using the same classical zero-free-region/Perron contour already audited in the subpower infrastructure (compare G116), with
\[
T=\exp(c\sqrt{\log R}),\qquad \delta\asymp(\log R)^{-1/2},
\]
the zero of `1/zeta(1+s)` at `s=0` leaves no residue and gives
\[
A(R)\ll (\log R)^C e^{-c\sqrt{\log R}}.
\tag{103.6}
\]
Because `log R=ell^3`,
\[
e^{-c\sqrt{\log R}}=e^{-c\ell^{3/2}}\ll_A L^{-A}
\tag{103.7}
\]
for every fixed `A`. Since also `R=o_A(XL^{-A})` on macroscopic `X`, (103.4) yields
\[
\boxed{
\sum_{m\le X}M_R(m)\ll_A \frac{X}{L^A}.
}
\tag{103.8}
\]
This is **large-support cancellation**, not sparsity: Route102 already notes that `M_R(m)=1` on every `R`-rough integer.

---

## 2. Smooth macroscopic weights

Let `w` be compactly supported on a fixed bounded positive interval and let
\[
\|w\|_{BV}:=\|w\|_\infty+\int |w'(u)|\,du.
\]
For each `d<=R`, elementary Euler summation gives uniformly
\[
\sum_{k\ge1}w\!\left(\frac{dk}{X}\right)
=\frac Xd\int_0^\infty w(u)\,du+O(\|w\|_{BV}).
\tag{103.9}
\]
Therefore
\[
\boxed{
\sum_m M_R(m)w(m/X)
=X A(R)\int w+O(R\|w\|_{BV}).
}
\tag{103.10}
\]
For fixed/polylogarithmic `BV` norm and macroscopic `X`, this is `O_A(XL^{-A})` after taking spare logarithms.

No Fourier or distribution theorem is used in (103.10).

---

## 3. Exact reduced-residue arithmetic progression formula

Let `(a,q)=1`. If
\[
dk\equiv a\pmod q,
\]
then necessarily `(d,q)=1`; conversely for `(d,q)=1` there is exactly one residue class of `k mod q`. Thus
\[
\begin{aligned}
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
&=\sum_{\substack{d\le R\\(d,q)=1}}\mu(d)
  \left\{\frac{X}{dq}+O(1)\right\}\\
&=\frac Xq A_q(R)+O(R),
\end{aligned}
\tag{103.11}
\]
where
\[
A_q(R):=\sum_{\substack{d\le R\\(d,q)=1}}\frac{\mu(d)}d.
\tag{103.12}
\]
This is exact up to the displayed elementary `O(R)` lattice error, uniformly in the reduced residue `a`.

The relevant Dirichlet series is
\[
\sum_{(d,q)=1}\frac{\mu(d)}{d^{1+s}}
=\frac1{\zeta(1+s)}
 \prod_{p\mid q}(1-p^{-1-s})^{-1}.
\tag{103.13}
\]
G227 observed first that primes `p|q` with `p>R` may be discarded **exactly**, because they cannot divide any `d<=R`; thus `A_q(R)=A_{q_R}(R)` with `q_R=prod_{p|q,p<=R}p`. On the same shrinking zero-free contour, the remaining finite `p|q_R` product is only poly-`loglog N` uniformly for `q<=N^C` with fixed `C`. The proof splits the prime factors at `Y~_C log N`: below `Y`, Mertens gives `O(logloglog N)` in the logarithm of the product; above `Y`, the product constraint `sum_{p|q}log p<=C log N` gives `O_C(1)` because `delta loglog N=o(1)`. Consequently the same contour gives, uniformly for `q<=N^C`,
\[
A_q(R)\ll_{A,C}L^{-A}
\tag{103.14}
\]
for every fixed `A` (after taking spare logarithms).

Hence, for `(a,q)=1`,
\[
\boxed{
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
\ll_{A,C}\frac{X}{qL^A}+R,
\qquad q\le N^C.
}
\tag{103.15}
\]
For a requested final exponent `A`, the literal elementary progression error `O(R)` is absorbed whenever
\[
qR L^A\ll X.
\tag{103.15a}
\]
Thus the natural safe endpoint supplied by this calculation is `q<<X/(R L^A)` (still subject to the fixed-polynomial `q<=N^C` coefficient lemma). The root-size range below is therefore a convenient but very conservative corollary. In particular, for `q<=X^{1/2}L^B` and macroscopic `X`, the subpower term `R` is smaller than `X/(qL^A)` after adjusting fixed log powers, so
\[
\boxed{
(a,q)=1,\ q\le X^{1/2}L^B
\Longrightarrow
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
\ll_{A,B}\frac{X}{qL^A}.
}
\tag{103.16}
\]
A fixed smooth weight `w(m/X)` has the same statement by applying Euler summation to the single progression of `k mod q`; its elementary remainder is again `O(R\|w\|_{BV})`.

**Scope and sharp failure outside reduced classes.** For arbitrary `a`, the exact coefficient is
\[
\sum_{\substack{m\le X\\m\equiv a\pmod q}}M_R(m)
=\frac Xq B_{a,q}(R)+O(R),
\qquad
B_{a,q}(R):=\sum_{\substack{d\le R\\(d,q)\mid a}}
\mu(d)\frac{(d,q)}d.
\tag{103.16a}
\]
Uniform arbitrary-log cancellation is **false** for nonprimitive residues. If `p` is prime with `R/2<p<=R`, take `q=p,a=0`; then G227 proves
\[
B_{0,p}(R)=A(R)+1/p-1=-1+o(1),
\]
so for macroscopic `X`,
\[
\sum_{\substack{m\le X\\p\mid m}}M_R(m)
=-X/p+o(X/p).
\tag{103.16b}
\]
Thus the reduced-residue hypothesis is essential. Some special nonprimitive sectors can be recovered only with extra hypotheses (for example when the common gcd has no prime factor `<=R`).

---

## 4. Why this does not yet bound the Route102 prime kernels

Route102's ordinary strict-high-high packet is
\[
\mathcal H_R^{(0)}(N)
=\sum_{m_1,m_2>1}M_R(m_1)M_R(m_2)
\sum_{m_1r+m_2s=N}\Lambda(r)\Lambda(s).
\tag{103.17}
\]
The weight multiplying `M_R(m_1)` is **not** a smooth function of `m_1` and is not merely a fixed reduced residue indicator: it contains the reflected prime condition
\[
s=\frac{N-m_1r}{m_2}
\]
with von Mangoldt weight. Thus neither (103.8), (103.10), nor (103.16) can simply be inserted into (103.17).

Expanding `M_R(m_1)` does convert that coupled sum into prime sums in progressions, but the modulus then contains the other live variables (schematically factors such as `r d` or their gcd reductions). This is exactly where a new pre-Cauchy dispersion / prime--`M_R` theorem would be needed.

Likewise the centered Route102 term
\[
\mathcal E_R(N)
=-\sum_{m>1}M_R(m)
\sum_{mr+y=N}\Lambda(r)\mu(y)
\tag{103.18}
\]
contains a coupled prime--Möbius shift, not a smooth first moment.

So the safe conclusion is:

> `M_R` has arbitrary-log cancellation in complete macroscopic sums, fixed smooth weights, and reduced residue classes through root-size moduli; however, the Route102 fixed-`N` prime--prime and prime--Möbius kernels require this cancellation **before** a Cauchy/absolute-value step and are not controlled by these one-variable lemmas alone.

---

## 5. Why Cauchy is dangerous

The first moment can be tiny while the quadratic mass is not. Every `R`-rough integer has `M_R(m)=1`, so any second-moment estimate necessarily sees at least the population of `R`-rough integers. On macroscopic intervals that population is of sieve order `X/log R`, far larger than `X/L^A` for fixed `A` because `log R=ell^3`.

Therefore a proof that immediately replaces the signed `M_R` sum by
\[
\left(\sum |M_R|^2\right)^{1/2}
\]
can erase precisely the zero-free-region cancellation recorded in (103.8)--(103.16). Any such step must exhibit a compensating saving elsewhere.

This agrees with the Route101/G220 lesson: the N-scale opposite-parity masses cancel only before absolute values.

---

## 6. Current classification

- complete first moment (103.4): **EXACT**;
- arbitrary-log cancellation (103.8): **standard zero-free-region consequence at the audited subpower scale**;
- smooth first moment (103.10): **EXACT up to elementary `O(R BV(w))`**;
- reduced-AP formula (103.11): **EXACT up to elementary `O(R)`**;
- polynomial-`q` coefficient bound `A_q(R)<<_{A,C}L^{-A}`: **G227 hostile-audited / certified**;
- reduced-AP arbitrary-log bound (103.16): **certified; root-size statement is conservative**;
- largest range supplied by the displayed elementary error: **`qR L^A<<X` for target exponent `A`**;
- uniform extension to arbitrary nonprimitive residues: **FALSE by (103.16b)**;
- using these lemmas alone to control (103.17) or (103.18): **NOT VALID**;
- required next input: **pre-absolute-value prime--`M_R` / prime--prime dispersion with fixed-N coupling**;
- Goldbach conjecture: **OPEN**.
