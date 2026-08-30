# G197 RESULT — non-Maynard-factorable modulus anatomy is not sparse

## Verdict

**`proved_lemma / route_negative`** for anatomy-only completion of Route097.

Let

\[
a\asymp X^t,\qquad \frac{17}{33}<t<\frac9{17},
\]

be squarefree. On the symmetric Route097 line, Maynard's Zhang-style Type-II conditions give

\[
\frac{12t-4}{5}<\rho<1-t
\]

for `q_1\asymp X^\rho`. Writing the complementary divisor `q_2\asymp X^s`, `s=t-rho`, and optimizing over all legal `rho`, the exact legal small-divisor interval is

\[
\boxed{J_t=\left(2t-1,\frac{4-7t}{5}\right)}.
\]

Its width is `(9-17t)/5`; it collapses only at `t=9/17`.

## Positive-density bad family

Fix any

\[
0<s_0<s_1<2t-1,
\]

put `Y=X^t`, and take

\[
a=pm\in[Y,2Y],
\]

with `p` prime and `m` squarefree in `[X^{s_0},X^{s_1}]`.

Then every divisor of `a` either divides `m` and is `<X^{2t-1}`, or contains `p` and is `>X^{(4-7t)/5}`. Hence **no divisor of `a` lies in any legal Maynard interval**, even after optimizing `rho`.

Quantitatively,

\[
\boxed{
\#\{a=pm\text{ in this family}\}
\sim
\frac6{\pi^2}Y\log\frac{t-s_0}{t-s_1}
}
\]

by the PNT and `sum_{m<=z} mu(m)^2/m=(6/pi^2)log z+O(1)`.

Thus the nonfactorable complement is not power-sparse or log-sparse: it contains a **positive-density** squarefree family. Relative to all squarefree moduli, this family has limiting proportion

\[
\log\frac{t-s_0}{t-s_1}>0.
\]

Expanding the band toward `(0,2t-1)` makes this lower-density constant approach

\[
\log\frac{t}{1-t},
\]

about 6.1% near `17/33` and 11.8% near `9/17`.

At Route097's clean witness `t=21/40`, the legal band is

\[
(1/20,13/200)=(0.05,0.065).
\]

Taking `log_X m` in `(1/100,1/25)` gives `log_X p` in `(97/200,103/200)` and a bad-family size

\[
\frac6{\pi^2}Y\log(103/97)
\approx0.0364866Y,
\]

about 6.0% of all squarefree moduli in the shell.

## Möbius weight

Because the family is squarefree,

\[
\sum_{a\in\mathcal F}|\mu(a)|=\#\mathcal F\asymp Y.
\]

So its **absolute Möbius mass is positive density**. Moreover, splitting the squarefree cofactors by `mu(m)=+1` and `mu(m)=-1`, each class supplies asymptotically half the family; hence there are positive-density bad subfamilies of each fixed sign `mu(a)=+1` and `mu(a)=-1`.

The raw scalar signed sum over the whole broad `p*m` family can cancel strongly (`sum mu(m)/m -> 0` gives `sum_{a in F} mu(a)=o(Y/log X)` for a fixed exponent band). But Route097 needs control of `mu(a)` times an `a`-dependent progression discrepancy. Exploiting that cancellation would require a new signed arithmetic estimate/recombination, not anatomy alone.

## Prime and semiprime survivors

Prime moduli are automatically bad and number `asymp Y/log Y`, with `mu=-1`.

More robustly, for primes `q,p` with

\[
X^{s_0}<q<X^{s_1},\qquad pq\asymp Y,
\]

where `(s_0,s_1)\Subset(0,2t-1)`, the semiprime `pq` has no legal divisor and

\[
\#\{pq\}
\sim
\frac{Y}{\log X}\int_{s_0}^{s_1}\frac{ds}{s(t-s)}.
\]

This is a relative-open semiprime exponent family of order `Y/log X` with fixed sign `mu(pq)=+1`. Allowing the small prime down to constant size gives order `Y loglog X/log X`.

## Consequence

\[
\boxed{\text{Route097 cannot be completed by sieve/anatomy sparsity alone.}}
\]

The residual giant-prime/cofactor anatomy has positive density. A complete-shell extension must instead supply a theorem for this residual arithmetic family or exploit Möbius cancellation **before** absolute values/principal-term separation.

Primary source checked: James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, Proposition `prpstn:Zhang` and its Buchstab/upper-bound-sieve preparatory lemmas in local source `outputs/G127/sources/maynard_III/Uniform.tex` (SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`).

This does not prove Goldbach.

