# Parent route 008 — strengthened singular-series × squarefree-gap margin

Date: 2026-08-28

Status: **[proved_lemma; independently adversarially audited by G41]**. This is an elementary/PNT-level strengthening of the positivity margin used in Routes 006–007. It is not a proof of Goldbach. The new point is to estimate `mathfrak S(N)` and `1-mathcal A(N)` jointly rather than separately. G41 independently checked the tail constants, divisor-budget argument, PNT/Mertens input, primorial sharpness, and the Route007 consequence.

## 1. Definitions

For even `N`, write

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

Set

\[
x_p:=\frac1{p(p-1)}.
\]

The previous parent routes only used `mathfrak S(N)>>1` and `1-mathcal A(N)>>1/log^2 N`, giving a margin `>>N/log^2 N`. We prove the stronger joint estimate

\[
\boxed{
\mathfrak S(N)(1-\mathcal A(N))\gg \frac1{\log N}.
}
\tag{JMG}
\]

All implied constants below are absolute once `N` is sufficiently large.

## 2. Least nondividing prime boosts the singular series

Let `q=q(N)` be the least odd prime that does **not** divide `N`. Then every odd prime `p<q` divides `N`. Therefore

\[
\mathfrak S(N)
\ge 2C_2\prod_{3\le p<q}\frac{p-1}{p-2}.
\]

For every `p>2`,

\[
\frac{p-1}{p-2}>\frac p{p-1}.
\]

Hence Mertens' prime product theorem gives

\[
\boxed{
\mathfrak S(N)\gg \log q.
}
\tag{S-q}
\]

For bounded `q`, interpret the right side with an adjusted absolute constant; `q>=3` throughout.

## 3. Two independent lower bounds for `1-A(N)`

### 3.1 The first missing prime

Since `q` itself occurs among the factors defining `A(N)`, while all factors lie in `(0,1)`,

\[
\mathcal A(N)\le 1-x_q.
\]

Thus

\[
\boxed{
1-\mathcal A(N)\ge x_q=\frac1{q(q-1)}\gg q^{-2}.
}
\tag{A-q}
\]

### 3.2 A universal tail forced by the finite size of N

Let

\[
L:=\log N,
\qquad y:=C L
\]

with one sufficiently large fixed constant `C` (e.g. any fixed `C` larger than the constants needed below).

By the prime number theorem and partial summation,

\[
\sum_{p>y}x_p
\asymp \sum_{p>y}\frac1{p^2}
\asymp \frac1{y\log y}.
\tag{tail-all}
\]

The number of distinct prime divisors of `N` exceeding `y` is at most

\[
\frac{\log N}{\log y}=\frac L{\log y},
\]

because their product divides `N`. Therefore

\[
\sum_{\substack{p>y\\p\mid N}}x_p
\le \frac{L}{\log y}\frac1{y(y-1)}
\ll \frac{1}{C^2L\log y}.
\tag{tail-div}
\]

For a completely explicit one-sided comparison, PNT gives for all sufficiently large `y`
\[
\sum_{p>y}x_p\ge \frac1{2y\log y},
\]
while `y/(y-1)\le2` gives
\[
\sum_{\substack{p>y\\p\mid N}}x_p\le \frac{2}{C^2L\log y}.
\]
Thus any one fixed `C\ge8` (after increasing the absolute `N` threshold) leaves

\[
T_N:=\sum_{\substack{p>y\\p\nmid N}}x_p
\gg \frac1{L\log L}.
\tag{tail-missing}
\]

Since

\[
\mathcal A(N)=\prod_{p\nmid N,p>2}(1-x_p)
\le \exp\!\left(-\sum_{p\nmid N,p>2}x_p\right),
\]

we have

\[
1-\mathcal A(N)\ge 1-e^{-T_N}.
\]

For large `N`, `T_N=o(1)`, so `1-e^{-T_N}>=T_N/2`. Consequently

\[
\boxed{
1-\mathcal A(N)\gg \frac1{\log N\log\log N}.
}
\tag{A-tail}
\]

This tail estimate is independent of `q`.

## 4. Optimize the two mechanisms

Combining `(S-q)`, `(A-q)` and `(A-tail)`,

\[
\mathfrak S(N)(1-\mathcal A(N))
\gg
(\log q)\max\left(\frac1{q^2},\frac1{L\log L}\right).
\tag{mix}
\]

Put

\[
Q:=\sqrt{L\log L}.
\]

If `q<=Q`, the function `(log t)/t^2` is decreasing for `t>=3`, hence

\[
\frac{\log q}{q^2}
\ge \frac{\log Q}{Q^2}
=\frac{\log Q}{L\log L}
\asymp \frac1L.
\]

If `q>Q`, use the universal tail:

\[
\frac{\log q}{L\log L}
\ge \frac{\log Q}{L\log L}
\asymp \frac1L.
\]

Thus `(JMG)` follows:

\[
\boxed{
\mathfrak S(N)(1-\mathcal A(N))\gg\frac1{\log N}.
}
\]

## 4A. The order `1/log N` is sharp for this baseline

Let

\[
N_y:=2\prod_{3\le p\le y}p.
\]

Then `log N_y=vartheta(y)~y`. Moreover, writing

\[
c_p:=1-\frac1{(p-1)^2}=\frac{p(p-2)}{(p-1)^2},
\qquad
a_p:=\frac{p-1}{p-2},
\]

we have the exact local cancellation `c_p a_p=p/(p-1)`. Hence

\[
\mathfrak S(N_y)
=2\prod_{3\le p\le y}\frac p{p-1}
\prod_{p>y}c_p
\sim e^\gamma\log y,
\]

because the omitted `p=2` factor contributes the factor `1/2` in Mertens' product and `prod_{p>y}c_p -> 1`.

Also

\[
\mathcal A(N_y)=\prod_{p>y}\left(1-\frac1{p(p-1)}\right),
\]

and the prime-square reciprocal tail gives

\[
1-\mathcal A(N_y)
\sim\sum_{p>y}\frac1{p(p-1)}
\sim\frac1{y\log y}.
\]

Therefore

\[
\boxed{
\mathfrak S(N_y)(1-\mathcal A(N_y))
\sim\frac{e^\gamma}{y}
\sim\frac{e^\gamma}{\log N_y}.
}
\tag{sharp}
\]

Thus the order in `(JMG)` is optimal for this squarefree-baseline mechanism. A universal improvement to `>>1` (or even `>>(log N)^{-1+epsilon}`) is impossible without additional information beyond the pair `mathfrak S(N), mathcal A(N)`.
## 5. Consequences for Routes 006 and 007

Retaining Huang–Li's arbitrary-log squarefree estimate from G37,

\[
|C_\mu(N)|\le \mathcal A(N)N+O_B(N/\log^B N),
\]

we also use the standard uniform upper bound

\[
\mathfrak S(N)\le \frac{N}{\varphi(N)}\ll\log\log N.
\]

Thus, after choosing `B` with enough slack before multiplying the squarefree error by `\mathfrak S(N)` (for example any fixed `B>2` is already enough for the `N/log N` scale),

\[
\mathfrak S(N)(N-C_\mu(N))
\ge \mathfrak S(N)(1-\mathcal A(N))N
-O_B\!\left(\frac{N\log\log N}{\log^B N}\right).
\]

Together with `(JMG)`, the unconditional positive baseline improves to

\[
\boxed{
\mathfrak S(N)(N-C_\mu(N))\gg \frac N{\log N}.
}
\tag{baseline+}
\]

Therefore a sufficiently large Goldbach counterexample, for which the weighted prime-prime convolution is only proper-prime-power contamination `O(sqrt(N)log^2 N)`, would force

\[
\boxed{
\mathcal E_\triangle(N;\alpha)\le -c\frac N{\log N}.
}
\tag{CE+}
\]

for some absolute `c>0` and all sufficiently large counterexamples.

Since `K~sqrt(N)log^L N` has only `O(log N)` dyadic blocks, at least one block would satisfy

\[
\boxed{
\mathcal E_{\triangle,H}(N;\alpha)
\le -c'\frac N{(\log N)^2}.
}
\tag{DB+}
\]

This is one full logarithm stronger than the first Route 007 witness.

## 6. Stress tests and limitations

- The proof uses standard PNT/Mertens input, not any unproved distribution conjecture.
- The universal tail argument must subtract prime divisors of `N` above `C log N`; the product-size bound is why a fixed sufficiently large `C` leaves a positive proportion of the prime-square reciprocal tail.
- No conclusion about the sign of `E_triangle` follows. The result only raises the amount of negative bias a hypothetical counterexample must generate.
- Generic large-sieve estimates are still far too weak for `(DB+)`; the gain is structural and quantitative, not a completed parity-breaking estimate.
- G41 independently adversarially audited this route and found no mathematical defect. Its suggested presentation repairs (explicit tail constants, `mathfrak S(N)\ll\log\log N`, and minus-sign error bookkeeping in lower bounds) have been incorporated here.

