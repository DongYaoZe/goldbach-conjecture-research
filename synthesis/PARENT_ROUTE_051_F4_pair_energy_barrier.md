# Parent Route 051 — localized F4 pair-energy barrier and the fine-cell loophole

Date: 2026-08-29

Status: **[proved coarse-cell multiplicative-energy barrier; fine-cell recombination loophole left open and delegated to G72/G73]**.

## 1. The exact 2+2 coefficient

In the symmetric root cell write `x=P^4`, with each effective factor on a fixed smooth/dyadic interval of scale `P=x^(1/4)`.  After grouping `1+1` against `1+1`, the F4 coefficient has the form

\[
A(u)=\sum_{ab=u}(\log a)W_1(a/P)W_2(b/P),\qquad
B(v)=\sum_{cd=v}W_3(c/P)W_4(d/P),
\]
with `u,v~P^2=x^(1/2)`.

A generic `tau_2` second-moment bound hides an important exact logarithmic cost.  For the sharp model interval `I=[P,2P)`, put

\[
r_I(n)=\#\{(a,b)\in I^2:ab=n\},\qquad
E(P)=\sum_n r_I(n)^2.
\]
Then

\[
\boxed{E(P)\asymp P^2\log P.}
\tag{1}
\]

### Proof of the order in (1)

The equation `ab=cd` may be parameterized by

\[
a=gr,\quad c=gs,\quad b=st,\quad d=rt,\qquad (r,s)=1.
\]
For fixed coprime `(r,s)`, both `g` and `t` lie in the same intersection interval

\[
I_{r,s}=\{h:hr\in[P,2P),\ hs\in[P,2P)\}.
\]
Thus

\[
E(P)=\sum_{(r,s)=1}|I_{r,s}|^2.
\]
The intersection is empty unless `1/2<r/s<2`, and

\[
|I_{r,s}|\ll \frac{P}{\max(r,s)}.
\]
For `m=max(r,s)` there are `O(m)` admissible ordered pairs, hence

\[
E(P)\ll P^2\sum_{m\ll P}\frac1m\ll P^2\log P.
\]
For the reverse inequality, on each dyadic scale `M<=m<2M`, restrict to a fixed wedge such as `3m/4<=min(r,s)<=m`.  Standard Möbius counting gives `\gg M^2` coprime ordered pairs in that wedge, while `|I_{r,s}|\gg P/M`.  Therefore each dyadic `M` contributes `\gg P^2`; summing `\asymp\log P` admissible scales yields the lower bound.

For nonnegative smooth weights bounded below on a central subinterval, the same order persists.  Since `log a~log P` on the cell,

\[
\sum_u|A(u)|^2\asymp P^2(\log P)^3,
\qquad
\sum_v|B(v)|^2\asymp P^2\log P
\tag{2}
\]
for the sharp/positive model, up to fixed smooth-weight constants.

The parent numerical probe `outputs/PARENT/f4_pair_energy_probe.txt` is consistent with (1) and (2).

## 2. Consequence for a direct true-family-size 2+2 Cauchy argument

Let the modulus be a balanced semiprime

\[
q=pr\asymp Q=P^2=x^{1/2},\qquad p,r\asymp P.
\]
The total primitive-character family size over these moduli is

\[
\asymp \frac{Q^2}{(\log P)^2}.
\]
Even granting an ideal true-family-size quadratic large sieve, after the `1/phi(q)` normalization the quadratic constant is of order

\[
\frac{Q}{(\log P)^2}.
\]
Cauchy therefore gives, for the F4 2+2 coefficient,

\[
\frac{Q}{(\log P)^2}\,\|A\|_2\|B\|_2
\asymp
\frac{Q}{(\log P)^2}\cdot P^2(\log P)^2
\asymp QP^2=x.
\tag{3}
\]
Equivalently, divide `A` by `log P`: the normalized pair coefficients still have `L2` product `~P^2 log P`, so family sparsity gives only `x/log P`; restoring the distinguished logarithm returns order `x`.

Thus the special pair coefficient does **not** automatically supply the missing endpoint logarithm inside a coarse-cell `2+2 -> Cauchy -> quadratic large sieve` architecture.  In fact its restricted multiplicative energy records an unavoidable logarithmic collision cost that generic `U(log x)^C` notation concealed.

This strengthens Route027 in the specific F4 setting: simply replacing the generic coefficient class by the actual coarse localized `tau_2` pair coefficients does not by itself beat the family-size barrier.

## 3. What this does NOT rule out

The argument does not apply to an estimate that avoids forming the two pair coefficients before cancellation.  Viable loopholes remain:

1. keep all four variables visible through dispersion/Kuznetsov and take Cauchy later;
2. keep the signed outer `mu(q) log q` weight inside the multilinear form;
3. use cross-j / Chen-Wu cancellation before the quadratic norms are formed;
4. split each `P`-interval into polylog-short cells where product multiplicative energy is almost diagonal, and recombine the cells by a square-function/almost-orthogonal mechanism rather than a triangle inequality.

The fourth loophole is nontrivial.  For `I=[P,P+H]`, numerical probes in `outputs/PARENT/f4_short_interval_energy_probe.txt` show a transition near

\[
H\asymp P/\log P:
\]
for `H << P/log P`, the energy is close to the trivial permutation diagonal `2H^2`, whereas for wider intervals nontrivial collisions grow.  But naively splitting the full dyadic interval into `P/H` cells per variable and summing all cells by absolute values destroys the gain.  The only potentially useful version is an orthogonal/square-summed recombination.  G72/G73 were dispatched specifically to decide this tradeoff.

## 4. Classification

- coarse dyadic pair multiplicative energy `E(P)~P^2 log P`: **proved order of magnitude**;
- distinguished-log pair energy `~P^2 log^3 P`: **proved in the positive sharp model; stable for standard nonnegative smooth cells**;
- ideal true-family-size 2+2 Cauchy gives an endpoint log saving for coarse F4 coefficients: **refuted by (3)**;
- all possible pre-Cauchy four-variable methods are ruled out: **not claimed**;
- polylog-short fine localization can reduce per-cell pair energy: **supported analytically/numerically, but global recombination gain not yet proved**;
- Goldbach conjecture: **open**.
