# Parent route 007 鈥?every Goldbach counterexample forces a large negative dyadic triangular block

Date: 2026-08-28

Status: **[proved_lemma conditional on the current Route 006 exact-triangular decomposition; independently checked at the strengthened scale by G41]**. This is a localization consequence, not a proof of Goldbach.

## 1. Inputs

Use the exact-triangular decomposition of Route 006 with

\[
\alpha=N^{1/2}(\log N)^{-L},\qquad K=(N-1)/\alpha,
\]

and write

\[
\widetilde r(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n).
\]

Huang鈥揕i define exactly this weighted Goldbach convolution. Route 006 gives, to any prescribed fixed logarithmic accuracy,

\[
\widetilde r(N)=\mathfrak S(N)(N-C_\mu(N))+\mathcal E_\triangle(N;\alpha)
+O_A(N(\log N)^{-A}).
\tag{1}
\]

The unconditional squarefree baseline is used here in Huang–Li's arbitrary-log-saving form. Whenever it is multiplied by `\mathfrak S(N)\ll\log N`, choose the underlying saving exponent one or more powers larger first (for example `A+2` to obtain a final `A`-power saving). This is the G37 quantitative correction to Route 006.

The unconditional squarefree baseline gives

\[
C_\mu(N)\le |C_\mu(N)|\le \mathcal A(N)N+O_A(N(\log N)^{-A}),
\]

hence

\[
\mathfrak S(N)(N-C_\mu(N))
\ge M(N)-O_A(N(\log N)^{-A}),
\tag{2}
\]

where

\[
M(N):=\mathfrak S(N)(1-\mathcal A(N))N.
\]

The independently audited Route008 joint-margin lemma sharpens the earlier separate Huang–Li bounds to

\[
\boxed{M(N)=\mathfrak S(N)(1-\mathcal A(N))N\gg \frac N{\log N}.}
\tag{3}
\]

This order is best possible for the squarefree baseline: on even primorials `N_y=2\prod_{3\le p\le y}p`, Route008/G41 prove

\[
M(N_y)\sim e^\gamma\frac{N_y}{\log N_y}.
\tag{4}
\]

The older bounds `\mathfrak S(N)\gg1` and `1-\mathcal A(N)\gg1/\log^2N` remain valid but are now superseded for the present localization scale.

## 2. Prime-power contamination under a counterexample

Assume `N` has no representation by two genuine primes. Every nonzero term in `r_tilde(N)` then has at least one summand equal to a proper prime power `p^a`, `a>=2`.

There are `O(sqrt(N))` such prime powers below `N`; for a fixed first summand the complementary summand is determined, and each von Mangoldt product is `O((log N)^2)`. Accounting for either side,

\[
\boxed{\widetilde r(N)=O(\sqrt N(\log N)^2).}
\tag{5}
\]

This is `o(M(N))` by the strengthened (3).

Insert (2) and (5) into (1), taking the arbitrary logarithmic accuracy `A` large enough that the accumulated error is `o(N/\log N)`. For every sufficiently large Goldbach counterexample,

\[
\boxed{
\mathcal E_\triangle(N;\alpha)\le-(1-o(1))M(N).
}
\tag{6}
\]

In particular, eventually

\[
\mathcal E_\triangle(N;\alpha)\le-\tfrac12M(N)\le-c\frac N{\log N}
\tag{7}
\]

Thus a counterexample is not merely an arbitrary failure of cancellation: it forces a **macroscopic negative bias of the precise Goldbach-margin scale**.

## 3. Dyadic localization

The `k=1` discrepancy is exactly zero: modulo `1`, the progression sum equals its global mean. Terms with `(k,N)>1` are already isolated as the negligible local/prime-power error in Route 006. Partition the remaining range `2<=k<K` into dyadic intervals

\[
\mathcal K_j=[2^j,2^{j+1})\cap[2,K),
\]

and define

\[
\mathcal E_{\triangle,j}(N)
:=\sum_{\substack{k\in\mathcal K_j\\(k,N)=1}}\mu(k)D_k(N).
\]

The number of nonempty blocks is

\[
J\le 1+\log_2K\ll\log N.
\]

If (7) holds and every block were larger than `-M(N)/(2J)`, their sum would be larger than `-M(N)/2`, contradiction. Hence:

> **Counterexample dyadic-witness lemma.** Every sufficiently large Goldbach counterexample `N` forces at least one dyadic `k`-block `H<=k<2H`, `2<=H<K`, such that
>
> \[
> \boxed{
> \mathcal E_{\triangle,H}(N)
> \le -\frac{M(N)}{2J}
> \le -c'\frac{N}{(\log N)^2}.
> }
> \tag{8}
> \]

The last inequality means a negative quantity of at least an absolute constant times `N/log^2N` in magnitude. G41 independently checked the dyadic block count and this strengthened pigeonhole consequence.

## 4. Raw arithmetic shape inside a dyadic block

On the progression part, write `m=N-n=kr`. For squarefree support,

\[
\mu(k)\mu(kr)=\mu(r)\mu(k)^2,
\]

and `log(k/(kr))=-log r`. Thus a block has a raw Type-II component of the form

\[
-\sum_{k\sim H}\mu(k)^2
\sum_{\substack{r>\alpha\\kr<N\\(k,r)=1}}
\mu(r)(\log r)\Lambda(N-kr),
\tag{9}
\]

minus its exact progression mean. The hyperbolic ranges satisfy roughly

\[
H\cdot R\lesssim N,\qquad R\ge\alpha.
\]

Therefore (8) turns any hypothetical Goldbach exception into a large negative **fixed-target M枚bius鈥損rime bilinear discrepancy in one explicit scale window**.

## 5. Why this helps and what it does not solve

This lemma does not bound any block. Its value is architectural:

- different ranges of `H` can be attacked by different tools;
- ordinary BV should cover only the genuinely sub-square-root modulus part after squarefree expansion;
- structured beyond-square-root distribution may cover special factorizable/smooth modulus packets, but not automatically the M枚bius coefficient here;
- Cauchy/dispersion on the central Type-II range exposes off-diagonal correlations of two prime linear forms;
- very small complementary `k` ranges become fixed-reflection M枚bius鈥損rime correlations and remain parity-sensitive.

Thus a proof of Goldbach would follow if every dyadic block could be given a lower bound `>-cN/log^2N` with a sufficiently small uniform constant (or any `o(N/log^2N)` lower-tail bound) strong enough to contradict the strengthened (8). An exceptional-set theorem corresponds instead to showing that only few targets admit such a bad block.

## 6. Stress tests

- No average over `N` is introduced.
- `k=1` is exactly zero, not silently estimated.
- The dyadic pigeonhole loses one logarithm and no power of `N`.
- The prime-power bound is negligible compared with `M(N)`.
- The lemma depends on the correctness of Route 006; G37 is independently auditing that dependency.
- No local Lean compilation was used.

