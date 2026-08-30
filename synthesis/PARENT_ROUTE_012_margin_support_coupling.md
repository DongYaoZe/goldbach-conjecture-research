# Parent Route 012 — margin–support coupling via the least missing prime

Date: 2026-08-28

Status: **[proved_lemma after G45 hostile audit, with exact dyadic-phase correction]**. This route combines the exact joint-margin extremizer from Route010 with the exact coprimality support in Route006 and the repaired high-`k` Bombieri–Vinogradov wedge in Route011. G45 independently audited the route, supplied the exact power-of-two block count, and proved a small exact strengthening of the q-only margin. It does **not** prove Goldbach.

## 1. Least missing odd prime

For even `N`, define

\[
q=q(N):=\min\{p>2:\ p\ \text{prime},\ p\nmid N\}.
\]

Then every odd prime `p<q` divides `N`.

Recall

\[
\mathfrak S(N)
=2C_2\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2},
\qquad
\mathcal A(N)=
\prod_{\substack{p\nmid N\\p>2}}
\left(1-\frac1{p(p-1)}\right),
\]

and

\[
F(N):=\mathfrak S(N)(1-\mathcal A(N)).
\]

## 2. Exact support-coupled lower bound for the positive margin

Since every odd prime below `q` divides `N`,

\[
\mathfrak S(N)
\ge
2C_2\prod_{3\le p<q}\frac{p-1}{p-2}.
\tag{1}
\]

Since `q\nmid N`, the factor

\[
b_q:=1-\frac1{q(q-1)}
\]

occurs in the product defining `\mathcal A(N)`. All its other factors lie in `(0,1)`, so

\[
\mathcal A(N)\le b_q,
\qquad
1-\mathcal A(N)\ge\frac1{q(q-1)}.
\tag{2}
\]

Combining (1) and (2), define

\[
\boxed{
L(q):=
\frac{2C_2}{q(q-1)}
\prod_{3\le p<q}\frac{p-1}{p-2}.
}
\tag{3}
\]

Then for every even `N`,

\[
\boxed{F(N)\ge L(q(N)).}
\tag{MSC}
\]

This is an exact inequality, not an asymptotic one.

To determine its scale, put

\[
c_p:=1-\frac1{(p-1)^2}
=\frac{p(p-2)}{(p-1)^2},
\qquad
a_p:=\frac{p-1}{p-2}.
\]

The local identity

\[
c_pa_p=\frac p{p-1}
\]

gives

\[
2C_2\prod_{3\le p<q}a_p
=
\left(\prod_{p<q}\frac p{p-1}\right)
\left(\prod_{p\ge q}c_p\right).
\tag{4}
\]

By Mertens' prime-product theorem and absolute convergence of the second product,

\[
2C_2\prod_{3\le p<q}a_p
\sim e^\gamma\log q.
\]

Hence

\[
\boxed{
L(q)\sim e^\gamma\frac{\log q}{q^2}
\qquad(q\to\infty).
}
\tag{5}
\]

G45 gives a small exact strengthening of (MSC). Put
\[
B_{>q}:=\prod_{p>q}b_p.
\]
If `E={p>q:p\mid N}`, write
\[
X=\prod_{p\in E}a_p,\qquad Y=\prod_{p\in E}b_p^{-1}.
\]
Since `a_pb_p>1`, one has `X\ge Y`, while `1\le Y<1/B_{>q}`. Also `B_q:=b_qB_{>q}>1/2`, so `g(y)=y(1-B_qy)` is decreasing for `y\ge1`. Therefore
\[
\boxed{
F(N)>\frac{L(q)}{B_{>q}}>L(q).
}
\tag{5a}
\]
The strengthening is lower-order asymptotically because `B_{>q}\to1`.

Together with Route010,
\[
F(N)\ge \frac{e^\gamma-o(1)}{\log N},
\]
we therefore obtain the audited combined baseline
\[
\boxed{
F(N)
\ge
\max\left\{
\frac{e^\gamma-o(1)}{\log N},
\frac{L(q(N))}{B_{>q(N)}}
\right\}.
}
\tag{6}
\]

The crossover is roughly

\[
q^2/\log q\asymp\log N,
\]

i.e. `q` of order `sqrt(log N loglog N)` up to a constant factor.

## 3. The same `q` removes all earlier complementary moduli

The exact triangular discrepancy of Route006 sums only over `(k,N)=1`.

Because `N` is even, every such `k` is odd. Since every odd prime `p<q` divides `N`, an integer `k>1` with `(k,N)=1` has no prime factor below `q`. Therefore

\[
\boxed{
(k,N)=1,\ k>1
\Longrightarrow
P^-(k)\ge q
\Longrightarrow
k\ge q.
}
\tag{7}
\]

Thus all dyadic blocks lying wholly below `q` are identically empty. This is the support half of the coupling.

A further elementary consequence is

\[
2\prod_{3\le p<q}p\mid N,
\]
so

\[
\vartheta(q^-)+O(1)\le\log N.
\]
By PNT,

\[
q\le(1+o(1))\log N.
\tag{8}
\]

So the least missing prime can never drift beyond logarithmic size.

## 4. Combine with the counterexample baseline

Route010, after the Route006 decomposition and the arbitrary-log squarefree estimate, proves that if a sufficiently large even `N` is a Goldbach counterexample, then

\[
\mathcal E_\triangle(N;\alpha)
\le-(F(N)-o(1/\log N))N.
\tag{9}
\]

Since `F(N)\gg1/\log N`, the error may be absorbed, giving

\[
\mathcal E_\triangle(N;\alpha)
\le-(1-o(1))F(N)N.
\tag{10}
\]

Now invoke Route011 in the repaired order

`truncate g,c -> maximal BV -> extend the main-term tails -> Euler product`.

For every fixed requested `A`, there is a fixed `R=R(A)` for which every dyadic block with

\[
H\ge H_0:=\sqrt N(\log N)^R
\]

satisfies

\[
\mathcal E_{\triangle,H}(N;\alpha)
=O_A(N/\log^A N).
\tag{11}
\]

There are only `O(log N)` such blocks, so choosing `A` large makes their total

\[
o(F(N)N).
\tag{12}
\]

The `k=1` discrepancy is exactly zero. Therefore essentially the whole negative counterexample mass in (10) must lie in blocks satisfying

\[
q\lesssim k< H_0.
\tag{13}
\]

## 5. Support-coupled dyadic witness

Use the standard power-of-two partition

\[
I_H=[H,2H),\qquad H=2^j.
\]

By (7), a block is empty whenever `2H\le q`. By (11), high blocks are negligible once `H\ge H_0`.

For powers of two `H=2^j`, `j\ge1`, G45 gives the exact count
\[
\boxed{
J_q=
\max\left(
0,
\left\lceil\log_2H_0\right\rceil
-\left\lfloor\log_2(q/2)\right\rfloor-1
\right).
}
\tag{14}
\]
Indeed the exact conditions are `H<H_0` and `2H>q`. In particular
\[
J_q\le\frac{\log(2H_0/q)}{\log2}+O(1)
\]
as an asymptotic upper envelope, but `q<2H_0` alone does **not** guarantee `J_q>0` because of the dyadic phase.

If `J_q=0`, every low block is support-empty and every high block is Route011-small, directly contradicting (10)--(12) for a sufficiently large counterexample. Hence a counterexample forces `J_q\ge1`.

Pigeonhole applied to the remaining negative mass then gives some dyadic block with

\[
\boxed{
\mathcal E_{\triangle,H}(N;\alpha)
\le
-(1-o(1))
\frac{F(N)N}{J_q}.
}
\tag{15}
\]

Using (6),
\[
\boxed{
\mathcal E_{\triangle,H}(N;\alpha)
\le
-(1-o(1))
\frac{N}{J_q}
\max\left\{
\frac{e^\gamma}{\log N},
\frac{L(q)}{B_{>q}}
\right\}.
}
\tag{MSC-W}
\]

This is the sharpened margin-support witness.

Ignoring the harmless `log 2` endpoint correction and lower-order logarithms in `H_0`,

Through the range where `\log q=o(\log N)`, this simplifies to

\[
J_q
\sim
\frac{\frac12\log N-\log q}{\log2}.
\tag{16}
\]

More generally one should retain the exact upper bound (14).

Therefore the second branch has approximate scale

\[
\boxed{
-2e^\gamma\log2\,
\frac{N\log q}{q^2\log N}
}
\tag{17}
\]

whenever `L(q)` dominates the global Route010 baseline.

## 6. Regimes

### 6.1 Fixed or bounded `q`

If `q` is fixed, `L(q)>0` is an absolute constant depending only on `q`, and (MSC-W) forces a block of size

\[
\boxed{
\mathcal E_{\triangle,H}
\le -c_q\frac N{\log N}.
}
\tag{18}
\]

This is one full logarithm larger than the universal Route010 witness `-const*N/log^2N`.

### 6.2 Moderately growing `q`

When

\[
q^2/\log q=o(\log N),
\]

the support-coupled branch dominates, giving

\[
|\mathcal E_{\triangle,H}|
\gg
\frac{N\log q}{q^2\log N}.
\tag{19}
\]

### 6.3 Primorial-like worst case

When `q` is near the first omitted prime of a maximal primorial support, `q\asymp\log N`. Then `L(q)` is smaller than the global extremal baseline, so Route010 takes over and recovers the sharp universal scale

\[
\left(2e^\gamma\log2-o(1)\right)\frac N{\log^2N}.
\tag{20}
\]

Thus Route012 does not contradict the sharpness of Route010; it strengthens only the non-primorial support regimes.

## 7. What this does and does not solve

The lemma makes the small-`k` obstruction substantially more rigid:

- an early eligible small prime `q` forces a much larger positive baseline;
- the same divisibility data forbids every `k<q`;
- Route011 removes all sufficiently high `k` blocks;
- therefore a counterexample must produce a quantitatively large negative reflected Möbius-prime block inside a support-dependent middle window.

However, no existing theorem currently rules out the required block uniformly for every fixed target `N`. In particular, for fixed `q` one still encounters sums of the shape

\[
\sum_d \mu(d)\log d\,\Lambda(N-qd)
\]

or their squarefree refinements. Proving these are `o(N/log N)` with the required one-sided uniformity would be genuinely new parity-sensitive information.

## 8. Audit targets

A hostile audit should attack:

1. the exact inequality `F(N)>=L(q(N))` and its `e^gamma log q/q^2` asymptotic;
2. the claim `(k,N)=1, k>1 => k>=q` including the even `k` issue;
3. the primorial divisibility consequence `q<=(1+o(1))log N`;
4. subtraction of the Route011 high-block aggregate from the negative Route010 counterexample baseline;
5. the exact audited dyadic count in (14), including the `J_q=0` contradiction phase and constants in (14)--(20);
6. whether any endpoint block around `q` or `H_0` can invalidate the pigeonhole formulation.

No local Lean/lake compilation is required or permitted for this route.
