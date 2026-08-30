# Parent Route 038 — exact partial cross-j cancellation with positive Möbius slots

Date: 2026-08-29

Status: **[new exact algebraic lemma; narrows but does not yet close G58's four-effective-factor box]**.

Route023 treated only the pure `m_i=1` sector of the Heath--Brown identity.  The same finite-difference mechanism extends much further: after fixing any positive number `t>=1` of **non-unit Möbius-slot values**, the complete sum over all higher `j`-layers with only unit slots added annihilates every residual integer whose total prime-factor multiplicity is at most `K-t`, where `K` is the order of the Heath--Brown identity.

This is exact and pointwise.  In particular, for the `K=5`, `j=2` cell isolated by G58, fixing the two positive Möbius variables kills the entire residual sector `Omega(R)<=3`.  Hence the pure model `m_1,m_2~x^(1/5)`, `n_1,n_2~x^(3/10)` with `n_1,n_2` prime is not a genuine cross-layer obstruction.

The first surviving residual layer has `Omega(R)=4`; controlling that layer uniformly is still open and is where the parity/dyadic-aggregation issue reappears.

## 1. Heath--Brown identity and sector decomposition

Use the standard order-`K` identity
\[
\Lambda(n)=\sum_{j=1}^K(-1)^{j-1}\binom Kj
\sum_{\substack{n=m_1\cdots m_j n_1\cdots n_j\\m_i\le U}}
\mu(m_1)\cdots\mu(m_j)\log n_1,
\qquad U=2x^{1/K}.
\tag{1}
\]

Fix `t>=1` and a fixed ordered list of non-unit admissible Möbius values
\[
\mathbf a=(a_1,\ldots,a_t),\qquad 1<a_i\le U,
\]
and put
\[
A=a_1\cdots a_t,\qquad R=n/A.
\]

In a `j`-layer, isolate the terms for which, after deleting all unit `m`-coordinates, the remaining ordered list is exactly `a_1,...,a_t`.  There are `binom(j,t)` choices of their positions.  All other `m`-coordinates equal 1.

For fixed `R`, the complete sum over the `n`-coordinates is
\[
\sum_{n_1\cdots n_j=R}\log n_1
=\frac{\tau_j(R)}j\log R.
\tag{2}
\]
Therefore the whole fixed-`a` sector has coefficient
\[
\boxed{
C_{K,t}(R)
=\mu(a_1)\cdots\mu(a_t)\log R
\sum_{j=t}^K(-1)^{j-1}\binom Kj\binom jt\frac{\tau_j(R)}j .
}
\tag{3}
\]
This grouping is performed **before dyadic localization of the `n_i` variables**, so no matching of individual higher-`j` dyadic boxes is required.

## 2. Finite-difference annihilation

For every `R>1`,
\[
P_R(j):=\frac{\tau_j(R)}j
\]
is a polynomial in `j` of degree `Omega(R)-1`.  This follows prime-power by prime-power from
\[
\tau_j(p^e)=\binom{e+j-1}{e}
\]
and multiplicativity.

For `t>=1`,
\[
\binom jt P_R(j)
\]
is a polynomial of degree
\[
t+\Omega(R)-1
\]
and vanishes at every integer `0<=j<t`, in particular at `j=0`.  Hence the sum in (3) is the `K`-th alternating finite difference of that polynomial.  It is therefore zero whenever
\[
\boxed{t+\Omega(R)\le K.}
\tag{4}
\]
Thus
\[
\boxed{C_{K,t}(R)=0\qquad(t\ge1,\ t+\Omega(R)\le K).}
\tag{PCJ}
\]

Route040 corrects Route023's earlier prime-power overclaim.  Unlike the corrected Route023 `t=0` statement, this lemma has no prime-power exception: the factor `binom(j,t)` forces the polynomial to vanish at `j=0`.  So (PCJ) holds for non-squarefree residuals as well.

## 3. Exact consequence for the G58 `j=2` boundary

Take `K=5` and fix two non-unit Möbius values `a_1,a_2`; then `t=2`.  Equation (PCJ) gives
\[
\boxed{\Omega(R)\le3\quad\Longrightarrow\quad C_{5,2}(R)=0.}
\tag{5}
\]

For a squarefree residual with `r=Omega(R)`, the coefficient polynomial reduces to
\[
\sum_{j=2}^5(-1)^{j-1}\binom5j\binom j2 j^{r-1}.
\]
The exact values are
\[
r=1,2,3:\ 0,\qquad r=4:\ 60,
\]
so the first surviving residual layer is exactly `Omega(R)=4`.

In particular, for
\[
a_1=p,\ a_2=q\asymp x^{1/5},\qquad R=rs,\ r,s\asymp x^{3/10}
\]
with `p,q,r,s` prime, the entire contribution of the fixed positive Möbius pair across `j=2,3,4,5` is identically zero.  The `j=2` witness seen after separate-cell triangle inequalities is therefore algebraically artificial in this sub-sector.

The same statement remains true if `R` is a prime power or a product with `Omega(R)=3`.

## 4. Why this does not yet close the four-factor box

For `K=5,t=2`, the first survivor has `Omega(R)>=4`.  This is not automatically sparse enough after summing all prime-factor scale patterns.  A fixed multiplicative box with four power-sized residual primes has four prime-density logarithms, but summing unrestricted factor scales can recover logarithmic volume; G58 correctly warned that a fixed-cell `r>=5` bound cannot be globalized by paying an unrestricted `O((log x)^{r-1})` number of dyadic cells.

In the Route032 all-gap sector one gains extra structure:

- any residual variable already assumed rough and avoiding the medium interval has its prime factors above the active upper cutoff;
- a positive Möbius variable either contains a medium prime (Route033), contains a power-sized large prime, or is composed only of very small primes.

This makes the surviving `Omega(R)>=4` sector more structured than an arbitrary almost-prime family, but an aggregation theorem is still required.  The present lemma alone must **not** be upgraded to a proof that all `j=2` cells vanish.

## 5. General structural form

For every `t>=1`, all fixed-positive-`m` sectors with
\[
t+\Omega(R)\le K
\]
cancel exactly.  Thus a useful pre-triangle organization of the order-`K` identity is:

1. the pure `t=0` prime/prime-power remainder from Route023;
2. exact zero sectors satisfying (PCJ);
3. only sectors with `t+Omega(R)>=K+1` left for analytic estimation.

This is a sharper partial cross-`j` decomposition than Route023, but if carried all the way it ultimately reconstructs `Lambda`; its value is that it removes specific low-complexity composite cells **before** applying distribution estimates.

## 6. Reproducibility

Parent exact check (2026-08-29) evaluated
\[
\sum_j(-1)^{j-1}\binom Kj\binom jt j^{r-1}
\]
for `K=4,5,6`, `t=1,2,3`.  For `K=5,t=2` it returned
`r=1,2,3 -> 0`, `r=4 -> 60`, `r=5 -> 840`, `r=6 -> 7500`, exactly matching (PCJ).

## 7. Classification

- formula (3): **exact algebra**;
- finite-difference criterion (PCJ): **proved lemma**;
- G58 pure `j=2`, two-positive-`m`, residual `Omega<=3` sector survives cross-`j`: **refuted**;
- Route023 applies only to `m_i=1`: **too narrow; extended by this route**;
- all positive-length four-factor cells are now controlled: **not proved**;
- first surviving `K=5,t=2` residual layer: **`Omega(R)=4`**;
- summing that layer with enough saving uniformly over all factor scales: **open**;
- Goldbach conjecture: **open**.
