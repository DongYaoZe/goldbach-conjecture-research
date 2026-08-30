# Parent route 006 鈥?exact triangular signed criterion at the square-root boundary

Date: 2026-08-28

Status: **[candidate_sufficient_reduction]**. This route avoids the Huang鈥揕i equation (18) rectangularization entirely. The derivation below is internally complete modulo standard cited lemmas (Bombieri鈥揤inogradov, Huang鈥揕i Lemma 1, elementary totient sums), but by project protocol it requires independent adversarial audit before promotion to `proved_lemma`. It is not a proof of the new signed hypothesis and hence not a proof of Goldbach.

## 1. Choice of hyperbola

Fix a target logarithmic accuracy `A0>3`. Choose a sufficiently large fixed `L=L(A0)` and set

\[
\alpha:=\frac{N^{1/2}}{(\log N)^L},
\qquad
K:=\frac{N-1}{\alpha}\asymp N^{1/2}(\log N)^L.
\tag{1}
\]

The cutoff `alpha` is real; all divisor conditions below retain their exact strict inequalities.

Write `m=N-n`. As in Huang鈥揕i, after the negligible proper-prime-power/squarefree bookkeeping,

\[
\widetilde r(N)=S_1(\alpha)+S_2(\alpha)+O(N^{1/2}(\log N)^3).
\tag{2}
\]

The low-divisor piece is

\[
S_1(\alpha)=
\sum_{n<N}\Lambda(n)\mu^2(m)
\sum_{\substack{d\mid m\\d\le\alpha}}\mu(d)\log(1/d),
\]

and the high-divisor piece uses `d>alpha`.

## 2. Low divisors are inside Bombieri鈥揤inogradov

Expand `mu^2(m)=sum_{b^2|m}mu(b)` and truncate `b` at

\[
B=(\log N)^{A_0+4}.
\]

Exactly as in Huang鈥揕i Section 3.1, the progression moduli are `[b^2,d]` and hence at most

\[
\alpha B^2
=\frac{N^{1/2}}{(\log N)^{L-2A_0-8}}.
\]

Choose `L` larger than `2A0+8` plus the logarithmic slack required in the standard arbitrary-log-saving Bombieri鈥揤inogradov theorem. Huang鈥揕i's `b>B`, noncoprime, multiplicity, Cauchy鈥揝chwarz, and Lemma-3 arguments then give unconditionally

\[
\boxed{
S_1(\alpha)=\mathfrak S(N)N+O\!\left(\frac{N}{(\log N)^{A_0}}\right).
}
\tag{3}
\]

Thus the only new input will be on the high-divisor side.

## 3. Keep the exact triangular geometry

For squarefree `m=N-n`, replace `d` by `k=m/d`. The condition `d>alpha` is **exactly**

\[
k<\frac m\alpha=\frac{N-n}{\alpha},
\]

or equivalently

\[
n<N-\alpha k.
\]

Using

\[
\mu^2(m)\mu(m/k)=\mu(m)\mu(k),
\]

we obtain the exact triangular form

\[
S_2(\alpha)=
\sum_{k<K}\mu(k)
\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{4}
\]

As in Huang鈥揕i's treatment of noncoprime `k`, the contribution `(k,N)>1` forces `Lambda(n)` onto prime powers with underlying prime dividing `N`. Restricting the `n`-range only decreases that absolute contribution, so

\[
\sum_{\substack{k<K\\(k,N)>1}}\cdots
\ll K(\log N)^2\log\log N
\ll N^{1/2}(\log N)^{L+3}
=o\!\left(\frac N{(\log N)^{A_0}}\right).
\tag{5}
\]

Hence from now on `(k,N)=1`.

## 4. The exact triangular signed discrepancy

For each `k<K`, put

\[
Y_k:=N-\alpha k
\]

and define

\[
D_k(N):=
\sum_{\substack{n<Y_k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}
-
\frac1{\varphi(k)}
\sum_{n<Y_k}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{6}
\]

Define the single signed aggregate

\[
\boxed{
\mathcal E_{\triangle}(N;\alpha):=
\sum_{\substack{k<K\\(k,N)=1}}\mu(k)D_k(N).
}
\tag{TSC}
\]

No absolute values are taken over `k`; cancellation between moduli is retained. There is no averaging over Goldbach targets `N`. The endpoint `Y_k` is the exact moving boundary forced by the complementary-divisor hyperbola.

Then (4) becomes

\[
S_2(\alpha)=M_{\triangle}(N;\alpha)+\mathcal E_{\triangle}(N;\alpha)
+O(N(\log N)^{-A_0}),
\tag{7}
\]

where

\[
M_{\triangle}:=
\sum_{\substack{k<K\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}
\sum_{n<Y_k}\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{8}
\]

## 5. Swap the mean term and use Huang鈥揕i Lemma 1

Swap the `n,k` sums in (8), and put `m=N-n`. For fixed `m>alpha`, the exact integers `k` that occur are

\[
1\le k<\frac m\alpha.
\]

Define

\[
x_m:=\left\lceil\frac m\alpha\right\rceil-1.
\]

Thus `k<m/alpha` is exactly `k<=x_m`, with no boundary ambiguity. We get

\[
M_{\triangle}
=
\sum_{\alpha<m<N}\Lambda(N-m)\mu(m)\,J_N(m),
\tag{9}
\]

where

\[
J_N(m):=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\tag{10}
\]

Write

\[
\log\frac{k}{m}
=-\log\frac{x_m}{k}-\log\frac{m}{x_m}.
\]

Therefore

\[
J_N(m)=
-\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{x_m}{k}
-\log\frac{m}{x_m}
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}.
\tag{11}
\]

Huang鈥揕i Lemma 1 (Goldston鈥揧ildirim) states, uniformly whenever `log N << log R`,

\[
\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac Rk
=\mathfrak S(N)+O(e^{-c\sqrt{\log R}}),
\tag{12}
\]

\[
\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}
=O(e^{-c\sqrt{\log R}}).
\tag{13}
\]

Split (9) according to

\[
x_m\ge N^{1/4}
\quad\text{or}\quad x_m<N^{1/4}.
\]

### Large complementary cutoff

If `x_m>=N^(1/4)`, then `log N << log x_m` with an absolute fixed ratio, so (12)鈥?13) apply. Also `m/x_m <= 2alpha` for large `x_m`, so `log(m/x_m)=O(log N)`. Hence

\[
\boxed{
J_N(m)=-\mathfrak S(N)+O(\log N\,e^{-c'\sqrt{\log N}}).
}
\tag{14}
\]

Summing the error against `Lambda(N-m)` costs

\[
O(N\log N\,e^{-c'\sqrt{\log N}})
=O_A(N(\log N)^{-A})
\tag{15}
\]

for every fixed `A`.

### Small complementary cutoff

If `x_m<N^(1/4)`, then

\[
m<\alpha(N^{1/4}+1)
\ll N^{3/4}(\log N)^{-L}.
\tag{16}
\]

Using the elementary bound

\[
\sum_{k\le x}\frac1{\varphi(k)}\ll\log(2x)
\]

and `|log(k/m)|<<log N`, we have `|J_N(m)|<< (log N)^2`. Since `Lambda<=log N`, this entire small-`m` contribution to `M_triangle` is

\[
O(N^{3/4}(\log N)^{3-L})
=o_A(N(\log N)^{-A}).
\tag{17}
\]

The contribution of the same small `m` range to

\[
\mathfrak S(N)C_\mu(N),
\qquad
C_\mu(N):=\sum_{n<N}\Lambda(n)\mu(N-n),
\]

is also negligible, using the standard `S(N)<<log N` bound.

Combining (14)鈥?17),

\[
\boxed{
M_{\triangle}(N;\alpha)
=-\mathfrak S(N)C_\mu(N)
+O_A\!\left(\frac{N}{(\log N)^A}\right)
}
\tag{18}
\]

for every fixed `A`.

This evaluation uses **no twisted Elliott鈥揌alberstam hypothesis**. The only non-elementary input is Huang鈥揕i Lemma 1, which itself follows from the classical zeta zero-free region.

## 6. Sufficient signed criterion

Combining (7) and (18), if

\[
\boxed{
\mathcal E_{\triangle}(N;\alpha)
=o\!\left(\frac N{(\log N)^2}\right)
}
\tag{TSC-G}
\]

uniformly for every sufficiently large even `N`, then

\[
S_2(\alpha)
=-\mathfrak S(N)C_\mu(N)
+o\!\left(\frac N{(\log N)^2}\right).
\tag{19}
\]

Together with the unconditional BV evaluation (3),

\[
\widetilde r(N)
=\mathfrak S(N)(N-C_\mu(N))
+o\!\left(\frac N{(\log N)^2}\right).
\tag{20}
\]

Huang鈥揕i's squarefree-mass argument is needed here in its **arbitrary-log-saving** form, not merely after weakening it to an `o(N/log^2 N)` statement. For every fixed `B>0`, their argument gives

\[
\sum_{n<N}\Lambda(n)\mu^2(N-n)
=\mathcal A(N)N+O_B\!\left(\frac{N}{(\log N)^B}\right).
\tag{SF-B}
\]

Hence

\[
|C_\mu(N)|\le \mathcal A(N)N+O_B\!\left(\frac{N}{(\log N)^B}\right).
\]

Also

\[
1-\mathcal A(N)\gg (\log N)^{-2},
\qquad
1\ll\mathfrak S(N)\ll\log N.
\]

The upper bound on `\mathfrak S(N)` matters: multiplying the squarefree error by the singular series loses one logarithm. Therefore choose `B>3` (or several powers larger than the requested final accuracy). Then

\[
\mathfrak S(N)\,O_B(N/\log^B N)=o(N/\log^2N),
\]

so the original argument already gives positivity on the conservative `N/log^2N` scale. The weaker squarefree statement `\mathcal A(N)N+o(N/log^2N)` **by itself is insufficient** for this positivity step; G37 caught this quantitative issue. Subsequently, the independently audited Route008 joint lemma proves the sharper and optimal uniform baseline
\[
\mathfrak S(N)(1-\mathcal A(N))\gg 1/\log N,
\]
so in fact
\[
\mathfrak S(N)(N-C_\mu(N))\gg N/\log N.
\tag{JM+}
\]
Proper-prime-power contamination is only `O(N^(1/2)log^2N)`. Thus:

> **Candidate Proposition TSC-Goldbach.** For one sufficiently large fixed `L`, if the exact triangular signed aggregate (TSC) satisfies (TSC-G) for every sufficiently large even target `N`, then every sufficiently large even integer is a sum of two primes.

Route008 allows the genuinely weaker sufficient target

\[
\boxed{
\mathcal E_\triangle(N;\alpha)=o\!\left(\frac N{\log N}\right)
}
\tag{TSC-G+}
\]

uniformly for every sufficiently large even `N`. Indeed, all non-TSC errors in the decomposition can be taken `O_A(N/\log^A N)` with arbitrary fixed `A`, while `(JM+)` supplies a positive baseline of order `N/log N`. The order cannot be uniformly improved from the squarefree baseline alone: Route008/G41 show even primorial targets have `\mathfrak S(N)(1-\mathcal A(N))\sim e^\gamma/\log N`.

A finite closure/effective threshold is still needed for the literal all-integer conjecture.

## 6A. A strictly weaker one-sided sufficient criterion

The two-sided hypothesis `(TSC-G)`—and even the relaxed `(TSC-G+)`—is stronger than positivity actually needs. From `(SF-B)` together with the Route008 joint margin, taking the squarefree saving with sufficient slack before multiplication by the singular series,

\[
N-C_\mu(N)\ge (1-\mathcal A(N))N+O_B(N/\log^B N).
\tag{SF-lower}
\]

After multiplication by `\mathfrak S(N)\ll\log N`, the error in `(SF-lower)` is still `o(N/\log^2N)`.

Hence, for any fixed `delta>0`, it is already sufficient to prove the **one-sided** bound

\[
\boxed{
\mathcal E_{\triangle}(N;\alpha)
\ge -(1-\delta)\,\mathfrak S(N)(1-\mathcal A(N))N
+o(N/\log N)
}
\tag{TSC-1S}
\]

uniformly for every sufficiently large even `N`. Indeed, then (20) gives

\[
\widetilde r(N)
\ge \delta\,\mathfrak S(N)(1-\mathcal A(N))N
+o(N/\log N)
\gg N/\log N>0.
\]

This is a quantitative abundance criterion, not merely a restatement of existence: after Route008 it forces weighted Goldbach mass `>>N/log N` and therefore is substantially stronger than the assertion that one representation exists, while still being weaker than the two-sided asymptotic `(TSC-G)` (and one-sided in contrast with `(TSC-G+)`). Adversarially, this also means `(TSC-1S)` should **not** be advertised as an analytically easier near-proof: rearranging the already-derived identity gives `E_triangle = r_tilde - S(N)(N-C_mu)+small`, so `(TSC-1S)` is, up to the controlled error terms, equivalent to a quantitative lower bound `r_tilde(N) >= delta*S(N)*(1-A(N))*N`, i.e. a strong Goldbach-abundance statement. The route's value is localization/structure of the required error, not a free reduction in logical difficulty.

A tempting further simplification, `E_triangle>=0`, is **refuted**. The exact finite script `outputs/PARENT/route006_one_sided_scan.py` found many negative values for cutoffs `alpha=c sqrt(N)`. For example, at `c=1`, `N=13232`,

\[
\mathcal E_\triangle/N\approx-0.1881427.
\]

These finite examples do not use the asymptotic cutoff `sqrt(N)/log^L N`, so they do not refute `(TSC-1S)`; they do refute any naive algebraic/nonnegative sign principle for the exact triangular discrepancy.

## 6B. Direct high-divisor form and the parity warning

The outer `mu(k)` in `(TSC)` should not be interpreted as a free random phase. Writing `m=N-n=kr`, the squarefree support gives

\[
\mu(k)\mu(kr)=\mu(r)\mu(k)^2
\]

when `(k,r)=1`, and zero otherwise. Equivalently the raw high-divisor term is

\[
\boxed{
S_2(\alpha)
=-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
}
\tag{HD}
\]

For squarefree `d` this is

\[
-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d,(k,d)=1}\mu^2(k)\Lambda(N-dk).
\]

Thus expanding the reflected M枚bius sign moves the oscillation back to the high divisor `d`; it does **not** create an automatic square-root cancellation over complementary moduli. This is the same parity-sensitive high-divisor tail seen in asymptotic-sieve formulations. Route 006 therefore supplies a cleaner sufficient interface, but no algebraic escape from the parity barrier.

## 7. Comparison with existing hypotheses

### Huang鈥揕i `EH_mu`

Full `EH_mu` at any level containing `K` implies much more than (TSC-G): it bounds absolute discrepancies modulus-by-modulus and uniformly in `y`, while (TSC-G) keeps the natural signs `mu(k)` and asks only for one scalar at the specific moving endpoints `Y_k`.

Because

\[
K\asymp N^{1/2}(\log N)^L,
\]

the new target sits only a polylogarithmic factor beyond the square-root modulus scale, rather than requiring an a priori fixed level `N^(1/2+delta)`.

### Cantarini endpoint diagonal conjecture

Cantarini's endpoint-only `y=N` diagonal condition is not directly comparable: it controls each modulus at the wrong endpoint but in `L^1`, whereas TSC asks one signed scalar at the exact moving endpoints `Y_k=N-alpha k`. The missing Huang鈥揕i wedge is precisely the cost of replacing these moving endpoints by `N`.

### Parent Route 004

Route 004 tried to retain signs after rectangularization and was invalid because it omitted the wedge. TSC is the corrected geometric version: **keep the triangle, then retain signs**.

## 8. Why this may be a better research target

The original parity-breaking hypothesis destroys all inter-modulus cancellation by the triangle inequality. TSC preserves:

- the natural M枚bius phase `mu(k)`;
- cancellation between the `mu` and `mu log` components, already combined into `log(k/(N-n))`;
- the exact hyperbolic boundary;
- fixed-target information, with no average over `N`.

This is still an open parity-sensitive bilinear statement. But it is a substantially more economical sufficient condition than full twisted EH and gives a precise target for dispersion, Type-II, or M枚bius-orthogonality methods.

## 9. Required adversarial checks

Before promotion, independently verify:

1. exact floors and strict inequality in (4), (9), and `x_m`;
2. noncoprime `k` error with `alpha=sqrt(N)/log^L`;
3. the use of arbitrary-log-saving BV with `alpha B^2` and a single fixed `L` adequate for the positivity accuracy;
4. uniformity of Huang鈥揕i Lemma 1 for the variable `x_m>=N^(1/4)`;
5. the small-`m` bounds including singular-series growth;
6. that (TSC-G) is not silently equivalent to Goldbach itself and identify any known theorem that implies/refutes it.

