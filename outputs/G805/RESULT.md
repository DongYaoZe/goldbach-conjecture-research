# G805 RESULT — independent BV/linear-sieve upper bound for the bad-semiprime set

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Status: **proved_lemma, literature-dependent only on standard linear sieve + Bombieri--Vinogradov; independent pre-comparison derivation frozen. Goldbach remains OPEN.**

## 1. Executive result

For `1<a<2`, define the actual bad-semiprime subcount

\[
B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}.
\]

G805 gives the following independent fixed-target upper bound:

\[
\boxed{
B_a(N)\le
\left(8\bigl(2-a-\log(a-1)\bigr)+o(1)\right)
C(N)\frac{N}{(\log N)^2}
}
\tag{G805.1}
\]

where

\[
C(N)=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
\prod_{\substack{\ell\mid N\\\ell>2}}\frac{\ell-1}{\ell-2}.
\]

The proof does **not** copy Bado's decomposition and does not use the sibling switched coefficient as an input. It keeps `q` genuinely prime and applies a classical level-`1/2` Bombieri--Vinogradov remainder estimate plus the standard one-dimensional linear upper sieve to the complementary prime condition `N-rq`.

At the clean test value `a=1.9`,

\[
K_{\rm BV}(1.9)
=8(0.1-\log 0.9)
=1.6428841252626118\ldots<1.9728,
\]

with margin

\[
1.9728-K_{\rm BV}(1.9)=0.3299158747373882\ldots.
\]

The unique crossing of `K_BV(a)=1.9728` is

\[
a_{\rm BV}=1.880577423557391\ldots.
\]

Hence (G805.1) beats the published `1.9728` total `P_2` lower-bound coefficient for every fixed

\[
a>a_{\rm BV}.
\]

In particular, combined with Runbo Li's published Theorem 1.1, this gives an alternative subtraction proof of Proposition `(1+1.9)` and, more generally, of every fixed Proposition `(1+a)` with `a>a_BV`. This does **not** approach binary Goldbach; the endpoint remains far from `a=1`.

## 2. Independence / freeze audit

The independent derivation was written to

`outputs/G805/INDEPENDENT_FREEZE.md`

and frozen read-only before opening sibling `RESULT.md` files for comparison.

Frozen SHA-256:

`f1a329366784fc55d58e1e549d551c56159b5e2cda32e433f0dc8daf41c74c8e`

There is one epistemic caveat. Before the freeze, a broad workspace keyword search exposed snippets saying that a sibling/Bado baseline has the form `4(2-a-log(a-1))` and that a refined claim reaches near `1.768`. Therefore G805 is **not strict-blind** in the strongest possible sense. No sibling proof, decomposition, cell derivation, or Bado argument was read before the freeze, and the independent route deliberately stops at the weaker coefficient `8(...)`, derived from the classical level-`1/2` interface. The accidental snippet exposure is logged rather than hidden.

## 3. Geometry of the true bad set

Put

\[
b=a-1\in(0,1),\qquad
\beta=\frac{b}{1+b}=\frac{a-1}{a},\qquad
R_0=N^\beta.
\]

The bad inequality `r>q^b` gives

\[
q<r^{1/b},
\]

while `p=N-rq>0` gives

\[
q<N/r.
\]

Therefore every target triple satisfies

\[
q<\min(r^{1/b},N/r),\qquad r\le N^{1/2}.
\]

The two upper bounds cross at

\[
r=R_0=N^{b/(1+b)}.
\]

This produces two branches:

- `r<=R_0`: the bad inequality `q<r^{1/b}` is active;
- `R_0<r<=sqrt N`: positivity `q<N/r` is active.

This split is important. The true condition `r>q^{a-1}` is **not literally equivalent** to the simplified cutoff `r>=N^beta`; bad representations can occur below `N^beta` when `N-p` is substantially smaller than `N`. G805 proves that this missing branch is lower-order, rather than silently identifying the two sets.

## 4. Fixed-`r` prime-preserving upper sieve

Fix a prime `r` with `r\nmid N`, and let `X` be a fixed positive power of `N`. Consider

\[
\mathcal A_r(X)=\{N-rq:q\le X,\ q\text{ prime}\}.
\]

For squarefree `d` composed of odd primes `ell` with `ell\nmid Nr`,

\[
|\mathcal A_{r,d}(X)|=\pi(X;d,N\bar r).
\]

The residue `N\bar r (mod d)` is reduced. The Bombieri--Vinogradov theorem therefore controls the summed remainders uniformly in the adversarial fixed target and in `r`, because its statement takes the maximum over reduced residue classes.

Take

\[
D=X^{1/2}(\log X)^{-B},\qquad z=D^{1/2},\qquad
s=\frac{\log D}{\log z}=2.
\]

For the standard dimension-one linear sieve, `F(2)=e^gamma`. The local product is

\[
V_{N,r}(z)=
\prod_{\substack{2<\ell<z\\\ell\nmid Nr}}
\left(1-\frac1{\ell-1}\right).
\]

Since

\[
\frac{\ell-2}{\ell-1}
=\left(1-\frac1\ell\right)
\left(1-\frac1{(\ell-1)^2}\right),
\]

Mertens gives the safe upper asymptotic

\[
V_{N,r}(z)
\le
\frac{2e^{-\gamma}}{\log z}
C(N)\frac{r-1}{r-2}(1+o(1)).
\]

Primes dividing `N` above `z` only enlarge the full `C(N)`, so this direction is safe.

Because `Li(X)~X/log X` and `log z=(1/4+o(1))log X`, the upper-sieve main term is

\[
\boxed{
\#\{q\le X:q\text{ prime},\ N-rq\text{ prime}\}
\le
(8+o(1))C(N)\frac{r-1}{r-2}
\frac{X}{(\log X)^2}+E_r(X).
}
\tag{G805.2}
\]

The factor **8** is the classical level-`1/2` linear-sieve cost in these `C(N)` units. It is not a factorization multiplicity.

### Small prime values of `p`

A prime value `p=N-rq<z` is removed by the sifted set because it divides itself. Strip such target representations globally first. Across the canonical target set, a fixed `p` determines `N-p`, and that integer has at most one canonical factorization into two primes `r<=q`. All relevant `z` are at most

\[
N^{1/(4a)+o(1)},
\]

so the stripped representations are

\[
O(\pi(N^{1/(4a)+o(1)}))=o(N/\log^2N).
\]

Thus no endpoint prime is lost at main-term scale.

### Exceptional `r|N`

If prime `r|N`, then `p=N-rq` is divisible by `r`; if `p` is prime, necessarily `p=r`. Hence each prime divisor `r|N` contributes at most one target triple, for a total `O(omega(N))`.

## 5. The sub-threshold branch is lower-order

On `r<=R_0`, use `X_r=r^{1/b}`.

For very small `r`, take for example `eta=beta/2`. After discarding even the condition that `p` be prime,

\[
\sum_{r\le N^\eta\atop r\text{ prime}}\pi(r^{1/b})
\ll N^{\eta(1+1/b)+o(1)}
=N^{1/2+o(1)}
=o(N/\log^2N).
\]

For `N^eta<r<=R_0`, apply (G805.2). Partial summation gives

\[
\sum_{N^\eta<r\le R_0\atop r\text{ prime}}
\frac{r^{1/b}}{(\log r^{1/b})^2}
\ll
\frac{R_0^{1+1/b}}{(\log N)^3}
=rac{N}{(\log N)^3},
\]

because

\[
R_0^{1+1/b}=N.
\]

The summed Bombieri--Vinogradov remainder is `O_A(N/log^A N)` after choosing `A` large, and the local factor `(r-1)/(r-2)` changes only a lower-order amount. Therefore

\[
\boxed{
B_a^{(<R_0)}(N)
=o\left(C(N)\frac{N}{(\log N)^2}\right).
}
\tag{G805.3}
\]

This is a substantive cross-check absent from the simplified `N^beta` model: all true bad representations below the nominal threshold are negligible at the coefficient scale.

## 6. Main branch and coefficient integral

For `R_0<r<=sqrt N`, positivity is active, so `q<N/r`. Dropping the target condition `q>=r` only enlarges the set. Put

\[
X_r=N/r.
\]

Summing (G805.2) gives

\[
B_a^{(\ge R_0)}(N)
\le
(8+o(1))C(N)N
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
+o\left(C(N)\frac{N}{\log^2N}\right).
\]

The excess of `(r-1)/(r-2)` over `1` is lower-order since `r>=N^beta`.

With `r=N^t`, PNT/partial summation yields

\[
\sum_{R_0<r\le\sqrt N\atop r\text{ prime}}
\frac1{r(\log(N/r))^2}
=\frac{1+o(1)}{(\log N)^2}
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}.
\]

Since

\[
\int\frac{dt}{t(1-t)^2}
=
\log\frac{t}{1-t}+\frac1{1-t},
\]

and

\[
\frac{\beta}{1-\beta}=a-1,
\qquad
\frac1{1-\beta}=a,
\]

we obtain

\[
\int_\beta^{1/2}\frac{dt}{t(1-t)^2}
=2-a-\log(a-1).
\]

Together with (G805.3), this proves (G805.1).

## 7. Remainder audit

The fixed-`r` Bombieri--Vinogradov error at scale `X_r` can be made `O_A(X_r/log^A X_r)`.

- On the main branch, `X_r=N/r` is between `N^{1/2}` and `N^{1/a}`, so
  \[
  \sum_r\frac{X_r}{\log^A X_r}
  \ll \frac{N}{\log^A N}\sum_{N^\beta<r\le\sqrt N\atop r\text{ prime}}\frac1r
  \ll_a \frac{N}{\log^A N}.
  \]
- On the lower branch, `X_r=r^{1/b}` and PNT/partial summation gives
  \[
  \sum_{N^\eta<r\le R_0\atop r\text{ prime}}
  \frac{r^{1/b}}{\log^A(r^{1/b})}
  \ll_a \frac{N}{\log^{A+1}N}.
  \]

Thus choosing `A>3` makes all discrepancy errors negligible relative to `N/log^2N`. No averaging over the target `N` occurs.

## 8. Exact one-count / sign audit

- The target `B_a(N)` uses the canonical ordering `r<=q`, so each semiprime complement is counted once.
- The main-branch inequality drops `q>=r` only **after** embedding the target set into a larger positive count; duplicated non-target pairs created by this enlargement cannot invalidate an upper bound.
- The square case `r=q` is still counted once.
- Prime divisors `r|N` were separately shown negligible.
- Small prime `p` values removed by sifting are restored globally using canonical uniqueness.
- No negative main-term contribution is created or recycled. The only absolute values occur in standard distribution remainders.

So (G805.1) is an upper bound for the physical bad-semiprime population itself, not for a signed surrogate.

## 9. Post-freeze comparison with G796 / G771 / Bado

Only after `INDEPENDENT_FREEZE.md` was hashed and made read-only were sibling results opened.

### Agreement

G796 independently reconstructs a switched/well-factorable baseline

\[
K_0(a)=4(2-a-\log(a-1)).
\]

Thus G805 and G796 agree exactly on the nontrivial geometric kernel

\[
\frac1{t(1-t)^2}
\]

and on the lower endpoint `beta=(a-1)/a`. Their factor-of-two difference is analytic, not combinatorial:

- G805: classical prime distribution at level `1/2` + standard one-dimensional upper sieve -> coefficient `8`;
- G796/Bado baseline: stronger switching / well-factorable convolution package -> coefficient `4`.

This is a useful independent validation of the geometry and one-count normalization.

### Important mismatch resolved

G796 defines its simplified balanced set using the cutoff `q>=N^beta` for the smaller factor. That is not literally the same as the task's original condition `r>q^{a-1}`. G805's branch (G805.3) proves that the original bad representations lying below `N^beta` contribute only `o(C(N)N/log^2N)`. Therefore the simplified cutoff has the same main coefficient once the missing branch is supplied.

### Numerical strength

At `a=1.768`, G805's deliberately classical coefficient is

\[
K_{\rm BV}(1.768)=3.9677243666757187\ldots,
\]

so G805 does **not** validate Bado's advertised `1.768` numerically. It only provides an independent route comfortably below `1.9728` for `a` near `1.9` and an exact structural cross-check of the kernel. Reaching `1.768` needs the factor-two switching gain and then an additional refined Buchstab/anatomy saving at the endpoint.

## 10. Primary-source and status audit

### Runbo Li lower bound used for comparison/corollary

Primary source read: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, **Mathematical Reports 28(78) (2026), nos. 1–2, 39–61**, DOI `10.59277/mrar.2026.28.78.1.2.39`.

The official journal PDF states Theorem 1.1

\[
D_{1,2}(N)\ge1.9728C(N)N/(\log N)^2
\]

for sufficiently large even `N`, and gives exactly the `C(N)` normalization used here. The official 2026 issue and author publication list were checked on 2026-09-01. Targeted searches found no correction, erratum, or withdrawal notice.

### Linear sieve / Bombieri--Vinogradov interface

The exact standard linear-sieve statement and the level-`1/2` Bombieri--Vinogradov form used here were read in the current primary research manuscript Jiamin Li--Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:`2606.05224v2` (current v2 checked 2026-09-01): Lemma 2.3 gives the standard linear sieve and equation (1.11)/Lemma 3.1 records the level-`1/2` prime mean-value estimate.

Historical publication provenance was also checked against:

- H. Iwaniec, *A new form of the error term in the linear sieve*, **Acta Arithmetica 37 (1980), 307–320**, DOI `10.4064/aa-37-1-307-320`; official IMPAN record remains current and exposes the paper.
- E. Bombieri, *On the large sieve*, **Mathematika 12 (1965), 201–225**, DOI `10.1112/S0025579300005313`; current publisher/MathNet records confirm the version of record.
- Pan--Ding's weighted mean-value theorem is **not needed** for G805's derivation; ordinary Bombieri--Vinogradov suffices. This avoids importing switching-specific weighted errors.

No newer correction/withdrawal affecting the standard results used here surfaced in the targeted status checks.

### Bado status after freeze

The post-freeze search still finds *Restricted almost-prime representations in the binary Goldbach problem* only as an August-2026 ResearchGate preprint / early-stage item. No arXiv/journal version, correction, or withdrawal notice was found in the targeted 2026-09-01 check. G805 does not use its claims as theorem inputs.

## 11. Corollary and scope

Let

\[
a_{\rm BV}=1.880577423557391\ldots,
\qquad
8(2-a_{\rm BV}-\log(a_{\rm BV}-1))=1.9728.
\]

For every fixed `a>a_BV`, (G805.1) and Runbo Li's Theorem 1.1 imply, for all sufficiently large even `N`,

\[
B_a(N)<D_{1,2}(N).
\]

Apart from the negligible possible complement `1`, every element of `D_{1,2}` is either a prime complement (automatically good, with `r=1`) or a canonical semiprime complement. Hence at least one counted representation is not `a`-bad, giving Proposition `(1+a)`.

This corollary is **not binary Goldbach** and does not remove the parity barrier. It is an independent restricted-almost-prime consequence near the Chen side of the interpolation.

## 12. Claim ledger

- `proved_lemma`: fixed-target bad-semiprime upper bound (G805.1), conditional only on standard published sieve/distribution theorems.
- `proved_lemma`: the `r<N^beta` portion of the actual bad condition is lower-order.
- `literature`: Runbo Li's published `1.9728` lower bound; standard linear sieve; Bombieri--Vinogradov.
- `finite_verified` diagnostic: `K_BV(1.9)=1.6428841252626118...`, crossing `a_BV=1.880577423557391...`.
- `comparison only`: G796/Bado factor-4 baseline and Bado `1.768` claim.
- `open`: Bado's refined endpoint audit; any substantial approach toward `a=1`; binary Goldbach.

**Goldbach remains OPEN.**
