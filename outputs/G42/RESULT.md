# G42 RESULT — exact optimization of the singular-series × squarefree-gap product

Date: 2026-08-28
Task: `goldbach-g42-260828`

## Status

- **Exact support optimizer:** `proved_lemma`.
- **Sharp asymptotic minimum and leading constant:** `proved_lemma` using standard PNT/Mertens input.
- **Route007 consequence:** `conditional` on the Route006 exact decomposition and the arbitrary-log squarefree-correlation estimate used by Routes006–008.
- **Goldbach conjecture:** still `open`; nothing here proves Goldbach.

## 1. Setup

For even `N`, let

\[
\mathfrak S(N)=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\qquad
\mathcal A(N)=\prod_{\substack{p\nmid N\\p>2}}
\left(1-\frac1{p(p-1)}\right),
\]

and

\[
F(N):=\mathfrak S(N)(1-\mathcal A(N)).
\]

For an odd prime `p`, put

\[
a_p:=\frac{p-1}{p-2},
\qquad
b_p:=1-\frac1{p(p-1)},
\qquad
T_p:=\frac{p^2-p-1}{p^2-2}.
\]

`F(N)` depends only on the set `D(N)` of odd prime divisors of `N`.

## 2. Exact one-prime threshold

Suppose `p` is not in the current divisor support `D`, and write
`A=\mathcal A(D)`. Adding `p` changes `F` by

\[
\frac{F(D\cup\{p\})}{F(D)}
=a_p\frac{1-A/b_p}{1-A}.
\]

A direct rearrangement gives

\[
F(D\cup\{p\})<F(D)
\iff
A>T_p,
\]

where

\[
T_p=\frac{b_p(a_p-1)}{a_p-b_p}
=\frac{p^2-p-1}{p^2-2}.
\tag{2.1}
\]

Thus prime inclusion is not unconditionally favorable; it becomes favorable when the remaining missing-prime product is sufficiently close to `1`.

## 3. Tail-threshold lemma

Define the full missing-prime tail

\[
B_p:=\prod_{\substack{r\ge p\\r\text{ prime}}}b_r
\qquad(p\ge3\text{ odd prime}).
\]

### Lemma
For every odd prime `p`,

\[
\boxed{B_p>T_p.}
\tag{3.1}
\]

### Proof for `p>=5`
Using `\prod_i(1-x_i)\ge1-\sum_i x_i`,

\[
B_p\ge
1-\sum_{\substack{r\ge p\\r\text{ prime}}}\frac1{r(r-1)}.
\]

Majorize primes by all odd integers `n>=p`. Since

\[
\frac1{n(n-1)}
=\frac{n+1}{n}\frac1{n^2-1}
\le
\frac{p+1}{p}\frac1{n^2-1},
\]

and

\[
\sum_{n=p,p+2,\ldots}\frac1{n^2-1}
=\frac1{2(p-1)},
\]

we obtain

\[
B_p\ge1-\frac{p+1}{2p(p-1)}.
\]

Moreover

\[
1-\frac{p+1}{2p(p-1)}-T_p
=
\frac{p^3-5p^2+4p+2}
{2p(p-1)(p^2-2)}>0
\]

for `p>=5`, because the numerator is `p^2(p-5)+4p+2`.

### Proof for `p=3`
Split off `3,5` and bound the remaining prime tail by all odd integers from `7`:

\[
B_3
\ge
\frac56\frac{19}{20}
\left(1-\frac{2}{21}\right)
=
\frac{1805}{2520}
>
\frac{1800}{2520}
=
\frac57=T_3.
\]

This proves (3.1). `□`

## 4. Exact exchange theorem

Two monotonicities are elementary:

\[
T(t):=\frac{t^2-t-1}{t^2-2}
\quad\text{is strictly increasing for }t>2,
\]

because

\[
T'(t)=\frac{t^2-2t+2}{(t^2-2)^2}>0,
\]

while

\[
r(t):=\frac{a_t}{b_t}
=\frac{t(t-1)^2}{(t-2)(t^2-t-1)}
\]

is strictly decreasing for `t>=3`, since

\[
r'(t)=
-\frac{(t-1)(t^3+t^2-6t+2)}
{(t-2)^2(t^2-t-1)^2}<0.
\]

Take odd primes `p<q` and a base support `D_0` missing both. Let
`A=\mathcal A(D_0)`. Up to the common positive singular-series factor, choosing `p` gives

\[
f_p(A)=a_p(1-A/b_p),
\]

and choosing `q` gives `f_q(A)`.

At `A=T_p`, adding `p` is exactly neutral, so

\[
f_p(T_p)=1-T_p.
\]

Since `T_p<T_q`, adding `q` is still harmful at `A=T_p`, hence

\[
f_q(T_p)>1-T_p=f_p(T_p).
\]

Also

\[
\frac d{dA}(f_p-f_q)=-(r_p-r_q)<0.
\]

Therefore

\[
A>T_p\quad\Longrightarrow\quad f_p(A)<f_q(A).
\tag{4.1}
\]

Now let `D` be any finite odd-prime support, let `p` be its least missing odd prime, and suppose some `q>p` lies in `D`. Put `D_0=D\setminus\{q\}`. Every prime below `p` is in `D_0`, so every missing prime of `D_0` is at least `p`. Consequently

\[
\mathcal A(D_0)\ge B_p>T_p.
\]

By (4.1),

\[
\boxed{
F((D\setminus\{q\})\cup\{p\})<F(D).
}
\tag{4.2}
\]

At the same time the odd squarefree support product is multiplied by `p/q<1`.

**Exchange conclusion.** Every inversion above the least missing prime can be replaced by that missing smaller prime while strictly lowering both `F` and the logarithmic/product budget.

## 5. Exact minimizer for every finite budget

Let the odd primes be

\[
3=p_1<p_2<p_3<\cdots,
\]

and define

\[
P_k:=\prod_{j=1}^k p_j,
\qquad P_0:=1.
\]

For `X>=4`, let

\[
K(X):=\max\{k:2P_k\le X\}.
\]

If an even `N<=X` has odd-prime support `D`, then

\[
2\prod_{p\in D}p\mid N,
\]

so `\prod_{p\in D}p<=X/2`. Conversely every finite `D` with this product bound is realized by `N=2\prod_{p\in D}p`.

Repeated application of (4.2) converts any feasible support of cardinality `k` into the first `k` odd primes while strictly decreasing `F` and preserving feasibility. Hence any minimizer must have prefix support.

For the prefix ending just before `p_k`, the current missing-prime product is exactly `B_{p_k}>T_{p_k}`. By the one-prime threshold, adding `p_k` strictly decreases `F`. Therefore the minimizing prefix is the largest feasible one.

Thus:

\[
\boxed{
\min_{\substack{4\le N\le X\\2\mid N}}F(N)
=F\!\left(2P_{K(X)}\right).
}
\tag{5.1}
\]

The minimizing **odd-prime support** is exactly the initial segment
`{3,5,...,p_{K(X)}}`. Integer powers do not affect `F`, so multiple integers can share the same minimizing support; the canonical least one is the corresponding primorial.

This is stronger than merely saying primorials are asymptotically extremal: they are the exact support optimizer for every budget.

## 6. Sharp asymptotic and optimal leading constant

Let

\[
N_y:=\prod_{p\le y}p
=2\prod_{3\le p\le y}p.
\]

Using

\[
\left(1-\frac1{(p-1)^2}\right)
\frac{p-1}{p-2}
=\frac p{p-1},
\]

we get

\[
\mathfrak S(N_y)
=2\prod_{3\le p\le y}\frac p{p-1}
\prod_{p>y}\left(1-\frac1{(p-1)^2}\right).
\]

Mertens' prime product theorem and convergence of the second tail give

\[
\mathfrak S(N_y)\sim e^\gamma\log y.
\tag{6.1}
\]

Also

\[
\mathcal A(N_y)=\prod_{p>y}
\left(1-\frac1{p(p-1)}\right).
\]

By PNT plus partial summation,

\[
\sum_{p>y}\frac1{p(p-1)}
\sim\frac1{y\log y}.
\]

The sum of squares of these local terms is smaller order, hence

\[
1-\mathcal A(N_y)
\sim\frac1{y\log y}.
\tag{6.2}
\]

Combining (6.1) and (6.2),

\[
F(N_y)\sim\frac{e^\gamma}{y}.
\tag{6.3}
\]

Since `\log N_y=\vartheta(y)\sim y`, and for `X` between consecutive primorials the largest feasible `y` still satisfies `y\sim\log X`, (5.1) yields

\[
\boxed{
\min_{\substack{4\le N\le X\\2\mid N}}F(N)
\sim\frac{e^\gamma}{\log X}.
}
\tag{6.4}
\]

Equivalently,

\[
\boxed{
\liminf_{\substack{N\to\infty\\2\mid N}}
F(N)\log N=e^\gamma.
}
\tag{6.5}
\]

So the `1/log N` scale in Parent Route008 is correct and optimal, and its sharp universal leading constant is `e^gamma`. In particular, no universal improvement to
`(log N)^{-1+epsilon}` can come from the pair `(\mathfrak S,\mathcal A)` alone.

## 7. Audit of Parent Route008

No counterexample to Route008's joint-margin argument was found. The exact exchange theorem independently validates and strengthens its conclusion:

\[
F(N)\gg\frac1{\log N}
\]

can be sharpened asymptotically to

\[
F(N)\ge\frac{e^\gamma-o(1)}{\log N},
\]

uniformly over even `N`, with equality in the liminf along primorials.

The parent note's Section 4A primorial computation had the correct order and constant; G42 adds the missing global optimization theorem showing that no non-primorial support pattern can do better under the same size budget.

## 8. Consequence for Route007

Route007 uses

\[
M(N):=N\mathfrak S(N)(1-\mathcal A(N))=NF(N).
\]

Hence G42 gives the sharp universal baseline

\[
M(N)\ge (e^\gamma-o(1))\frac N{\log N}.
\tag{8.1}
\]

Conditional on the Route006 exact decomposition and the arbitrary-log squarefree estimate used there, the prime-power and truncation errors are `o(N/log N)`. Thus every sufficiently large Goldbach counterexample would force

\[
\boxed{
\mathcal E_\triangle(N;\alpha)
\le-(e^\gamma-o(1))\frac N{\log N}.
}
\tag{8.2}
\]

For

\[
\alpha=N^{1/2}(\log N)^{-L},
\qquad
K\asymp N^{1/2}(\log N)^L,
\]

the number of dyadic `k`-blocks is

\[
J=\frac{\log N}{2\log2}+O(\log\log N).
\]

Therefore at least one dyadic block must satisfy

\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le-\left(2e^\gamma\log2-o(1)\right)
\frac N{(\log N)^2},
}
\tag{8.3}
\]

subject to the same negligible local-term bookkeeping as Route007.

This is one full logarithm stronger than the original Route007 witness `N/log^3 N`, and it makes the universal baseline constant optimal.

### Does it break the parity block?
Not by itself.

- In ranges already admitting arbitrary logarithmic saving, replacing `N/log^3 N` by `N/log^2 N` is quantitatively nicer but not qualitatively new.
- In the central/fixed-target Type-II range, the obstruction is still sign-sensitive Möbius–prime cancellation beyond what generic large-sieve or dispersion bounds automatically provide.
- The new result lowers the target for a contradiction to a uniform lower bound stronger than approximately `-const*N/log^2 N`; it does not supply such a bound.
- Because (6.4) is sharp, there is no further logarithmic gain available by optimizing `\mathfrak S(N)(1-\mathcal A(N))` alone. Future Route007 progress must exploit additional structure of the dyadic discrepancy, not squeeze this baseline further.

## 9. Computational stress test

A self-contained Python check exhaustively tested all subsets of the first ten odd primes at the first eight prefix-product budgets and all least-missing-prime exchanges among subsets of the first nine odd primes. Every tested budget had the prefix as minimizer, and there were zero exchange failures. This is only a finite sanity check; the proof above is exact.

The first attempted check used `sympy`, which is absent from the Local Shell workbuddy environment; that failed attempt is preserved in `TRACE.md` as required.

## Bottom line

G42 upgrades Parent Route008 from a correct order-of-magnitude statement to a sharp optimization theorem:

\[
\boxed{
\min_{\substack{N\le X\\2\mid N}}
\mathfrak S(N)(1-\mathcal A(N))
\sim\frac{e^\gamma}{\log X},
}
\]

with exact minimizing odd-prime support given by the largest feasible primorial prefix. This closes the optimization question for the `(\mathfrak S,\mathcal A)` baseline, but does not resolve the Route007 parity-sensitive dyadic block or Goldbach itself.
