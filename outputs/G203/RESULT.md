# G203 RESULT — ternary-product additive-convolution route does not match current divisor/Hecke theorems

Status: **hostile audit completed; direct tau3/Hecke reduction rejected; no Goldbach closure.**

## Verdict

For the balanced squarefree-semiprime `d>1` Route086 cell,

\[
q_1q_2b+p_1p_2d=N,
\]

with the four prime factors in their prescribed boxes and `b,d` in their long dyadic boxes, the exact regrouping is

\[
\boxed{\mathcal C(N)=\sum_{x+y=N}A_Q(x)A_P(y)},
\]

where

\[
A_Q(x)=\sum_{q_1q_2b=x}
\rho_Q(q_1,q_2)w_B(b)\log b
\]

and similarly for `A_P`. The prime-pair weight must exclude `q_1=q_2` (because `mu(q^2)=0`) and must respect the original unordered/ordered semiprime normalization.

The decisive conclusion is:

> **`A_Q` and `A_P` are restricted prime-pair/log coefficients, not `tau_3` coefficients and not Hecke eigenvalue sequences. None of the checked fixed-target divisor/Hecke shifted-convolution theorems applies directly to `A_Q*A_P`.**

The best-looking published theorems actually have more than enough power saving in their **error**; the failure is coefficient support/main-term legality, not the exponent.

## 1. Prime indicators cannot be silently replaced by divisor coefficients

`tau_3(x)` counts all ordered factorizations `x=uvw`. `A_Q(x)` counts only those with two distinct prime factors in prescribed intervals and a third factor in a prescribed `b` interval, with weight `log b`.

A task-local exact checker (`coefficient_check.py`) verifies the grouping and exhibits explicit points showing that the restricted coefficient is not even a scalar multiple of `tau_3`. The algebraic reason is already sufficient.

There are legal crude inequalities such as

\[
A_Q(x)\ll (\log N)\tau_3(x),
\]

but they erase the prime-density logarithms and are far too expensive. On a fixed macroscopic box PNT gives

\[
\sum_xA_Q(x)\asymp \frac{N}{\log N},
\]

whereas

\[
\sum_{n\le N}\tau_3(n)\sim \frac12N\log^2N.
\]

So the mean scale differs by roughly `log^3 N` per side. Dividing `tau_3` by this factor may match first moments, but is neither a pointwise majorant nor an exact coefficient identity.

## 2. Topacogullari: error is good, coefficient and main are wrong

I independently fetched and read the primary source arXiv:1506.02608. Its fixed-target dual theorem is

\[
\sum_{n=1}^{N-1}d_3(n)d(N-n)
=M(N)+O(N^{11/12+\varepsilon}),
\]

with an explicit nonzero leading main of order `N log^3 N`. The same source gives a fixed-target `d_3`-Hecke bound `O(N^(11/12+eps))`.

For any fixed polylogarithmic bookkeeping loss, `N^(11/12+eps)=o(N/log N)` (take `eps<1/12`). Thus the error size would be excellent **if** the coefficient fit were legal.

It is not:

- our second coefficient is another restricted prime-pair/log coefficient, not `d(N-n)`;
- it is not a fixed Hecke coefficient either;
- replacing it by `d`/`d_3` only as a positive majorant loses all prime-density logs;
- the divisor theorem's explicit main cannot be dropped as a “sector error”.

A crude `A_Q << log N d_3`, `A_P << log N d` substitution leads to a bound on the scale `N log^5 N`, not `N/log N`. Restoring the missing prime densities requires an additional sieve theorem; it is not contained in the divisor shifted-convolution theorem.

## 3. Assing–Blomer–Li: fixed Hecke slot is fatal

In the primary local TeX for Assing–Blomer–Li (arXiv:2005.13915), Theorem `thm1` controls a ternary product against a **fixed Hecke eigenvalue sequence** and has a `23/24`-type power saving in the comparable fixed-shift regime. Again, this exponent would comfortably survive the target.

However the G203 reflected coefficient is `A_P(N-x)`, not a fixed Hecke sequence. ABL Proposition `lem9` does permit arbitrary bounded sequences on the product side, but the shifted side remains Hecke, and its proof begins by Cauchy-Schwarz and converts to a Hecke-Hecke correlation. The arbitrary slots therefore do not license replacing the Hecke sequence by the second restricted semiprime/log coefficient.

**Direct ABL match: no.**

## 4. No checked fixed-target tau3*tau3 theorem

I independently fetched Baier–Browning–Marasingha–Zhao, arXiv:1101.5464. Their `d_3(n)d_3(n+h)` results are moments **averaged over the shift `h`**; Theorem 1 bounds `sum_{h<=H} Delta(N,h)`. This is not a pointwise theorem for one prescribed even Goldbach target.

A current literature scan through 2026 found newer automorphic/Hecke and shift-averaged ternary-divisor work, but no unconditional pointwise fixed-target `d_3*d_3` theorem matching this cell. This is a no-match certificate for the sources checked, not a universal impossibility claim.

## 5. What can and cannot be said about a sector main

Because the balanced-semiprime `d>1` cell has frozen Möbius signs `+1`, it is positive. Its first moments satisfy

\[
\sum_x A_Q(x)\asymp N/\log N,
\qquad
\sum_y A_P(y)\asymp N/\log N.
\]

Consequently the convolution, averaged over targets in its natural support, has positive scale

\[
\asymp N/\log^2N.
\]

So the sector is **not a zero-main discrepancy**. Any circle/shifted-convolution theorem that returns a local principal term must keep it until Route093-style complete recombination.

But this is not an `N/log N` obstruction: `N/log^2N=o(N/log N)`. I did **not** prove a fixed-even-`N` lower bound of order `N/log N`, and the natural density calculation does not suggest one for this fully semiprime-by-semiprime box. A rigorous uniform absolute `o(N/log N)` bound may still be possible by sieve methods; it is simply not obtained by the proposed `tau_3`/Hecke substitution.

## 6. The exact missing theorem interface

To make this additive-product route close the full cell, one needs one of the following genuinely new/legal inputs:

1. a fixed-target theorem directly for the prime-restricted coefficients
   \[
   \sum_{x+y=N}A_Q(x)A_P(y),
   \]
   with either an absolute `o(N/log N)` bound or an explicit local main plus `o(N/log N)` error; or
2. a sieve-weighted/divisor-expanded shifted-convolution theorem whose hypotheses explicitly allow the prime-detecting weights in all four short factors and whose log losses still leave `o(N/log N)` after all dyadic partitions.

An ordinary `tau_3*tau_3`, `tau_3*d`, or ternary-product-versus-Hecke theorem is not that input.

## Claim classification

- Exact grouped coefficient: **proved_lemma**.
- Repeated-prime diagonal exclusion / ordering normalization: **proved_lemma**.
- Direct replacement by `tau_3`: **refuted**.
- Direct ABL/Topacogullari Hecke match: **refuted**.
- Topacogullari power-saving error would meet the numerical target under a legal mapping: **literature**.
- Checked `d_3*d_3` result is shift-averaged, not fixed target: **literature**.
- Uniform absolute smallness of the original semiprime-by-semiprime cell: **open in this audit**.
- Goldbach conjecture: **open**.

Primary/source details and exact theorem passages are recorded in `TRACE.md`.
