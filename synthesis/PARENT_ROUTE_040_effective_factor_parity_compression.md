# Parent Route 040 — exact effective-factor compression of the pure Heath–Brown sector

Date: 2026-08-29

Status: **[exact algebraic lemma / parity-stability diagnosis]**.

This route corrects a prime-power overclaim in Route023 and gives a more useful reorganization of the pure `m_i=1` Heath–Brown sector.  After deleting all unit `n`-coordinates, the coefficient of a term with exactly `s` positive ordered factor variables is exactly `(-1)^(s-1)`, independent of the Heath–Brown order `K` (provided `K>=s`).  Consequently increasing `K` can move low-`j` analytic cells into stronger distribution theorems, but it cannot make the four-effective-factor parity term smaller: its coefficient is always exactly `-1`.

## 1. Setup

Use the order-`K` identity in the standard sign normalization
\[
\Lambda(n)=\sum_{j=1}^K(-1)^{j-1}\binom Kj
\sum_{n=m_1\cdots m_j n_1\cdots n_j\atop m_i\le U}
\mu(m_1)\cdots\mu(m_j)\log n_1.
\]
Restrict to the pure sector `m_1=...=m_j=1`.

For a fixed `j`-tuple `(n_1,...,n_j)`, delete every unit coordinate and preserve the order of the remaining entries.  Suppose the compressed ordered tuple is
\[
(b_1,\ldots,b_s),\qquad b_i>1,\qquad b_1\cdots b_s=n.
\]
For this fixed compressed tuple to contribute the logarithm, the first original coordinate must be positive, hence equal to `b_1`.  The remaining `s-1` positive entries may be placed in any `s-1` positions among the last `j-1` slots.  Therefore the multiplicity is
\[
\binom{j-1}{s-1}
\]
and its contribution is `log b_1`.

## 2. Exact binomial collapse

The coefficient of the compressed ordered `s`-tuple is
\[
A_{K,s}:=
\sum_{j=s}^K(-1)^{j-1}\binom Kj\binom{j-1}{s-1}.
\]
Using
\[
\binom{j-1}{s-1}=\frac{s}{j}\binom js,
\qquad
\binom Kj\binom js=\binom Ks\binom{K-s}{j-s},
\]
and the beta-integral identity
\[
\sum_{\ell=0}^{K-s}(-1)^\ell\binom{K-s}{\ell}\frac1{s+\ell}
=\frac{(s-1)!(K-s)!}{K!},
\]
one obtains
\[
\boxed{A_{K,s}=(-1)^{s-1}.}
\tag{EFC}
\]
This is exact for every `1<=s<=K`.

Hence the whole pure sector can be written
\[
\boxed{
P_K(n)=
\sum_{s=1}^K(-1)^{s-1}
F_s(n),
\qquad
F_s(n):=
\sum_{\substack{b_1\cdots b_s=n\\b_i>1}}
\log b_1.
}
\tag{1}
\]
The dependency-free check gives, for `K=5,10,26`, the coefficient sequence
`+1,-1,+1,-1,+1,...` exactly.

## 3. Prime powers: correction to Route023

For `n=p^e`,
\[
\tau_j(p^e)=\binom{e+j-1}{e},
\]
so
\[
\frac{\tau_j(p^e)}j\log(p^e)
\]
extends to a polynomial whose value at `j=0` is `log p`, not zero.  Therefore the sum over `j=1,...,K` leaves exactly
\[
\boxed{P_K(p^e)=\log p=\Lambda(p^e)}
\]
for `e<=K` (and, whenever the cutoff forces all `m_i=1`, the exact HB identity of course gives the same result generally).  Route023's previous statement that proper prime powers were annihilated was false.

If `n` has at least two distinct prime factors, `tau_j(n)/j` has an additional factor of `j` at the origin; when its degree is `<K`, the finite difference does vanish.  Thus the squarefree-composite calculations in Route023 remain correct.  Route038's `t>=1` lemma is also unaffected, because `binom(j,t)` forces the polynomial to vanish at `j=0` even for prime-power residuals.

Proper prime powers are harmless analytically in the Goldbach application: their total weighted contribution is `O(x^(1/2) log^C x)` after the usual crude reflected-prime bounds.

## 4. Four-factor parity term is order-stable

Equation (EFC) gives, for every `K>=4`,
\[
F_1-F_2+F_3-\boxed{F_4}+F_5-\cdots.
\]
Thus the four-effective-factor term has coefficient
\[
\boxed{-1}
\]
for `K=5`, `K=26`, or any larger fixed order.  Raising the Heath–Brown order therefore cannot itself supply a small coefficient or an extra logarithm for the four-quarter-scale cell.

This explains Route039's geometry:

- high order is still analytically useful because the product of the Möbius slots in low `j` becomes tiny, so Maynard's binary-divisor theorem handles `j=2` and `Triple` handles `j=3`;
- however the effective-factor expansion always reaches the same alternating parity endpoint at `s=4`;
- the stable `x^(1/4)` four-factor obstruction is therefore not an accident of order `5`.

## 5. Relation to cross-j cancellation

Full pointwise summation of (1) reconstructs `Lambda`.  Hence one must not infer that the `F_4` term can simply be deleted by cross-`j` cancellation: solving for `F_4` from the full identity reintroduces `Lambda`, i.e. the original prime problem.

What cross-`j` cancellation can legitimately do is more local:

1. Route038 (`t>=1`) annihilates certain fixed positive-Möbius-slot residuals before localization.
2. Route023 annihilates squarefree/multi-prime pure sectors only when the entire relevant factorization sum is retained.
3. A useful proof still needs either an analytic upper bound for the negative `F_4` parity term, an ordered switching identity that replaces it by a sparser signed sector, or a partial regrouping whose remainder is covered by existing distribution theorems.

This is exactly why the Chen/Wu residual-`P1 -> 0`, residual-`P2` architecture remains relevant: it is a candidate way of modifying the effective `F_4` endpoint without merely rewriting `Lambda`.

## 6. Classification

- compressed pure-sector coefficient `A_{K,s}=(-1)^(s-1)`: **proved exact**;
- Route023 prime-power annihilation claim: **refuted and corrected**;
- Route038 `t>=1` prime-power residual cancellation: **unaffected**;
- increasing fixed HB order weakens the four-factor coefficient: **refuted**;
- high-order HB can still make `j=2,j=3` analytically easier: **yes, independent of this lemma**;
- four-effective-factor parity endpoint disappears by taking `K` large: **false**;
- Goldbach conjecture: **open**.
