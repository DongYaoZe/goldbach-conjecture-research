# G107 RESULT — `R=N^theta L(N)` extension of Huang–Li `S_1`

## Claim audited

For fixed `0<theta<1`, let

\[
R=N^\theta L(N),\qquad L(N)\to\infty,\qquad L(N)=N^{o(1)}.
\]

The proposed target is

\[
S_1(R)=\mathfrak S(N)N+O_A\!\left(\frac{N}{\log^A N}\right)
\]

for every subpower `L`.

## 1. Exact coefficient core: sound pointwise

From Huang–Li v2 primary TeX, for squarefree `b,d`,

\[
\phi([b^2,d])=\frac{b\phi(b)\phi(d)}{\phi((b,d))}.
\]

Extending the finite `b`-sum gives the exact local product

\[
\prod_{p\nmid N}
\left(1-\frac{\phi((p,d))}{p(p-1)}\right)
=\mathcal A(N)g_N(d),
\]

where

\[
g_N(d)=\prod_{p\mid d,\,p\nmid N}
\frac{(p-1)^2}{p^2-p-1}.
\]

The associated Dirichlet series is exactly

\[
f_N(s)=
\prod_{p\nmid N}
\left(1-\frac{p-1}{(p^2-p-1)p^s}\right)
=\zeta(s+1)^{-1}h_N(s),
\]

and

\[
f_N'(0)=h_N(0)=\frac{\mathfrak S(N)}{\mathcal A(N)}.
\]

Thus the Euler-product and residue mechanism is unchanged when the `d` cutoff is replaced by `R`.

For `R=N^theta L`, once `L>=1`,

\[
\log R\ge\theta\log N.
\]

Hence Huang–Li's published series lemma hypothesis `log N << log R` already applies for every **fixed** `theta` and every fixed admissible `L`; Route061's sharper low-`R` contour estimate is not needed here. Its exponential error beats every logarithmic power.

The finite-`b` coefficient tail also remains `O_A(log^{-A}N)` once `R<N`, which every fixed subpower `L` satisfies eventually.

So the coefficient partial sum itself extends pointwise:

\[
\sum_{d\le R}\mu(d)\log(1/d)
\sum_{\substack{b\le B\\(bd,N)=1}}
\frac{\mu(b)}{\phi([b^2,d])}
=\mathfrak S(N)+O_A((\log N)^{-A}),
\]

with the usual caveat that the source's constants/onset may depend on fixed `theta` and on how the asymptotic class is quantified. Huang–Li explicitly state in their theorem that their implicit constant depends on `A` and `theta`.

## 2. Exact `S_1` truncation: most pieces survive

With `B=(log N)^(A+4)`, the exact Huang–Li expansion is

\[
S_1(R)=
\sum_{d\le R}\mu(d)\log(1/d)
\sum_{b<\sqrt N,\,[b^2,d]<N}\mu(b)
\sum_{n<N,\,n\equiv N\pmod{[d,b^2]}}\Lambda(n).
\]

The following checks survive for each fixed subpower `L`.

- **Large `b`:** unchanged. The intrinsic condition `[b^2,d]<N` lets the source majorize by `d<N`, so
  \[
  S_{1,b>B}\ll N(\log N)^4/B\ll N/\log^A N.
  \]
- **Bad coprimality:** a direct repair gives
  \[
  E_{\rm bad}\ll RB(\log N)^2
  =N^\theta L(N)(\log N)^{A+6}
  =o(N/\log^A N).
  \]
  The key is that for each contributing pair `(b,d)`, if `( [b^2,d],N)>1` and `Lambda(n) !=0`, all common primes must equal the unique base prime of the prime power `n`; no `omega(N)` loss is needed.
- **Dropping `[b^2,d]<N`:** valid eventually because it suffices that
  \[
  RB^2=N^\theta L(N)(\log N)^{2A+8}<N,
  \]
  which every fixed subpower `L` satisfies eventually.
- **Endpoint `n<N`:** Huang–Li's EH definition has `max_{y<=N}`. Taking `y=N-1` introduces only the harmless correction `1/phi(q)`; summing it over the relevant moduli is negligible. There is no endpoint obstruction.

These are pointwise statements. The bare class `L=N^{o(1)}` supplies no common rate, so the onset of the inequalities above cannot be uniform over all admissible functions without an explicit envelope.

## 3. Decisive obstruction under the published Huang–Li hypothesis: the EH range grows by `L`

After the exact grouping `z=[b^2,d]`, Huang–Li's Cauchy step requires prime-distribution control for every modulus up to

\[
Q=RB^2.
\]

For their original cutoff `R=N^theta`, this is precisely

\[
Q=N^\theta(\log N)^{2A+8},
\]

and the primary proof invokes `EH(N^theta (log N)^(2A+8))` with enough logarithmic saving to make `E_1=O(N/log^A N)`.

For the proposed extension,

\[
\boxed{
Q=N^\theta L(N)(\log N)^{2A+8}.
}
\]

The unchanged Huang–Li EH assumption only reaches the same expression **without** `L(N)`. If `L` is super-polylogarithmic, for example `exp(sqrt(log N))`, no adjustment of a fixed logarithmic exponent absorbs it. Therefore the published `S_1` proof cannot bound the enlarged `E_1` range from its original EH hypothesis.

A correct repaired statement can be obtained in either of two ways:

1. assume an EH estimate directly and uniformly up to
   \[
   N^\theta L(N)(\log N)^{2A+8},
   \]
   with the required `N/(log N)^(2A+12)`-type saving; or
2. assume a fixed exponent margin, e.g. EH up to `N^(theta+eta)` for some fixed `eta>0`, `theta+eta<1`. Then every fixed subpower `L` and the polylogarithmic factor fit inside that range eventually.

Under either repair, the rest of the reconstructed `S_1` argument closes pointwise for every fixed subpower `L`.

## 4. Uniformity verdict

The extension is **not algebraically false**: for a fixed `theta` and a fixed subpower function `L`, the coefficient Euler product, coefficient partial sum, large-`b` truncation, bad-coprime term, endpoint convention, and `RB^2<N` condition are all eventually compatible.

But the target as written is not justified by the published Huang–Li assumptions. It needs an enlarged/uniform EH modulus range, and a literal `O_A` uniform over the whole unrestricted class `L=N^{o(1)}` also needs an explicit rate envelope or a statement that the asymptotic is only pointwise in `L` (with an `L`-dependent onset). Dependence on fixed `theta` must likewise be stated if it is not globally fixed in the parent argument.

superconstant_extension_needs_extra_uniformity