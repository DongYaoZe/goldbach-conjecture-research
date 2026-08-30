# G41 RESULT — hostile audit of the Route008 joint positivity margin

Date: 2026-08-28
Task: `goldbach-g41-260828`

## Verdict

**The claimed joint lower bound survives the hostile audit.** I found no divisor-set, constant-uniformity, PNT/Mertens, sign, or dyadic-localization defect that refutes

\[
\boxed{\mathfrak S(N)(1-\mathcal A(N))\gg \frac1{\log N}}
\]

for sufficiently large even `N`, with an absolute implied constant.

More strongly, the order `1/log N` is essentially **best possible**: for the even primorial family

\[
N_z=2\prod_{3\le p\le z}p,
\]

one has

\[
\boxed{\mathfrak S(N_z)(1-\mathcal A(N_z))\sim \frac{e^\gamma}{\log N_z}}.
\]

Thus no uniform strengthening by any factor tending to infinity can hold.

The Route007 consequence also survives: assuming the current Route006 exact-triangular decomposition and Huang–Li's arbitrary-log squarefree estimate, every sufficiently large Goldbach counterexample would force

\[
\mathcal E_\triangle(N;\alpha)\le -c\frac N{\log N},
\]

and hence some dyadic `k`-block would satisfy

\[
\mathcal E_{\triangle,H}(N;\alpha)\le -c'\frac N{(\log N)^2}.
\]

This is a localization consequence, **not a proof of Goldbach**: no lower bound ruling out such negative blocks is proved here.

### Status recommendations

- Joint margin `(JMG)`: **`[proved_lemma]`** at PNT/Mertens level.
- Sharpness on primorials: **`[proved_lemma]`**.
- Route007 strengthened counterexample witness: **`[proved_lemma]` conditional on the current Route006 exact decomposition and its already stated arbitrary-log squarefree baseline**.
- Literature novelty: **open**; the search found no exact prior statement, but absence of a search hit is not a novelty proof.

## 1. Definitions

For even `N`,

\[
\mathfrak S(N)=2C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\qquad
C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)>0,
\]

and

\[
\mathcal A(N)=\prod_{\substack{p\nmid N\\p>2}}
\left(1-\frac1{p(p-1)}\right).
\]

Put

\[
x_p=\frac1{p(p-1)}.
\]

The product defining `A(N)` converges to a positive number because `sum_p x_p<infinity`.

## 2. Least missing prime and singular-series boost

Let `q` be the least odd prime not dividing `N`. Then every odd prime `p<q` divides `N`, so

\[
\mathfrak S(N)\ge 2C_2\prod_{3\le p<q}\frac{p-1}{p-2}.
\]

For every `p>2`,

\[
\frac{p-1}{p-2}
=\frac{p}{p-1}\left(1-\frac1{(p-1)^2}\right)^{-1}
>\frac{p}{p-1}.
\]

Mertens' prime product theorem therefore gives an absolute `c_1>0` such that

\[
\boxed{\mathfrak S(N)\ge c_1\log q}
\]

for all sufficiently large `q`; shrinking `c_1` handles the finitely many bounded `q`.

Since `q` is itself a missing prime in the Euler product for `A(N)`,

\[
\mathcal A(N)\le 1-x_q,
\]

hence

\[
\boxed{1-\mathcal A(N)\ge x_q=\frac1{q(q-1)}>\frac1{q^2}}.
\]

Both constants are absolute.

## 3. Universal missing-prime tail

Write

\[
L=\log N,\qquad y=CL,
\]

where `C` is one fixed sufficiently large absolute constant.

PNT plus partial summation gives

\[
\sum_{p>y}\frac1{p^2}\sim\frac1{y\log y}.
\]

Because `x_p>=1/p^2`, for all sufficiently large `y` we may fix the one-sided bound

\[
\sum_{p>y}x_p\ge\frac1{2y\log y}.
\tag{1}
\]

Let `m` be the number of distinct prime divisors of `N` exceeding `y`. Their product divides `N` and is greater than `y^m`; therefore

\[
m\le\frac{L}{\log y}.
\tag{2}
\]

Since `x_p` decreases,

\[
\sum_{\substack{p>y\\p\mid N}}x_p
\le \frac{L}{\log y}\frac1{y(y-1)}.
\tag{3}
\]

For large `y`, `y/(y-1)<=2`. Substituting `y=CL` into (1) and (3),

\[
\sum_{p>y}x_p\ge\frac1{2CL\log y},
\]

whereas

\[
\sum_{\substack{p>y\\p\mid N}}x_p
\le\frac{2}{C^2L\log y}.
\]

Thus any fixed `C>=8` is already sufficient after increasing the threshold in `N`; for instance it leaves

\[
T_N:=\sum_{\substack{p>y\\p\nmid N}}x_p
\ge \frac1{4CL\log y}
\gg\frac1{L\log L}.
\tag{4}
\]

This directly answers the main hostile question about large prime divisors of `N`: their total number is too small, by the product-size constraint, to erase more than a fixed fraction of the prime-square reciprocal tail.

Now

\[
\mathcal A(N)\le \exp\left(-\sum_{p\nmid N,p>2}x_p\right)\le e^{-T_N}.
\]

Since `T_N=o(1)`, eventually `1-e^{-T_N}>=T_N/2`. Hence

\[
\boxed{1-\mathcal A(N)\gg\frac1{\log N\log\log N}}.
\tag{5}
\]

Only ordinary PNT/partial summation is used here. No short-interval or arithmetic-progression PNT is required.

## 4. Optimization in the least missing prime

Combining the preceding estimates, for fixed absolute constants `a,b>0`,

\[
\mathfrak S(N)(1-\mathcal A(N))
\ge (\log q)\max\left(\frac a{q^2},\frac b{L\log L}\right).
\tag{6}
\]

Set

\[
Q=\sqrt{L\log L}.
\]

The function `log t/t^2` is decreasing for `t>=3` because its derivative is `(1-2 log t)/t^3<0`.

If `q<=Q`, then

\[
\frac{\log q}{q^2}\ge\frac{\log Q}{Q^2}
=\frac{\log Q}{L\log L}\asymp\frac1L.
\]

If `q>Q`, then

\[
\frac{\log q}{L\log L}\ge\frac{\log Q}{L\log L}\asymp\frac1L.
\]

Therefore

\[
\boxed{\mathfrak S(N)(1-\mathcal A(N))\gg\frac1{\log N}}.
\]

The two lower-bound constants need not match; taking their minimum only changes the final absolute constant.

## 5. Sharpness: primorials attain the `1/log N` scale

Let

\[
N_z=2\prod_{3\le p\le z}p.
\]

By PNT,

\[
\log N_z=\vartheta(z)\sim z.
\tag{7}
\]

Define

\[
C_2(z)=\prod_{3\le p\le z}\left(1-\frac1{(p-1)^2}\right).
\]

Using the exact local identity from Section 2,

\[
\mathfrak S(N_z)
=2\frac{C_2}{C_2(z)}\prod_{3\le p\le z}\frac p{p-1}.
\]

Since `C_2(z)->C_2` and Mertens gives

\[
\prod_{p\le z}\frac p{p-1}\sim e^\gamma\log z,
\]

the missing `p=2` factor cancels the leading factor 2, giving

\[
\mathfrak S(N_z)\sim e^\gamma\log z.
\tag{8}
\]

For this family every odd prime `p<=z` divides `N_z`, so

\[
\mathcal A(N_z)=\prod_{p>z}(1-x_p).
\]

PNT and partial summation give

\[
\sum_{p>z}x_p\sim\frac1{z\log z}.
\]

Moreover `sum_{p>z}x_p^2` is negligible relative to this, so expanding the logarithm of the convergent product yields

\[
1-\mathcal A(N_z)\sim\frac1{z\log z}.
\tag{9}
\]

Multiplying (8) and (9), then using (7),

\[
\boxed{
\mathfrak S(N_z)(1-\mathcal A(N_z))
\sim\frac{e^\gamma}{z}
\sim\frac{e^\gamma}{\log N_z}.
}
\]

So the Route008 order is sharp.

A finite stress script, `joint_margin_stress.py`, also tested primorial and one-hole divisor sets. With Euler products truncated at all odd primes up to two million, representative values of

\[
\mathfrak S(N)(1-\mathcal A(N))\log N
\]

were `1.4477` at primorial cutoff `z=499`, `1.5349` at `z=1999`, and `1.5902` at `z=9999`, moving toward `e^gamma≈1.78107`. Exhaustive single-hole searches through `z=4999` did not drive the normalized quantity toward zero. This computation is only a stress test; the asymptotic proof above is decisive.

## 6. Upper bound for the singular series and the squarefree error

Route008 Section 5 says to choose the Huang–Li squarefree saving with enough slack before multiplying by `S(N)`. That is correct, but a self-contained version should explicitly state an upper bound for `S(N)`.

For even `N`, using the same local factorization,

\[
\mathfrak S(N)
=2\frac{C_2}{\prod_{p\mid N,p>2}(1-(p-1)^{-2})}
\prod_{p\mid N,p>2}\frac p{p-1}.
\]

The finite denominator product is at least the full infinite product `C_2`, hence

\[
\mathfrak S(N)
\le2\prod_{p\mid N,p>2}\frac p{p-1}
=\frac N{\varphi(N)}.
\]

Thus the standard maximal-order estimate gives

\[
\boxed{\mathfrak S(N)\ll\log\log N}
\]

(and the weaker `S(N)<<log N` is more than enough).

Huang–Li's squarefree estimate in the form imported by the current Route006 is, for every fixed `B>0`,

\[
U(N):=\sum_{n<N}\Lambda(n)\mu^2(N-n)
=\mathcal A(N)N+O_B(N/\log^B N).
\]

Since

\[
C_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n)
\]

satisfies `C_mu(N)<=|C_mu(N)|<=U(N)`, we obtain

\[
N-C_\mu(N)
\ge(1-\mathcal A(N))N-O_B(N/\log^B N).
\]

Multiplying by `S(N)` and choosing, say, `B=3` (or larger) gives an error

\[
O\left(\frac{N\log\log N}{\log^B N}\right)=o(N/\log N).
\]

The joint margin therefore yields

\[
\boxed{\mathfrak S(N)(N-C_\mu(N))\gg\frac N{\log N}}.
\tag{10}
\]

This repairs the only presentation omission I found in Route008: the consequence is valid, but the singular-series upper bound should be recalled explicitly at that point.

## 7. Consequence for a hypothetical Goldbach counterexample

The current Route006 exact-triangular decomposition has the form

\[
\widetilde r(N)
=\mathfrak S(N)(N-C_\mu(N))
+\mathcal E_\triangle(N;\alpha)
+O_A(N/\log^A N),
\tag{11}
\]

with

\[
\alpha=\frac{\sqrt N}{\log^L N},
\qquad
K=\frac{N-1}{\alpha}\asymp\sqrt N\log^L N,
\]

for one sufficiently large fixed `L`.

Suppose `N` is a Goldbach counterexample. Then every nonzero term of

\[
\widetilde r(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n)
\]

has at least one summand equal to a proper prime power `p^a`, `a>=2`. There are `O(sqrt N)` such prime powers below `N`; the complementary summand is then determined, and every weight is `O(log^2 N)`. Allowing either side to be the proper prime power gives

\[
\widetilde r(N)=O(\sqrt N\log^2 N)=o(N/\log N).
\tag{12}
\]

Take `A>2`. Combining (10), (11), and (12), every sufficiently large counterexample must satisfy

\[
\boxed{\mathcal E_\triangle(N;\alpha)\le-c\frac N{\log N}}
\tag{13}
\]

for some fixed `c>0`.

No sign mistake was found: the large positive baseline in (10) must be cancelled by a large **negative** triangular discrepancy if the weighted Goldbach convolution is only prime-power contamination.

## 8. Dyadic localization

By definition, `E_triangle` is already restricted to `(k,N)=1`. The `k=1` discrepancy is exactly zero. Partition `2<=k<K` into dyadic blocks.

For fixed `L`, the number `J` of nonempty blocks satisfies

\[
J\le1+\log_2 K=O(\log N).
\]

Indeed, after increasing the `N` threshold depending on the fixed `L`, `K<N`, so an absolute block-count constant is available.

If the sum of the `J` blocks is at most `-cN/log N`, at least one block must be at most its average negative size. Therefore

\[
\boxed{\mathcal E_{\triangle,H}(N;\alpha)
\le-c'\frac N{(\log N)^2}}
\tag{14}
\]

for some fixed `c'>0` and some dyadic `H<=k<2H`.

Thus Route008's claimed one-logarithm improvement over the first Route007 witness is valid.

## 9. Literature search

Primary/current sources checked or targeted in the search included:

1. Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811v2, revised 2022-08-28; published in *Combinatorial and Additive Number Theory IV* (2021), pp. 323–346, DOI `10.1007/978-3-030-67996-5_17`.
2. Marco Cantarini, *Averages of diagonal Elliott-Halberstam problem twisted by Möbius function with Sobolev and Hölder-Zygmund weights*, arXiv:2607.09110v1, 2026-07-10.
3. Targeted searches combining the exact Euler product `1-1/(p(p-1))`, `1-A(N)`, the Goldbach singular series, least nondividing primes, Huang–Li, and Möbius-twisted Goldbach estimates.

Huang–Li explicitly use the weaker separate estimate

\[
1-\mathcal A(N)\gg1/\log^2N
\]

from a least prime not dividing `N`; the located passages do not state the strengthened joint estimate with `S(N)`. Cantarini's retrieved statements restate the Huang–Li lower-bound framework but did not yield the exact joint `1/log N` inequality.

I found no paper in the targeted search stating this exact joint lower bound or a stronger uniform order. **This is only a negative literature search result, not a novelty claim.**

## 10. Required textual repairs to Route008

The mathematical claim survives, but I recommend three small edits before promotion:

1. In the universal-tail proof, replace purely asymptotic `>>` language by one explicit one-sided choice such as `C>=8` after fixing a PNT threshold. This makes absolute uniformity completely transparent.
2. In Section 5, explicitly insert `S(N)<=N/phi(N)<<log log N` before saying that an arbitrary logarithmic squarefree error can be multiplied by `S(N)` and absorbed.
3. Write lower bounds with errors as `main term - O(error)` rather than `main term + O(error)` inside an inequality, to avoid sign ambiguity inherited from Route007 notation.

None of these changes alters the result.

## Bottom line

The hostile audit **does not refute Route008**. The joint positivity margin is a valid PNT/Mertens-level lemma with absolute constants, its `1/log N` order is sharp on even primorials, and—given the current Route006 exact-triangular identity—the strengthened Route007 counterexample witness and `N/log^2 N` dyadic bad-block consequence follow correctly.

What remains open is exactly the intended parity-sensitive problem: prove a lower bound on every triangular dyadic block strong enough to exclude the forced negative witness. G41 supplies no such bound and makes no claim of resolving Goldbach.
