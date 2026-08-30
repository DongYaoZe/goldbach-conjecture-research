# G410 PROVISIONAL — blind-hostile derivation of the all-low absolute lemma

Date: 2026-08-30
Durable child: `goldbach-g410-260830`

## Independence note

The intended blind proof base is `00_RESEARCH_PROTOCOL.md` plus Routes 102/106/107/111/166 and their already-cited primary/standard inputs. I did **not** open `outputs/I30/*` or `synthesis/PARENT_ROUTE_167_candidate_finite_depth_low_prime_recursion.md` before writing this file.

However, a filename/context `Select-String` command that was meant to locate neighboring post-root material unexpectedly printed a small number of matching lines from Route167 (and Route168) before this file was frozen. Those snippets included the local equation `dpb+c ell=N`, the at-most-one-giant-prime observation, and a high-level statement that fixed-depth all-low branches were expected to be negligible. The task packet itself had already supplied the same local equation and specifically requested those checks, and the detailed derivation below was reconstructed independently from Routes102/106/107/111/166; nevertheless the strict procedural blackout was contaminated. This provisional verdict must therefore be described as **mathematically independent in derivation but not perfectly blind in procedure**.

No statement from Route167/I30 is used as a proof input below.

## Provisional verdict

**PASS for the all-low absolute lemma, with a stronger no-factorial-loss grouping statement.**

Let
\[
R=\exp((\log\log(3N))^3),\qquad L=\log N.
\]
In the Route166 post-root full-`Q_R` coordinate, fix a term of
\[
Q_R(pt)=-\sum_{d\mid t,\ d\le R}\mu(d)\log(pt/d),
\qquad p>\sqrt N,
\]
and write `t=db`. On the reflected squarefree share use the exact prime-divisor identity
\[
\boxed{\mu(z)=-\sum_{s\mid z\atop s\ {m prime}}
\mu(z/s)\frac{\log s}{\log z}}
\qquad(z>1\text{ squarefree}).
\tag{P1}
\]
Iterate (P1), at every stage splitting the prime sum into `s<=R` and `s>R`, and retain the branch in which the first `k` extracted primes are all `<=R`.

For an ordered low tuple `(s_1,...,s_k)` put
\[
c=s_1\cdots s_k,\qquad \ell=y/c.
\]
Squarefreeness makes the `s_i` distinct, `c` squarefree, `(c,\ell)=1`, `\omega(c)=k`, and `P^+(c)\le R`. The local equation is
\[
\boxed{dpb+c\ell=N.}
\tag{P2}
\]

After grouping all `k!` orderings of the same unordered `c`, the exact depth-`k` all-low coefficient is
\[
\boxed{
(-1)^{k+1}\mu(d)\mu(\ell)\log(pb)\,W_k(c,\ell),
}
\tag{P3}
\]
where, for `c=\prod_{i=1}^k s_i`,
\[
\boxed{
W_k(c,\ell)
:=\sum_{\pi\in S_k}
\prod_{j=1}^k
\frac{\log s_{\pi(j)}}
{\log\!\left(\ell\prod_{m=j}^k s_{\pi(m)}\right)}.
}
\tag{P4}
\]
There is **no extra `k!` multiplicity outside `W_k`**.

Moreover `W_k(c,\ell)` has a useful probabilistic interpretation: for a squarefree integer, (P1) chooses one prime with probability `log p/log z`; after deleting it, repeat. `W_k(c,\ell)` is exactly the probability that the first `k` chosen primes are the set of primes dividing `c`, in any order. Hence
\[
\boxed{0\le W_k(c,\ell)\le1.}
\tag{P5}
\]
This is an exact grouping fact and rules out a hidden factorial restoration.

For arbitrary-log saving one needs the sharper weight bound on the macroscopic reflected range. Split first at
\[
y=c\ell\le N^{1/4}.
\]
By (P5), summing over all grouped `c` for a fixed `y` has total all-low weight at most one. For each fixed `(d,y)`, equation `dpb=N-y` has at most one prime `p>\sqrt N`: the integer `(N-y)/d<N` cannot contain two prime factors both larger than `\sqrt N`. Once `p` exists, `b` is determined. Thus the entire small-`y` part is
\[
\ll R N^{1/4}L=N^{1/4+o(1)},
\tag{P6}
\]
arbitrary-log negligible.

On `y>N^{1/4}`, for fixed depth `k`, since `c\le R^k=N^{o(1)}`, every denominator in (P4) is at least
\[
\log(y/c)\ge \frac18 L
\tag{P7}
\]
for all sufficiently large `N` (the constant `1/8` is deliberately wasteful). Therefore
\[
\boxed{
W_k(c,\ell)
\le k!\left(\frac8L\right)^k\prod_{q\mid c}\log q.
}
\tag{P8}
\]

Now fix `c,d`. Put `g=(c,d)`. The congruence forced by (P2) is
\[
c\ell\equiv N\pmod d.
\tag{P9}
\]
It is insoluble unless `g\mid N`. If `g\mid N`, after division it is one reduced residue class modulo
\[
\boxed{d/g=d/(c,d).}
\tag{P10}
\]
If `r_{c,d}` is the least positive representative of this class and `X=(N-1)/c`, then the exact positive-`\ell` count (before the squarefree/coprime restrictions, which may only reduce it) is
\[
\max\left(0,1+\left\lfloor\frac{X-r_{c,d}}{d/g}\right\rfloor\right),
\tag{P11}
\]
and in particular
\[
\boxed{
\#\ell\le \left\lfloor\frac{N(c,d)}{cd}\right\rfloor+1.
}
\tag{P12}
\]
This keeps the `+1` term explicit rather than silently discarding it.

The exact gcd-weighted `d` sum is especially simple because both `c` and every `d` on nonzero `\mu(d)` support are squarefree. Writing `d=ge` with `g=(c,d)` gives
\[
\boxed{
D_R(c):=\sum_{d\le R}\mu(d)^2\frac{(c,d)}d
=\sum_{g\mid c\atop g\le R}
\sum_{e\le R/g\atop(e,c)=1}\frac{\mu(e)^2}{e}.
}
\tag{P13}
\]
Consequently
\[
\boxed{D_R(c)\le 2^k(1+\log R).}
\tag{P14}
\]
No factor `R`, let alone `R^k`, occurs in the main congruence term.

For the grouped low products use the two elementary-symmetric estimates
\[
\sum_{\omega(c)=k\atop P^+(c)\le R}
\frac{\prod_{q\mid c}\log q}{c}
\le \frac1{k!}
\left(\sum_{q\le R\atop q\ {m prime}}\frac{\log q}{q}\right)^k
\ll \frac{(C\log R)^k}{k!},
\tag{P15}
\]
and
\[
\sum_{\omega(c)=k\atop P^+(c)\le R}
\prod_{q\mid c}\log q
\le \frac1{k!}
\left(\sum_{q\le R\atop q\ {m prime}}\log q\right)^k
\ll \frac{(CR)^k}{k!}.
\tag{P16}
\]
The final inequalities are the standard Chebyshev bounds `\vartheta(R)\ll R` and partial summation `\sum_{p\le R}(\log p)/p\ll\log R`.

Taking absolute values only after the exact grouping and the giant-prime uniqueness, (P12) gives
\[
\begin{aligned}
|\mathcal A_k^{\rm large\ y}|
&\ll
L\sum_{c}W_k^*(c)
\left(
\frac Nc D_R(c)+R
\right),
\end{aligned}
\tag{P17}
\]
where
\[
W_k^*(c)=k!(8/L)^k\prod_{q\mid c}\log q.
\]
Using (P14)--(P16),
\[
\boxed{
|\mathcal A_k^{\rm large\ y}|
\ll_k
N L(1+\log R)
\left(\frac{C\log R}{L}\right)^k
+
LR\left(\frac{CR}{L}\right)^k.
}
\tag{P18}
\]
The first term is
\[
N L^{1-k+o(1)},
\]
because `\log R=(\log\log(3N))^3=L^{o(1)}`. The second term is
\[
R^{k+1}L^{1-k}C^k=N^{o(1)},
\]
so the feared `+1` / plain-symmetric `R^k` restoration is harmless: crucially it is **not multiplied by `N`**.

Therefore, for every fixed `A>0`, choosing for example
\[
\boxed{k(A)=\lceil A\rceil+3}
\tag{P19}
\]
gives
\[
\boxed{
\mathcal A_{k(A)}\ll_A \frac{N}{(\log N)^A}
}
\tag{P20}
\]
for the depth-`k(A)` all-low Route166 branch. Any fixed extra inherited logarithmic loss can be absorbed by increasing `k(A)` by that fixed amount.

## Hostile checks already passed in this derivation

1. **Exact grouped sign:** `(-1)^{k+1} mu(d) mu(ell)` after including the minus sign in the full-`Q_R` expansion.
2. **No ordered-branch overcount:** all `k!` permutations are inside `W_k`; `W_k<=1` exactly.
3. **At most one giant prime:** fixed `(c,d,ell)` determines `n=(N-cell)/d<N`, which has at most one prime divisor `>sqrt N`; then `b=n/p` is forced.
4. **Congruence modulus:** exactly `d/(c,d)` when `(c,d)|N`; otherwise no solutions.
5. **`d`-sum:** `D_R(c)<=2^k(1+log R)`, not `R^{O(k)}`.
6. **Harmonic `c`-sum:** costs `(log R/L)^k` after the recursive logarithmic weights.
7. **Floor `+1` term:** produces the plain symmetric sum and at worst `R^{k+1}L^{1-k}=N^{o(1)}`, not `NR^k`.
8. **Small reflected share:** handled separately by giant-prime uniqueness and `W_k<=1`, so no unjustified lower bound on every recursive logarithm is needed.

## Scope

This provisional result proves only the **all-low depth-`k` terminal branch** can be estimated absolutely with arbitrary logarithmic saving. It does **not** prove that the earlier depth-`j<k` branches that exit through a prime `s>R` remain inside the full Route166 paired-Cauchy/Bettin--Chandee theorem after imposing the deterministic low-prefix selector `c|L`; that is a separate high-exit theorem-interface question.

It also does not enlarge the Route166 exponent polygon, does not complete Route107, and does not prove Goldbach.

**Goldbach remains OPEN.**
