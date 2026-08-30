# Parent Route 014 — budgeted one-hole extremizer

Date: 2026-08-28

Status: **[proved_lemma_after_G47_hostile_audit]**. This refines Routes 010, 012 and 013 by imposing the actual support-product budget of an integer `N`. G47 found no counterexample to the budget-preserving support reduction or leading two-parameter asymptotic, but required an explicit feasibility side condition, a PNT bridge in the transition cutoff proof, and additive-error bookkeeping before claiming lower-order strict improvements. It is a structural extremal result only; it does not estimate the remaining parity-sensitive block and does not prove Goldbach.

## 1. Setup

For a finite odd-prime support `D`, use

\[
F(D)=2C_2\prod_{p\in D}a_p
\left(1-\frac{A_0}{\prod_{p\in D}b_p}\right),
\quad
a_p=\frac{p-1}{p-2},
\quad
b_p=1-\frac1{p(p-1)}.
\]

Fix an odd prime `q` and a budget `X>0`. Consider supports satisfying

\[
p<q\Rightarrow p\in D,\qquad q\notin D,
\tag{1}
\]

and

\[
\sum_{p\in D}\log p\le X.
\tag{2}
\]

For an actual even integer `N` with least missing odd prime `q=q(N)`, its odd support satisfies (2) with

\[
X=\log(N/2).
\]

Prime powers do not affect `F(D)` and only consume additional integer size, so support products are the relevant budget.

The admissible class is nonempty only if the forced support below `q` fits the budget:

\[
\boxed{X\ge \vartheta(q^-)-\log 2.}
\tag{2a}
\]

This is automatic for an actual integer with least missing prime `q`, since
\(2\prod_{3\le p<q}p\mid N\).

Define

\[
M(q,X):=\inf F(D)
\]

over (1)--(2). For fixed finite `X` the feasible support family is finite whenever nonempty, so this infimum is a minimum.

## 2. Budget-preserving one-hole reduction

Use the deletion/exchange descent of Route013.

If `q<p<r`, `p` is missing and `r` is included, either deleting `r` does not increase `F`, or replacing `r` by `p` strictly decreases `F` by Route010's exact threshold/exchange lemma.

Both operations also do not increase the budget:

- deletion subtracts `log r`;
- exchange replaces `log r` by the smaller `log p`.

Therefore every admissible support can be transformed, without increasing either `F` or the budget, into a one-hole prefix

\[
D_{q,y}=\{3\le p<q\}\cup\{q<p\le y\}.
\tag{3}
\]

Consequently the budgeted minimum is attained among one-hole prefixes satisfying

\[
\sum_{p\in D_{q,y}}\log p\le X.
\tag{4}
\]

Let `Y(q,X)` be the largest prime cutoff allowed by (4). In terms of Chebyshev's function,

\[
\vartheta(Y)-\log 2-\log q\le X
\tag{5}
\]

(up to the harmless convention when `Y<q`). For the actual integer budget `X=log(N/2)`, this is equivalently

\[
\vartheta(Y)-\log q\le\log N.
\tag{6}
\]

If both `q,N\to\infty`, PNT and `q\le(1+o(1))log N` give

\[
Y(q,\log(N/2))=(1+o(1))\log N.
\tag{7}
\]

## 3. Where the budgeted optimum occurs

Along the prefix, adjoining the next prime `p` lowers `F` iff

\[
b_qB_p>T_p,
\quad
B_p=\prod_{r\ge p}b_r,
\quad
T_p=\frac{p^2-p-1}{p^2-2}.
\tag{8}
\]

Route013 proves that for every fixed `epsilon>0` and all sufficiently large `q`, every next-prime addition with

\[
p\le(1-\epsilon)q^2
\]

lowers `F`, while every addition with

\[
p\ge(1+\epsilon)q^2
\]

raises `F`.

Therefore, under a prefix cap `Y`, any minimizing cutoff `y_*(q,X)` satisfies

\[
\boxed{
y_*(q,X)=(1+o(1))\min\{q^2,Y(q,X)\}
}
\tag{9}
\]

uniformly along growing parameter sequences in the following standard sense:

- if `Y/q^2\le1-epsilon` eventually, all feasible additions are beneficial, so the optimum is the budget endpoint `Y`;
- if `Y/q^2\ge1+epsilon` eventually, the unconstrained Route013 minimizer is feasible and lies at `(1+o(1))q^2`;
- if `Y/q^2\to1`, one still needs an explicit lower-side bridge. Fix `epsilon>0`. If a minimizing cutoff lay below `(1-epsilon)min(q^2,Y)` along a subsequence, then for large `q` it lies a fixed proportion below `q^2`. PNT supplies a prime in a fixed-proportion interval above the alleged minimizer but below both the budget cap and Route013's uniform beneficial-addition threshold. Successively adjoining next primes through that point strictly lowers `F`, contradiction. The upper side follows by deleting the last included prime if the minimizer lies above `(1+epsilon)q^2`.

No monotonicity inside the `o(q^2)` transition window is assumed.

For actual `N`, put

\[
y:=\min\{q^2,\log N\}.
\tag{10}
\]

Then the minimizing cutoff is `(1+o(1))y` whenever `q\to\infty`.

## 4. Evaluate the two-parameter minimum

For a one-hole prefix,

\[
F(D_{q,y})
=
\frac{\mathfrak S_{\rm pref}(y)}{a_q}
\left(1-b_qB_y^+\right),
\quad
B_y^+=\prod_{p>y}b_p.
\tag{11}
\]

PNT/Mertens give, uniformly when `y,q\to\infty`,

\[
\mathfrak S_{\rm pref}(y)
=(e^\gamma+o(1))\log y,
\quad
a_q=1+o(1),
\tag{12}
\]

and

\[
1-b_qB_y^+
=
\frac{1+o(1)}{q^2}
+
\frac{1+o(1)}{y\log y},
\tag{13}
\]

where the product cross-term is lower order. Therefore

\[
\boxed{
M(q,X)
=(e^\gamma+o(1))
\left(
\frac{\log y_*}{q^2}+\frac1{y_*}
\right).
}
\tag{14}
\]

For the actual integer budget and `q\to\infty`, `y_*=(1+o(1))min(q^2,log N)`, hence the leading-order form

\[
\boxed{
F(N)\ge
(e^\gamma-o(1))
\left[
\frac{\log y}{q^2}+\frac1y
\right],
\qquad
y=\min\{q^2,\log N\}.
}
\tag{BUDGET-MARGIN}
\]

For claims that isolate the lower-order positive term, use the stronger additive expansion audited by G47. A standard strong Mertens-product remainder (for example Dusart, *Ramanujan J.* 45 (2018), Theorem 5.9) gives

\[
\boxed{
M(q,\log(N/2))
=e^\gamma\frac{\log y}{q^2}
+\frac{e^\gamma}{y}
+o(1/y),
\qquad y=\min\{q^2,\log N\}.
}
\tag{14a}
\]

The coarse multiplicative `o(1)` form alone is not precise enough to certify a smaller additive improvement when the two terms have different orders.

### Regime A: `q^2<=log N`

Then `y=q^2` and

\[
F(N)\ge
(2e^\gamma-o(1))\frac{\log q}{q^2}
+
(e^\gamma-o(1))\frac1{q^2}.
\tag{15}
\]

The first term is Route013; the second is its lower-order tail contribution.

### Regime B: `q^2>=log N`

Then `y=log N` and

\[
\boxed{
F(N)\ge
(e^\gamma-o(1))
\left(
\frac1{\log N}
+\frac{\log\log N}{q^2}
\right).
}
\tag{16}
\]

At the level of leading expressions this retains the global tail and the forced `q`-hole simultaneously. A literal lower-order statement that it *strictly* refines both older bounds requires the additive form (14a), not merely the coarse multiplicative `o(1)` form. Compared with G46's sharpened unbudgeted Route013 expansion, equality occurs at the exact transition `q^2/log N -> 1`; the genuine budget gain is strict once the budget cap binds by a fixed factor.

At `q^2\sim\log N=:L`, (16) instead gives

\[
F(N)\ge(e^\gamma-o(1))\frac{1+\log L}{L}
=(e^\gamma-o(1))\frac{1+\log\log N}{\log N}.
\]

Thus the transition margin is of order `e^gamma loglog N/log N`, not `2e^gamma/log N`. This agrees with Route013 because `2e^gamma log q/q^2 = e^gamma log L/L` when `q^2=L`; the additional `e^gamma/L` comes from the missing-prime tail above the budget endpoint. The previous prose description was an arithmetic interpretation error; equation (16) itself was correct.

## 5. Counterexample witness consequence

Combining (BUDGET-MARGIN) with the proved Route011 high-k exclusion and the exact Route012 dyadic count `J_q`, any sufficiently large Goldbach counterexample with `q\to\infty` and `J_q>=1` must force some remaining block

\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le
-(e^\gamma-o(1))
\frac N{J_q}
\left[
\frac{\log y}{q^2}+\frac1y
\right],
\quad y=\min\{q^2,\log N\}.
}
\tag{17}
\]

If `J_q=0`, Route012 already gives an immediate contradiction.

This improves localization/required negative mass in the transition `q^2~log N`, but it still does not estimate the parity-sensitive reflected block itself.

## 6. Audit cautions

1. This uses only support-product budget; actual prime powers can only reduce available support budget and therefore cannot make the minimum smaller.
2. Equation (9) is asymptotic and is not an explicit small-q threshold theorem.
3. The `1/(y log y)` tail requires the standard PNT prime-tail asymptotic uniformly along `y->infinity`.
4. No claim is made that the improvement changes the universal worst-case constant of Route010; the primorial-like regime `q~log N` still has leading worst scale `e^gamma/log N`.
5. This route does not address the parity barrier itself.
