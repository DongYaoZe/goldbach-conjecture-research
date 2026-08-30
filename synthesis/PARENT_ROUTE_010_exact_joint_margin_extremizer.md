# Parent route 010 — exact extremizer of the joint Goldbach squarefree margin

Date: 2026-08-28

Status: **[proved_lemma; derived by G42 and independently hostilely audited by G43]**. G43 found no counterexample or sign/constant error in the threshold, exchange, exact optimizer, `e^gamma` asymptotic, or `2e^gamma log 2` Route007 witness. This is still only a structural necessary-condition theorem, not a proof of Goldbach.

This sharpens the independently audited Route008 lemma
\[
\mathfrak S(N)(1-\mathcal A(N))\gg1/\log N
\]
by solving the finite-support optimization problem exactly. It is not a proof of Goldbach.

## 1. Euler-product optimization problem

For a finite set
\[
D=\{p>2:p\mid N\}
\]
of odd prime divisors, write
\[
a_p:=\frac{p-1}{p-2},\qquad
b_p:=1-\frac1{p(p-1)},\qquad
A_0:=\prod_{p>2}b_p.
\]
Then
\[
\mathfrak S(D)=2C_2\prod_{p\in D}a_p,
\qquad
\mathcal A(D)=\frac{A_0}{\prod_{p\in D}b_p},
\]
so
\[
F(D):=\mathfrak S(D)(1-\mathcal A(D))
=2C_2\prod_{p\in D}a_p\left(1-\frac{A_0}{\prod_{p\in D}b_p}\right).
\tag{1}
\]
Prime powers do not affect `F`; only the support `D` matters.

If `N<=X` is even, then
\[
2\prod_{p\in D}p\mid N,
\]
so the exact feasibility budget is
\[
P(D):=\prod_{p\in D}p\le X/2.
\tag{2}
\]
Conversely every finite `D` satisfying (2) is realized by the even integer `2P(D)`.

## 2. One-prime threshold

Suppose `p` is currently missing and the current missing-prime Euler product is `A=\mathcal A(D)`. Adding `p` changes `F` by
\[
\frac{F(D\cup\{p\})}{F(D)}
=a_p\frac{1-A/b_p}{1-A}.
\]
Thus adding `p` decreases `F` exactly when
\[
A>T_p,
\qquad
T_p:=\frac{b_p(a_p-1)}{a_p-b_p}
=\frac{p^2-p-1}{p^2-2}.
\tag{3}
\]

Define the full tail product
\[
B_p:=\prod_{\substack{r\ge p\\r\ {
m prime}}}b_r.
\]
G42 proves the exact threshold inequality
\[
\boxed{B_p>T_p\qquad(p\ge3\text{ odd prime}).}
\tag{4}
\]

For `p>=5`, use
\[
\prod_i(1-x_i)\ge1-\sum_i x_i
\]
and dominate the prime tail by all odd integers:
\[
\sum_{r\ge p\atop r\ {
m prime}}\frac1{r(r-1)}
\le
\sum_{n=p,p+2,\dots}\frac1{n(n-1)}.
\]
Since
\[
\frac1{n(n-1)}
=\frac{n+1}{n}\frac1{n^2-1}
\le\frac{p+1}{p}\frac1{n^2-1}
\]
and
\[
\sum_{n=p,p+2,\dots}\frac1{n^2-1}=\frac1{2(p-1)},
\]
one gets
\[
B_p\ge1-\frac{p+1}{2p(p-1)}.
\]
Subtracting `T_p` yields
\[
\frac{p^3-5p^2+4p+2}{2p(p-1)(p^2-2)}>0
\]
for `p>=5`. For `p=3`, splitting `3,5` and bounding the odd tail from `7` gives
\[
B_3\ge\frac56\frac{19}{20}\left(1-\frac2{21}\right)
=\frac{1805}{2520}>rac57=T_3.
\]

## 3. Exact downward-exchange theorem

Let `p<q` be odd primes both missing from a base set `D_0`, and put `A=\mathcal A(D_0)`. Up to a common positive factor, the costs of adjoining `p` or `q` are
\[
f_p(A)=a_p(1-A/b_p),\qquad
f_q(A)=a_q(1-A/b_q).
\]

The function
\[
T(t)=\frac{t^2-t-1}{t^2-2}
\]
is strictly increasing for `t>2`, while
\[
r(t):=\frac{a_t}{b_t}
=\frac{t(t-1)^2}{(t-2)(t^2-t-1)}
\]
is strictly decreasing for `t>=3`. At `A=T_p`, adding `p` is neutral, whereas `q` is still harmful because `T_p<T_q`; hence
\[
f_p(T_p)<f_q(T_p).
\]
Moreover
\[
(f_p-f_q)'=-(r_p-r_q)<0.
\]
Therefore
\[
\boxed{A>T_p\implies f_p(A)<f_q(A).}
\tag{5}
\]

Now let `D` be any finite odd-prime support, let `p` be its least missing odd prime, and suppose some `q>p` lies in `D`. Put `D_0=D\setminus\{q\}`. Every prime below `p` still lies in `D_0`, so every prime missing from `D_0` is at least `p`. Consequently
\[
\mathcal A(D_0)\ge B_p>T_p.
\]
By (5),
\[
\boxed{
F((D\setminus\{q\})\cup\{p\})<F(D).
}
\tag{6}
\]
At the same time
\[
P((D\setminus\{q\})\cup\{p\})=P(D)\frac pq<P(D).
\]
Thus every inversion can be exchanged downward while improving both the objective and the feasibility budget.

## 4. Exact optimizer under `N<=X`

Repeated downward exchange transforms any feasible support with `k` primes into the first `k` odd primes, strictly lowering `F` and not increasing the support product.

Let
\[
D_k=\{3,5,\dots,p_k\}
\]
be the first `k` odd primes. For the prefix `D_{k-1}`, the current missing-prime product is exactly `B_{p_k}>T_{p_k}`; hence adding the next prime `p_k` strictly decreases `F`.

Define
\[
K(X):=\max\left\{k:\prod_{j\le k}p_j\le X/2\right\}.
\]
Then
\[
\boxed{
\min_{\substack{4\le N\le X\\2\mid N}}F(N)
=F(D_{K(X)}).
}
\tag{7}
\]
The minimizing **odd-prime support** is exactly the longest feasible initial odd-prime segment. Any additional powers of those odd primes, and also additional powers of `2`, leave `F` unchanged as long as the integer remains `<=X`. A canonical minimizer is the even primorial
\[
N_y=2\prod_{3\le p\le y}p=\prod_{p\le y}p,
\qquad y=p_{K(X)}.
\]

## 5. Sharp asymptotic constant

For `N_y`, the local factors cancel to give
\[
\mathfrak S(N_y)
=2\prod_{3\le p\le y}\frac p{p-1}
\prod_{p>y}\left(1-\frac1{(p-1)^2}\right)
\sim e^\gamma\log y.
\]
Also
\[
\mathcal A(N_y)=\prod_{p>y}\left(1-\frac1{p(p-1)}\right),
\]
and PNT plus partial summation yields
\[
1-\mathcal A(N_y)\sim\frac1{y\log y}.
\]
Therefore
\[
F(N_y)\sim\frac{e^\gamma}{y}.
\]
Since `log N_y=\vartheta(y)\sim y` and the maximal feasible `y` for `N<=X` satisfies `y\sim\log X`, (7) implies
\[
\boxed{
\min_{\substack{4\le N\le X\\2\mid N}}
\mathfrak S(N)(1-\mathcal A(N))
\sim\frac{e^\gamma}{\log X}.
}
\tag{8}
\]
Equivalently,
\[
\boxed{
\liminf_{\substack{N\to\infty\\2\mid N}}
\mathfrak S(N)(1-\mathcal A(N))\log N=e^\gamma.
}
\tag{9}
\]
Thus the Route008 order is not only sharp; its sharp leading constant is `e^gamma`.

## 6. Strengthened Route007 counterexample witness

Using the Route006 exact-triangular decomposition and the arbitrary-log squarefree estimate, (8) gives uniformly
\[
\mathfrak S(N)(N-C_\mu(N))
\ge (e^\gamma-o(1))\frac N{\log N}.
\]
If `N` is a sufficiently large Goldbach counterexample, then
\[
\widetilde r(N)=O(\sqrt N\log^2N)=o(N/\log N),
\]
so
\[
\boxed{
\mathcal E_\triangle(N;\alpha)
\le-(e^\gamma-o(1))\frac N{\log N}.
}
\tag{10}
\]

For
\[
K\asymp\sqrt N(\log N)^L,
\]
the number of nonempty dyadic `k`-blocks is
\[
J=\frac{\log N}{2\log2}+O(\log\log N).
\]
Hence at least one block obeys
\[
\boxed{
\mathcal E_{\triangle,H}(N;\alpha)
\le-igl(2e^\gamma\log2-o(1)\bigr)
\frac N{(\log N)^2}.
}
\tag{11}
\]
Numerically `2 e^gamma log 2 ≈ 2.469...`.

This is a sharper localization target, not a parity-breaking estimate. It says exactly how negative some block must be if a counterexample exists; it does not yet show that no such block exists.

## 7. Independent audit disposition

G43 independently re-derived the threshold `T_p`, proved `B_p>T_p` including the delicate `p=3,5` cases, checked the monotonicity signs and downward exchange, brute-force searched finite supports for exchange violations, verified the exact product-budget optimizer, checked consecutive-primorial gaps in `(8)`, and re-derived the dyadic count and constant `2e^gamma log2=2.46909064980598...`. Verdict: **survives hostile audit**.

G43 also located recent Lee–O'Clarey (Archiv der Mathematik 127 (2026), 153–163) on the related product `A(N)`, but did not locate a published theorem identical to this combined extremizer; that negative search is not a novelty claim.

No local Lean/lake compilation was used.
