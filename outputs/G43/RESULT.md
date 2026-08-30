# G43 RESULT — hostile audit of the exact joint-margin extremizer

Date: 2026-08-28
LWS child: `goldbach-g43-260828`
Durable session: `s_60b85073efa6ca635e28f22c`

## Verdict

**SURVIVES HOSTILE AUDIT.** I found no counterexample, sign error, missing prime-support case, or asymptotic-constant failure in the central claims of `PARENT_ROUTE_010_exact_joint_margin_extremizer.md`.

Recommended status: the exact optimizer and sharp constant may be promoted from `candidate_proved_lemma` to `proved_lemma`, subject to two minor wording corrections noted below. This does **not** prove Goldbach; the Route007 statement remains a necessary witness condition for a hypothetical counterexample.

The audited conclusions are:

\[
\min_{\substack{4\le N\le X\\2\mid N}}
\mathfrak S(N)(1-\mathcal A(N))
=F(D_{K(X)}),
\]
where `D_{K(X)}` is the longest feasible initial segment of odd primes;

\[
\min_{\substack{4\le N\le X\\2\mid N}}
\mathfrak S(N)(1-\mathcal A(N))
\sim \frac{e^\gamma}{\log X},
\]

\[
\liminf_{\substack{N\to\infty\\2\mid N}}
\mathfrak S(N)(1-\mathcal A(N))\log N=e^\gamma,
\]
and every sufficiently large Goldbach counterexample forces a dyadic triangular block with

\[
\mathcal E_{\triangle,H}(N;\alpha)
\le-igl(2e^\gamma\log2-o(1)\bigr)\frac{N}{(\log N)^2}.
\]
Numerically,
\[
2e^\gamma\log2=2.46909064980598\ldots.
\]

## 1. Setup

For a finite set `D` of odd prime divisors, let

\[
a_p=\frac{p-1}{p-2},\qquad
b_p=1-\frac1{p(p-1)},\qquad
A_0=\prod_{p>2}b_p.
\]
Then

\[
F(D)=2C_2\prod_{p\in D}a_p
\left(1-\frac{A_0}{\prod_{p\in D}b_p}\right).
\]
Only the odd prime support matters. For an even integer `N<=X`, support feasibility is exactly

\[
\prod_{p\in D}p\le X/2,
\]
and every feasible support is realized by `2 prod_{p in D}p`.

## 2. One-prime threshold: independently re-derived

If `p` is missing and the current missing-prime product is `A`, adding `p` changes the objective by

\[
R_p(A)=a_p\frac{1-A/b_p}{1-A}.
\]
For a finite support, `0<A<b_p<1`, so all denominators used below are positive. Thus

\[
R_p(A)<1
\iff a_p-1<\left(\frac{a_p}{b_p}-1\right)A
\iff A>T_p,
\]
with

\[
\boxed{T_p=\frac{b_p(a_p-1)}{a_p-b_p}
=\frac{p^2-p-1}{p^2-2}.}
\]
No inequality direction reverses.

For
\[
T(t)=\frac{t^2-t-1}{t^2-2},
\]

\[
T'(t)=\frac{t^2-2t+2}{(t^2-2)^2}>0.
\]

## 3. The tail inequality `B_p>T_p`

Let
\[
B_p=\prod_{r\ge p,\ r\ \mathrm{prime}}b_r.
\]
For `p>=5`, the finite-product inequality `prod(1-x_i)>=1-sum x_i`, followed by passage to the convergent infinite product, gives

\[
B_p\ge 1-\sum_{r\ge p}\frac1{r(r-1)}.
\]
Dominating the prime tail by odd integers and using

\[
\frac1{n(n-1)}
=\frac{n+1}{n}\frac1{n^2-1}
\le\frac{p+1}{p}\frac1{n^2-1},
\]
plus the telescoping identity

\[
\sum_{n=p,p+2,\ldots}\frac1{n^2-1}=\frac1{2(p-1)},
\]
yields

\[
B_p\ge1-\frac{p+1}{2p(p-1)}.
\]
Subtracting `T_p` gives

\[
\frac{p^3-5p^2+4p+2}
{2p(p-1)(p^2-2)}.
\]
The numerator is

\[
p^2(p-5)+4p+2>0\qquad(p\ge5),
\]
including the delicate endpoint `p=5` (numerator `22`).

For `p=3`,

\[
B_3\ge\frac56\frac{19}{20}\left(1-\frac2{21}\right)
=\frac{1805}{2520}>rac57=T_3.
\]
Therefore

\[
\boxed{B_p>T_p\quad\text{for every odd prime }p.}
\]

A numerical tail sweep through primes below two million found no near-counterexample; this was used only as falsification evidence, not proof.

## 4. Two-prime downward exchange

For

\[
r(t)=\frac{a_t}{b_t}
=\frac{t(t-1)^2}{(t-2)(t^2-t-1)},
\]
differentiation gives

\[
r'(t)=
-\frac{(t-1)(t^3+t^2-6t+2)}
{(t-2)^2(t^2-t-1)^2}<0
\qquad(t\ge3),
\]
because the cubic is positive at `3` and increasing thereafter.

For missing primes `p<q` over a common base with missing-prime product `A`, compare

\[
f_p(A)=a_p(1-A/b_p),\qquad
f_q(A)=a_q(1-A/b_q).
\]
At `A=T_p`, adding `p` is neutral relative to the base, while `q` is still harmful because `T_p<T_q`; hence `f_p(T_p)<f_q(T_p)`. Moreover

\[
(f_p-f_q)'=-(r_p-r_q)<0.
\]
Thus

\[
\boxed{A>T_p\Longrightarrow f_p(A)<f_q(A).}
\]

If `p` is the least missing prime of a support `D` and `q>p` belongs to `D`, set `D_0=D\setminus\{q\}`. All primes below `p` remain present, so the missing set of `D_0` is a subset of primes at least `p`, and therefore

\[
\mathcal A(D_0)\ge B_p>T_p.
\]
Hence replacing `q` by `p` strictly lowers both `F` and the support product.

A brute-force finite-prime search over all `2^10` supports of the first ten odd primes found zero exchange violations.

## 5. Exact global optimizer

Take any feasible support `D` with `k` primes. Repeated downward exchange transforms it into the first-`k` odd-prime prefix `D_k`, strictly decreasing `F` unless `D=D_k` already. The product also decreases, so feasibility is preserved.

Any set of `k` odd primes has product at least the product of the first `k`, hence a feasible support must have `k<=K(X)`, where

\[
K(X)=\max\left\{k:\prod_{j\le k}p_j\le X/2\right\}.
\]
For prefixes, the missing-prime product before adjoining `p_k` is exactly `B_{p_k}>T_{p_k}`, so

\[
F(D_k)<F(D_{k-1}).
\]
Therefore

\[
F(D)\ge F(D_k)\ge F(D_{K(X)}),
\]
with equality only when the odd support is exactly `D_{K(X)}`.

So the exact support optimizer is correct.

### Minor correction on prime powers

The complete minimizing integer family consists of even `N<=X` whose **odd** prime support is exactly `D_{K(X)}`. Such integers may contain arbitrary additional powers not only of the odd prefix primes but also of `2`, subject to `N<=X`. This does not alter the canonical primorial minimizer or the minimum value.

For a literal statement valid already at `X=4`, define the empty prefix `D_0=emptyset` and permit `K(X)=0` when no odd prime is feasible.

## 6. Sharp asymptotic constant `e^gamma`

For the even primorial

\[
N_y=\prod_{p\le y}p,
\]
local factors cancel exactly:

\[
\mathfrak S(N_y)
=\left(\prod_{p\le y}\frac{p}{p-1}\right)
\prod_{p>y}\left(1-\frac1{(p-1)^2}\right).
\]
Mertens' prime-product theorem gives

\[
\prod_{p\le y}\frac{p}{p-1}\sim e^\gamma\log y,
\]
and the second product tends to `1`, so

\[
\mathfrak S(N_y)\sim e^\gamma\log y.
\]

Also

\[
\mathcal A(N_y)=\prod_{p>y}\left(1-\frac1{p(p-1)}\right).
\]
By PNT and partial summation,

\[
\sum_{p>y}\frac1{p(p-1)}\sim\frac1{y\log y},
\]
while the sum of squares of these local quantities is lower order. Therefore

\[
1-\mathcal A(N_y)\sim\frac1{y\log y},
\]
and consequently

\[
\boxed{F(N_y)\sim\frac{e^\gamma}{y}.}
\]

Now let `y=p_k` be maximal with `N_y<=X` and let `y'=p_{k+1}`. Then

\[
\vartheta(y)\le\log X<\vartheta(y').
\]
PNT gives `theta(t)~t` and `y'/y->1`, so uniformly across the whole gap between consecutive primorials,

\[
\frac{\log X}{y}\to1.
\]
Thus the exact step-function minimum satisfies

\[
\boxed{
\min_{\substack{4\le N\le X\\2\mid N}}F(N)
\sim\frac{e^\gamma}{\log X}.}
\]

For the liminf, every even `N` satisfies

\[
F(N)\ge \min_{M\le N,\ 2\mid M}F(M)
=\frac{e^\gamma+o(1)}{\log N},
\]
so the liminf is at least `e^gamma`; the primorial subsequence gives the reverse inequality. Hence

\[
\boxed{\liminf_{2\mid N,\ N\to\infty}F(N)\log N=e^\gamma.}
\]

Prime powers do not create a smaller liminf: they keep `F` fixed and increase `log N`.

## 7. Route007 constant `2 e^gamma log 2`

Using the exact triangular decomposition from Route006 and the arbitrary-log squarefree estimate,

\[
C_\mu(N)\le |C_\mu(N)|
\le\mathcal A(N)N+O_B(N/\log^B N).
\]
After multiplying by `mathfrak S(N)` and taking `B` sufficiently large, the error is `o(N/log N)`. The exact optimizer therefore supplies the uniform lower baseline

\[
\mathfrak S(N)(N-C_\mu(N))
\ge(e^\gamma-o(1))\frac{N}{\log N}.
\]

If `N` is a Goldbach counterexample, every nonzero von Mangoldt pair has at least one proper prime-power summand, giving

\[
\widetilde r(N)=O(\sqrt N\log^2N)=o(N/\log N).
\]
Hence

\[
\mathcal E_\triangle(N;\alpha)
\le-(e^\gamma-o(1))\frac N{\log N}.
\]

With

\[
\alpha=N^{1/2}(\log N)^{-L},\qquad
K=(N-1)/\alpha,
\]
we have

\[
\log K=\frac12\log N+L\log\log N+o(1).
\]
The number of nonempty dyadic blocks in `2<=k<K` is

\[
J=\frac{\log N}{2\log2}+O(\log\log N).
\]
The `k=1` discrepancy is exactly zero, so these blocks partition the entire aggregate. Pigeonhole averaging gives some block with

\[
\mathcal E_{\triangle,H}
\le\frac{\mathcal E_\triangle}{J}
\le-\bigl(2e^\gamma\log2-o(1)\bigr)
\frac N{(\log N)^2}.
\]

No factor `1/2` is missing: that factor appeared only in an earlier conservative Route007 formulation that replaced the exact negative baseline by `-M/2`; Route010 legitimately uses the sharper asymptotic baseline directly.

## 8. Current primary literature check

### Huang–Li (2020)
Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811.

Their equations (2) and (7) contain exactly the Goldbach singular series and

\[
\mathcal A(N)=\prod_{p\nmid N,\ p>2}
\left(1-\frac1{p(p-1)}\right).
\]
Their argument uses a much cruder missing-prime bound. I did not find the exact joint extremal theorem there.

### Lee–O'Clarey (2026)
Ethan Simpson Lee and Rowan O'Clarey, *On the sum of a prime and a number that is not square-free*, Archiv der Mathematik **127** (2026), 153–163, DOI `10.1007/s00013-026-02275-6`, published 5 August 2026.

They define

\[
P(n)=\prod_{p\nmid n}
\left(1-\frac1{p(p-1)}\right),
\]
which for even `n` equals the present `mathcal A(n)`. Their Proposition 2.3 gives an explicit upper bound of the correct order for `P(n)` by rewriting it using Artin's constant and reducing to a prime tail. This is directly relevant, recent primary literature supporting the scale of `1-mathcal A(N)`, but it does **not** state the exact optimizer of the combined quantity `mathfrak S(N)(1-mathcal A(N))` or its sharp constant `e^gamma`.

Targeted searches also located standard primorial/Mertens extremal literature (including Nicolas-type results for `n/phi(n)`), which explains the `e^gamma` factor but not the exact combined optimization above.

**Negative search statement only:** I did not locate a published theorem identical to the Route010 joint extremizer. This is not a novelty claim.

## 9. Final disposition

- One-prime threshold `T_p`: **proved in audit**.
- Tail inequality `B_p>T_p`, including `p=3,5`: **proved in audit**.
- Two-prime exchange and monotonicity signs: **proved in audit**.
- Exact product-budget optimizer: **proved in audit**.
- Prime-power role: **correct, with minor wording expansion to include powers of 2**.
- `min F ~ e^gamma/log X`: **proved in audit**, including consecutive-primorial gaps.
- `liminf F(N) log N=e^gamma`: **proved in audit**.
- Route007 witness constant `2e^gamma log2`: **proved in audit**, conditional on the already stated Route006 decomposition and squarefree estimate.
- Exact matching theorem in current literature: **not located; no novelty inference permitted**.

No local Lean/lake compilation was used. No push was performed.
