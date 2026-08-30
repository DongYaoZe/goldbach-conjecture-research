# Parent Route 037 — medium-gap/BC extension removes the perfectly balanced j=3 and j=4 MainProp witnesses

Date: 2026-08-29

Status: **proved reduction conditional on the already-audited Route033 short-prime weighted Type-II lemma; same analytic interface, stronger sieve remainder.**

## 1. General fixed-factor setup

Consider one localized Heath--Brown cell whose original positive-length variables are

\[
v_1,\dots,v_r,
\qquad \prod_{i=1}^r v_i\asymp x,
\]

with fixed `r`, each coefficient bounded in modulus by a fixed divisor function or by `1`, and with at most one Heath--Brown logarithmic factor.  In the applications below the variables are the original `m_i,n_i`; on the Möbius variables `|mu(m_i)|<=1`.

The Route006 semiprime physical coefficient contributes at most one further factor `log x`.  Thus there are at most **two explicit logarithmic losses**.

Take

\[
y=\exp((\log x)^{1/10}),
\qquad z=x^{1/100}.
\]

Partition every original positive-length variable according as it contains a prime factor in `[y,z]`.

## 2. Gap-sifted sector with r variables

For a localized interval of length/scale `V`, the same dimension-one upper beta sieve audited in G55 gives

\[
\#\{v\asymp V:(v,\prod_{y\le p\le z}p)=1\}
\ll
V\frac{\log y}{\log z}+x^{o(1)}
\ll V(\log x)^{-9/10}+x^{o(1)}.
\]

For fixed `r` independent Cartesian variables, the all-gap-sifted tuple count is therefore

\[
\ll x(\log x)^{-9r/10}+x^{1-c_r+o(1)}.
\tag{2.1}
\]

After restoring the single HB logarithm and the Route006 `log d`,

\[
\ll x(\log x)^{2-9r/10}+x^{1-c_r+o(1)}.
\tag{2.2}
\]

Hence this is `o(x/log^2 x)` whenever

\[
\frac{9r}{10}-2>2,
\]

i.e. for every integer

\[
\boxed{r\ge5.}
\tag{2.3}
\]

This criterion is deliberately crude and ignores any prime-density savings already present in some variables.

## 3. Medium-prime sector and independence of the original coefficient type

Suppose some original variable `v_i` has a prime factor

\[
s\in[y,z].
\]

Choose the first such original variable and first occupied fine multiplicative prime cell, exactly as in Route032/G55.  Remove the same-cell repeated-prime exception; its total contribution is bounded by

\[
x(\log x)^2\frac{\Delta}{\log y}+x^{1-c+o(1)}
=o(x/\log^2x)
\]

for `Delta=(log x)^(-20)`.

Fouvry--Radziwill factorization then writes the selected variable uniquely as

\[
v_i=bsc,
\]

with the long-side factor restrictions depending on the cell but not on the exact `s`.  Mellin/product-cutoff separation, as audited in G55, turns the localized cell into a finite/polylogarithmic combination

\[
\sum_{s\sim S} \beta_s
\sum_{m\sim x/S}\alpha_m\,u_1(ms\bar a;q),
\qquad y\le S\le z,
\tag{3.1}
\]

where `alpha_m` is divisor-bounded.

The coefficient on `s` remains a prime-supported 1-bounded coefficient in all original HB cases:

- if `v_i` is an unweighted `n` variable, `beta_s=1_P(s)` up to a smooth phase;
- if `v_i` carries the sole HB logarithm, split `log(bsc)=log s+log(bc)`, producing two admissible separated terms;
- if `v_i=m_j` carries a Möbius factor, squarefree support gives
  \[
  \mu(m_j)=\mu(s)\mu(m_j/s)=-\mu(m_j/s),
  \]
  so the short factor is again only a signed prime indicator while the remaining Möbius factor is absorbed in `alpha_m`.

Thus the number of original factors and the presence of Möbius coefficients do **not** change the Route033 nonzero-frequency Bettin--Chandee geometry.  The same arbitrary bounded balanced-semiprime modulus weight is allowed.

By the G55-audited corrected Route033 estimate, each medium-prime cell has arbitrary logarithmic saving uniformly for

\[
y\le S\le x^{1/100},
\qquad q=pr=x^{1/2+o(1)},
\qquad p,r=x^{1/4+o(1)}.
\]

Polylogarithmically many choices remain `o(x/log^2x)`.

## 4. Perfectly balanced j=3 witness

The Route036 `j=3` witness has the six original variables

\[
m_1,n_1,m_2,n_2,m_3,n_3
\asymp x^{1/6}.
\]

Thus `r=6`.  If all six avoid `[y,z]`, (2.2) gives

\[
\boxed{
O\left(x(\log x)^{-17/5}\right)
=o(x/\log^2x).
}
\]

Otherwise extract the first medium prime from whichever of the six variables contains one and use (3.1) plus Route033.

Therefore the perfectly balanced `j=3` / balanced-semiprime joint MainProp witness found in Route036 is removed at the Route006 dyadic target scale.

## 5. Perfectly balanced j=4 witness

The corresponding `j=4` block has eight original variables

\[
m_1,n_1,\dots,m_4,n_4\asymp x^{1/8}.
\]

Now `r=8`, and the all-gap-sifted contribution after both logarithmic losses is

\[
\boxed{
O\left(x(\log x)^{-26/5}
ight)
=o(x/\log^2x).
}
\]

Every complementary medium-prime cell again has the identical Route033 short-prime interface.  Hence this direct-MainProp endpoint witness is also removed.

## 6. General lesson

For any fixed HB cell with at least five independent positive-length original factors whose product has full `x` scale, failure of direct MainProp at a balanced semiprime modulus does not by itself create a parity obstruction:

- no medium prime in any of the `r>=5` factors gives enough multiplicative-sieve logarithms to beat the dyadic target;
- presence of a medium prime creates a tiny prime short factor in the published Bettin--Chandee range, independently of whether the selected original coefficient was `1`, `log`, or `mu`.

The remaining dangerous cells must therefore have **fewer than five effective positive-length original factors**, or contain substantial unit/subpower factors so that the full Cartesian gap-sieve saving cannot be charged independently.

This sharply changes the next global coverage problem: enumerate the low-effective-factor HB cells rather than all j-layers indiscriminately.

## 7. Classification

- all-gap-sifted `r`-factor bound (2.2): **proved by product of the G55-audited one-dimensional upper sieve bounds**;
- threshold `r>=5` suffices after two log losses: **proved algebraically**;
- extracting a medium prime from an HB Möbius variable destroys separability: **false; squarefree multiplicativity preserves a signed prime short coefficient**;
- same Route033 BC interface applies after extraction: **proved reduction, using G55's arbitrary-long-coefficient audit**;
- perfectly balanced j=3 witness from Route036 remains open: **removed by this reduction**;
- perfectly balanced j=4 witness from Route036 remains open: **removed by this reduction**;
- every HB cell has at least five effective factors: **false; new remaining coverage problem**;
- Goldbach conjecture: **open**.


## G58 scope correction (2026-08-29)

G58 independently verified the balanced `j=3,j=4` applications, but corrected two global overstatements. For an arbitrary fixed-power factor cell the upper cutoff must be chosen cellwise, `z_i=x^{zeta_i}` with `0<zeta_i<min(1/100,v_i/4)`, rather than one literal `x^{1/100}` for every possible tiny `v_i`. Also the `r=5` fixed-cell reserve is only `log^{-1/2}x`; it does **not** by itself pay an unrestricted `O((log x)^{r-1})` count of all dyadic HB scale cells. Thus Route037 is proved for the stated balanced witness cells and as a fixed-cell lemma, not yet as a global all-HB-cells theorem.
