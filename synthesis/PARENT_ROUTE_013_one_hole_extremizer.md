# Parent Route 013 — exact one-hole support reduction and asymptotic `2 e^gamma log q / q^2` margin

Date: 2026-08-28

Status: **[proved_lemma after G46 hostile audit]**. G46 independently re-derived the support descent, threshold and constants. Two proof bridges are made explicit below: the lower cutoff uses a fixed-proportion PNT prime interval, and the dyadic consequence uses G45's actual positive block count `J_q`. G46 also audited the sharper second-order asymptotic. This is a support-extremal theorem, not a proof of Goldbach.

## 1. Constrained support problem

For a finite odd-prime support `D`, write

\[
F(D)=2C_2\prod_{p\in D}a_p
\left(1-\frac{A_0}{\prod_{p\in D}b_p}\right),
\]
where
\[
a_p=\frac{p-1}{p-2},\qquad
b_p=1-\frac1{p(p-1)},\qquad
A_0=\prod_{p>2}b_p.
\]

Fix an odd prime `q`. Consider finite supports satisfying

\[
p<q\Longrightarrow p\in D,
\qquad q\notin D.
\tag{1}
\]

These are exactly the possible odd-prime supports of integers whose least missing odd prime is `q`.

Let

\[
M(q):=\inf_{D\text{ satisfying }(1)}F(D).
\tag{2}
\]

We will show the infimum is attained by a support that is an initial prime segment with one forced hole at `q`, and

\[
\boxed{
M(q)\sim 2e^\gamma\frac{\log q}{q^2}.
}
\tag{OH}
\]

Thus every even `N` with least missing odd prime `q(N)=q` satisfies

\[
F(N)\ge M(q),
\]
and if `q\to\infty`,
\[
F(N)\ge(2e^\gamma-o(1))\frac{\log q}{q^2}.
\tag{3}
\]

## 2. Any constrained support can be improved to a one-hole prefix

Use Route010's exact one-prime threshold

\[
T_p=\frac{p^2-p-1}{p^2-2},
\]
which is strictly increasing in `p`, and its downward-exchange statement:
if `p<r`, `p` is missing, `r` is present, and the missing-prime product `A` for the common base satisfies `A>T_p`, then replacing `r` by `p` strictly lowers `F`.

Take any constrained support `D` and suppose there exist primes
\[
q<p<r,\qquad p\notin D,\quad r\in D.
\]
Put `D_0=D\setminus\{r\}` and let `A=A(D_0)` be its missing-prime product.

There are two cases.

1. If
   \[
   F(D_0)\le F(D),
   \]
   deleting `r` already does not increase the objective.

2. If
   \[
   F(D_0)>F(D),
   \]
   then adding `r` to `D_0` strictly lowered `F`. By the exact one-prime criterion this means
   \[
   A>T_r.
   \]
   Since `T_p<T_r`, we also have `A>T_p`. Route010's two-prime exchange therefore gives
   \[
   F(D_0\cup\{p\})<F(D_0\cup\{r\})=F(D).
   \]

Thus every inversion `p` missing below an included `r` can be removed without increasing `F`, and strictly decreases it unless the deletion case happens to be an equality.

Iterating finitely transforms any constrained finite support into

\[
\boxed{
D_{q,y}:=\{p<q\}\cup\{q<p\le y\}
}
\tag{4}
\]
for some prime cutoff `y\ge q` (with `y=q` meaning no primes above `q`), without increasing `F`.

Consequently

\[
\boxed{
M(q)=\min_{y\ge q\text{ prime cutoff}}F(D_{q,y}).
}
\tag{5}
\]

The minimum exists because the prefix values eventually grow: their singular-series factor is asymptotic to `e^gamma log y` while the forced missing `q` leaves `1-\mathcal A` bounded below by `1/(q(q-1))`.

## 3. Exact prefix formula

Let

\[
B_y^+:=\prod_{p>y}b_p.
\]
For `y\ge q`, `D_{q,y}` contains every odd prime up to `y` except `q`. Hence

\[
\mathcal A(D_{q,y})=b_qB_y^+.
\tag{6}
\]

If
\[
\mathfrak S_{\rm pref}(y)
:=2C_2\prod_{3\le p\le y}a_p,
\]
then
\[
\mathfrak S(D_{q,y})
=\frac{\mathfrak S_{\rm pref}(y)}{a_q}.
\tag{7}
\]
Therefore

\[
\boxed{
F(D_{q,y})
=
\frac{\mathfrak S_{\rm pref}(y)}{a_q}
\left(1-b_qB_y^+\right).
}
\tag{8}
\]

## 4. Marginal threshold along the one-hole prefix

Suppose the next prime to be adjoined is `p>q`. Before adjoining `p`, the missing-prime product is exactly

\[
A=b_qB_p,
\qquad
B_p:=\prod_{r\ge p}b_r.
\]
The exact Route010 addition criterion says adjoining `p` lowers `F` iff

\[
\boxed{b_qB_p>T_p.}
\tag{9}
\]

We now locate this threshold.

Write
\[
\delta_q:=1-b_q=\frac1{q(q-1)}
=\frac{1+o(1)}{q^2}.
\tag{10}
\]
By PNT and partial summation,
\[
1-B_p
\sim\sum_{r\ge p}\frac1{r(r-1)}
\sim\frac1{p\log p},
\tag{11}
\]
and in particular uniformly for large `p`,
\[
1-B_p=O\!\left(\frac1{p\log p}\right).
\tag{12}
\]
Also
\[
1-T_p
=\frac{p-1}{p^2-2}
=\frac{1+o(1)}p.
\tag{13}
\]

Fix `epsilon>0`.

### Below `(1-epsilon)q^2`

For
\[
q<p\le(1-\epsilon)q^2,
\]
we have
\[
\delta_q\le\frac{1-\epsilon+o(1)}p,
\]
while the tail contribution `1-B_p=O(1/(p\log p))=o(1/p)`. Therefore
\[
1-b_qB_p
=\delta_q+(1-B_p)-\delta_q(1-B_p)
<\frac{1-o_\epsilon(1)}p
<1-T_p
\]
for all sufficiently large `q`. Hence
\[
\boxed{b_qB_p>T_p}
\]
uniformly in this range: every such next-prime addition lowers `F`.

### Above `(1+epsilon)q^2`

For
\[
p\ge(1+\epsilon)q^2,
\]
we already have
\[
1-b_qB_p\ge1-b_q=\delta_q
>\frac{1+o_\epsilon(1)}p
>1-T_p
\]
for all sufficiently large `q`. Hence
\[
\boxed{b_qB_p<T_p}
\]
uniformly in this range: every such next-prime addition raises `F`.

For the lower side, one extra bridge is needed. Use the beneficial theorem with `epsilon/2`. If a minimizing cutoff had `y_q<(1-epsilon)q^2`, PNT supplies a prime in the fixed-proportion interval

\[
((1-\epsilon)q^2,(1-\epsilon/2)q^2]
\]

for sufficiently large `q`. Starting at the alleged minimizer, successively adjoin every next prime through such a prime. Every addition lies below `(1-epsilon/2)q^2`, hence is strictly beneficial, contradicting minimality.

Therefore every minimizing prefix cutoff satisfies

\[
\boxed{y_q=(1+o(1))q^2.}
\tag{14}
\]

No monotonicity of `b_qB_p-T_p` inside the narrow transition window is required.

## 5. Evaluate the minimum

For `y=y_q=(1+o(1))q^2`, Mertens' prime-product theorem and the same local cancellation as Route010 give
\[
\mathfrak S_{\rm pref}(y)
\sim e^\gamma\log y
\sim2e^\gamma\log q.
\tag{15}
\]
Also `a_q=1+O(1/q)`, so dividing by `a_q` does not alter the main term.

From (6), (10), and (11),
\[
1-b_qB_y^+
=\frac{1+o(1)}{q^2}
+O\!\left(\frac1{q^2\log q}\right)
=\frac{1+o(1)}{q^2}.
\tag{16}
\]

Substituting into (8),
\[
\boxed{
M(q)
=(2e^\gamma+o(1))\frac{\log q}{q^2}.
}
\tag{17}
\]
This proves (OH), conditional only on the already-audited Route010 exchange lemma plus standard PNT/Mertens tail estimates.

## 5A. Audited second-order asymptotic

G46 observed that the same argument yields one additional term. A standard strong Mertens-product error gives

\[
\frac{\mathfrak S_{\rm pref}(y_q)}{a_q}
=2e^\gamma\log q+o(1),
\]

because `y_q/q^2->1`. Moreover

\[
q^2(1-b_q)=1+O(1/q),
\]

while the prime tail gives

\[
q^2(1-B_{y_q}^+)
=\frac1{2\log q}+o\!\left(\frac1{\log q}\right).
\]

The product cross-term is lower order. Hence

\[
\boxed{
M(q)=\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
}
\tag{17a}
\]

This refinement uses a standard unconditional strong Mertens-product remainder; G46 cites Dusart, *Ramanujan Journal* 45 (2018), Theorem 5.9, as an explicit source. Only the leading `2e^gamma` term is needed later.

## 6. Strengthened Route012 baseline and witness

Route012 used the elementary exact lower bound
\[
L(q)\sim e^\gamma\frac{\log q}{q^2}.
\]
Route013 improves this, whenever `q\to\infty`, to
\[
\boxed{
F(N)
\ge
\max\left\{
\frac{e^\gamma-o(1)}{\log N},
(2e^\gamma-o(1))\frac{\log q}{q^2}
\right\}.
}
\tag{18}
\]

Combining with the repaired Route011 high-`k` exclusion and G45's exact Route012 count
\[
J_q=
\max\left(0,
\left\lceil\log_2H_0\right\rceil
-\left\lfloor\log_2(q/2)\right\rfloor-1
\right),
\]
a sufficiently large counterexample cannot have `J_q=0`; in that case all low blocks are support-empty and all high blocks are Route011-small. Hence a counterexample forces `J_q>=1`, and some remaining block satisfies
\[
\boxed{
\mathcal E_{\triangle,H}(N)
\le
-(1-o(1))\frac N{J_q}
\max\left\{
\frac{e^\gamma}{\log N},
2e^\gamma\frac{\log q}{q^2}
\right\}.
}
\tag{19}
\]

When the one-hole branch dominates and `\log q=o(\log N)`, this has leading scale
\[
\boxed{
-4e^\gamma\log2\,
\frac{N\log q}{q^2\log N}.
}
\tag{20}
\]

For fixed `q`, use the exact positive constant `M(q)` rather than the asymptotic (17); the conclusion remains a `-c_qN/log N` block.

## 7. What remains open

This strengthens the amount of parity-sensitive cancellation a counterexample must exhibit, but it does not estimate the remaining reflected Möbius-prime blocks. The analytic bottleneck remains a fixed-target signed Type-II/bilinear cancellation theorem.

## 8. Audit targets

A hostile audit should attack:

1. the deletion-or-exchange argument reducing arbitrary constrained supports to a one-hole prefix;
2. existence of the constrained minimum and whether prime powers can matter (they should not, since `F` depends only on support);
3. the exact marginal product `b_qB_p` and threshold direction;
4. uniformity of the `p<(1-epsilon)q^2` and `p>(1+epsilon)q^2` estimates;
5. the conclusion `y_q=(1+o(1))q^2` without assuming unproved monotonicity through the transition window;
6. the constant `2e^gamma` in (17) and `4e^gamma log2` in (20);
7. compatibility with Route010's global sharp primorial extremizer.

No local Lean/lake compilation is needed or permitted.
