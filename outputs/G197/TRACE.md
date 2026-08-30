# G197 TRACE — quantitative sieve anatomy of non-Maynard-factorable moduli

Date: 2026-08-30
Task: G197
Status: completed research audit; negative for anatomy-only completion of Route097
Scope: only `outputs/G197/` written. No Lean/lake. No push.

## 0. Question audited

For a squarefree modulus

\[
a\asymp X^t,\qquad \frac{17}{33}<t<\frac9{17},
\]

Route097 applies Maynard's Zhang-style Type-II proposition only when `a=q_1q_2` has a divisor in an appropriate dyadic power range. G197 asks whether, after optimizing the Maynard split exponent `rho`, the moduli with **no** legal divisor are sparse enough (power- or log-sparse) to discard by anatomy/sieve alone, or whether robust prime-factor families survive.

The conclusion is decisive: **the complement contains positive-density squarefree families, including positive-density subfamilies of each fixed Möbius sign. Anatomy alone therefore cannot complete Route097.** Prime and semiprime residuals also survive; the semiprime subfamily already has fixed sign and order `X^t/log X` on every fixed relative-open exponent band.

## 1. Sources read independently

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G197.md`, SHA-256
   `32B51CDBB7D4A6FF6D9192D3E275CDEEDAEA9547170FF7FE9E5B0CF26D1EA99C`.
3. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`, SHA-256
   `B1F9B1DE702963C10D5C5649E2743DE47DC006F1DFA6E3A0AB2922500FF0464C`.
4. James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local primary TeX
   `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256
   `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.
   Its companion bibliography `Uniform.bbl` has SHA-256
   `5C593266B5EDBF3208F36BDA6D993E3E5899238EC1379B832FB55519BD611A9B`.

Primary theorem facts checked directly in Maynard III:

- Definition of the Siegel–Walfisz condition; Maynard explicitly states that `alpha_n=mu(n)` satisfies it.
- Proposition `prpstn:Zhang` ("Type II estimate near x^{1/2}"):
  \[
  Q_1Q_2=x^{1/2+\delta},\qquad Q_1^7Q_2^{12}<x^{4-10\varepsilon},
  \]
  and for the SW factor of length `N`,
  \[
  x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1}.
  \]
- Lemma `lmm:Buchstab`, a Buchstab/fundamental-lemma decomposition, cited there to Maynard I, Lemma 9.2.
- Lemma `lmm:Buchstab2`, the standard rough-number asymptotic using the Buchstab function, cited there to Friedlander–Iwaniec, *Opera de cribro*, Lemma 12.1.
- Lemma `lmm:Sieve`, an upper-bound sieve with `sum lambda_d^+/d << 1/log x`, cited there to Iwaniec–Kowalski, *Analytic Number Theory*, Lemma 6.3.
- Maynard III's own `eq:BadQBound` argument: for a **different** very-small-`delta` factor interval, moduli without a small divisor have count `<< Q_2(delta+loglog x/log x)`. This is useful as a methodological comparison, but its interval and tiny-`delta` regime do not cover Route097's first post-BC collar.

The bibliography identifies Maynard I as arXiv:2006.06572 and gives the standard references Friedlander–Iwaniec, *Opera de cribro* (AMS, 2010) and Iwaniec–Kowalski, *Analytic Number Theory* (AMS, 2004).

No sibling G195/G196 conclusion was imported into the derivation below.

## 2. Exact optimized legal divisor interval

On the symmetric Route097 line `alpha=gamma=t`, suppressing the fixed arbitrarily small theorem epsilon for exponent geometry, the Maynard conditions are

\[
\rho>\frac{12t-4}{5},\qquad \rho<1-t.
\]

Here `q_1\asymp X^\rho`, `q_2\asymp X^{t-\rho}` and `a=q_1q_2`.

Set the small-divisor exponent

\[
s:=t-\rho.
\]

Then, after optimizing over every legal `rho`, a divisor can serve as Maynard's `q_2` iff its exponent lies in

\[
\boxed{J_t=(\ell_t,u_t)},
\qquad
\ell_t:=2t-1,
\qquad
u_t:=\frac{4-7t}{5}.
\]

Thus explicitly

\[
\boxed{2t-1<s<\frac{4-7t}{5}}.
\]

The interval width is

\[
u_t-\ell_t=\frac{9-17t}{5}>0
\]

precisely for `t<9/17`, and collapses at `9/17`.

The complementary large-factor interval for `q_1` is

\[
\frac{12t-4}{5}<\rho<1-t.
\]

A fixed positive theorem epsilon only shrinks these open intervals by `O(epsilon)`. Every family constructed below is placed at fixed positive exponent distance from the endpoints, so the conclusion survives the actual theorem margins.

Sanity checks:

- at `t=17/33`, `ell_t=1/33`, `u_t=13/165`;
- at the Route097 witness `t=21/40`,
  \[
  J_t=\left(\frac1{20},\frac{13}{200}\right)=(0.05,0.065);
  \]
- at `t=9/17`, both endpoints equal `1/17`.

## 3. A robust no-divisor family with positive density

Fix any exponent band

\[
0<s_0<s_1<\ell_t=2t-1.
\]

Let `Y=X^t`. Consider squarefree integers

\[
a=pm\in[Y,2Y],
\]

where

- `m` is squarefree and `X^{s_0}\le m\le X^{s_1}`;
- `p` is prime.

Because `s_1<ell_t`,

\[
p\ge \frac{Y}{m}\gg X^{t-s_1}>X^{t-\ell_t}=X^{1-t}.
\]

Moreover

\[
1-t-u_t
=1-t-\frac{4-7t}{5}
=\frac{1+2t}{5}>0.
\]

Hence `p>X^{u_t+c}` for some fixed `c>0` depending on the chosen band. Every divisor `d|a` is then in exactly one of two classes:

1. `p\nmid d`, so `d|m` and
   \[
   d\le m\le X^{s_1}<X^{\ell_t};
   \]
2. `p|d`, so
   \[
   d\ge p>X^{u_t}.
   \]

Therefore

\[
\boxed{d\notin[X^{\ell_t},X^{u_t}]\quad\text{for every }d|a.}
\]

So these moduli have **no legal Maynard divisor for any optimized rho**.

This is a relative-open configuration: the aggregate exponent of the small squarefree cofactor may vary anywhere in the open interval `(s_0,s_1)`, and the giant prime exponent varies in `(t-s_1,t-s_0)`. All inequalities have fixed exponent margin.

Also `ell_t<t/2` throughout the corridor (indeed `t<2/3`), so `p>m`; hence `p` cannot divide `m`, and `a=pm` is automatically squarefree when `m` is squarefree.

## 4. Quantitative density of the robust family

For fixed `m` in the above band, the number of primes `p` with `pm\in[Y,2Y]` is, uniformly because `Y/m\ge X^{t-s_1}` is a fixed power of `X`,

\[
\pi(2Y/m)-\pi(Y/m)
\sim \frac{Y}{m\log(Y/m)}.
\]

The standard squarefree harmonic asymptotic is

\[
\sum_{n\le z}\frac{\mu(n)^2}{n}
=\frac6{\pi^2}\log z+O(1).
\]

Partial summation therefore gives

\[
\#\mathcal F_{s_0,s_1}(Y)
\sim
\frac6{\pi^2}Y\int_{s_0}^{s_1}\frac{ds}{t-s}
=
\boxed{\frac6{\pi^2}Y\log\frac{t-s_0}{t-s_1}}.
\]

This is a **positive constant proportion of all integers** in the dyadic shell, hence also a positive proportion of the squarefree shell. Since

\[
\#\{n\in[Y,2Y]:\mu(n)^2=1\}\sim\frac6{\pi^2}Y,
\]

the relative proportion among squarefree moduli is

\[
\boxed{\log\frac{t-s_0}{t-s_1}}>0.
\]

Letting the band expand from near `0` to just below `ell_t`, the available lower-density constant approaches

\[
\log\frac{t}{t-\ell_t}
=
\boxed{\log\frac{t}{1-t}}.
\]

Across the corridor this ranges from about `0.0606` near `17/33` to about `0.1178` near `9/17`. Thus even this single giant-prime anatomy accounts for roughly 6–12% of squarefree moduli in the limiting maximal band; it is not power-sparse and not log-sparse.

### Exact Route097 witness

At

\[
t=\frac{21}{40},\qquad J_t=\left(\frac1{20},\frac{13}{200}\right),
\]

choose

\[
\frac1{100}<\frac{\log m}{\log X}<\frac1{25}.
\]

Then the giant prime has exponent

\[
\frac{97}{200}<\frac{\log p}{\log X}<\frac{103}{200},
\]

while every divisor of `m` has exponent `<1/25<1/20` and every divisor containing `p` has exponent `>97/200>13/200`.

The family size is

\[
\#\mathcal F
\sim
\frac6{\pi^2}Y\log\frac{103}{97}
\approx 0.0364866\,Y.
\]

It is about

\[
\log(103/97)\approx0.060018
\]

of all squarefree moduli in that dyadic shell.

## 5. Möbius weight: absolute mass versus raw signed cancellation

On every squarefree modulus in the family, `|mu(a)|=1`. Consequently

\[
\sum_{a\in\mathcal F}|\mu(a)|
=\#\mathcal F
\asymp Y.
\]

So the **absolute Möbius-weighted residual is positive density**. Any route that has already taken absolute values in the modulus variable cannot discard this family by cardinality/sieve anatomy.

There is an important distinction for the raw signed sum. Since `a=pm` and `p\nmid m`,

\[
\mu(a)=-\mu(m).
\]

For the whole broad cofactor band, the prime number theorem and the classical consequence

\[
\sum_{n\le z}\frac{\mu(n)}n\to0
\]

imply, after partial summation with the smooth factor `1/(t-\log_X m)`, that

\[
\sum_{a\in\mathcal F}\mu(a)=o\!\left(\frac{Y}{\log X}\right)
\]

for a fixed band bounded away from exponent `0` and `ell_t` (a standard zero-free-region estimate gives a much stronger quantitative form if desired).

Thus **the unweighted signed count can cancel strongly**, but this does not rescue Route097 by anatomy: its residual object is `mu(a)` multiplied by an arithmetic progression discrepancy depending nontrivially on `a`. Turning the above scalar Mertens cancellation into cancellation of `mu(a) Delta(a)` would require a new signed arithmetic theorem/recombination, exactly the kind of input Route097 lists as still missing. It is not a sparsity statement.

Even more sharply, each Möbius sign occurs on a positive-density bad subfamily. Indeed on squarefree `m`,

\[
1_{\mu(m)=\pm1}=\frac{\mu(m)^2\pm\mu(m)}2.
\]

Since the `mu^2/m` harmonic sum has main term `(6/pi^2)log z` while the `mu/m` harmonic sum is lower order, each parity class contributes asymptotically half of the positive-density family. Therefore there are bad subfamilies of size

\[
\sim \frac3{\pi^2}Y\log\frac{t-s_0}{t-s_1}
\]

with `mu(a)=+1`, and another of the same size with `mu(a)=-1`.

At `t=21/40`, `s_0=1/100`, `s_1=1/25`, each fixed-sign bad family has asymptotic size about

\[
0.0182433\,Y.
\]

So no argument based only on "one Möbius sign is rare" is available either.

## 6. Prime and semiprime residuals

### 6.1 Prime moduli

Every prime `a\asymp Y` has no proper divisor in `J_t`. Their number is

\[
\asymp\frac{Y}{\log Y}=\frac{Y}{t\log X},
\]

and `mu(a)=-1`. This family is only logarithmically sparse, not power-sparse.

### 6.2 Semiprimes with a very small prime factor

Take

\[
a=pq\asymp Y,
\]

with `q` prime and

\[
X^{s_0}<q<X^{s_1},\qquad 0<s_0<s_1<\ell_t.
\]

Then `q<X^{ell_t}` while `p>X^{u_t}`, so `a` again has no legal divisor. This is a relative-open two-prime exponent region

\[
(\log_X q,\log_X p)=(s,t-s),
\qquad s\in(s_0,s_1).
\]

Its size is

\[
\#\mathcal S_{s_0,s_1}(Y)
\sim
\frac{Y}{\log X}
\int_{s_0}^{s_1}\frac{ds}{s(t-s)}.
\]

Hence every fixed open semiprime band has order `Y/log X`, with the fixed Möbius sign

\[
\mu(pq)=+1.
\]

At `t=21/40`, `s\in(1/100,1/25)`, the integral constant is about `2.75488`, so

\[
\#\mathcal S\sim 2.75488\,\frac{Y}{\log X}.
\]

If one lets the small prime range all the way down to constant size, the prime harmonic sum gives the larger order

\[
\asymp \frac{Y\log\log X}{\log X}.
\]

Thus the semiprime residual is visibly present even before the positive-density arbitrary-cofactor family is considered.

## 7. Why Maynard's own "almost all moduli have a factor" sieve step does not apply here

Maynard III contains a useful but different argument (`eq:BadQBound`): in one stage of the proof he needs a divisor in

\[
[x^{28\delta}(\log x)^{5C},x^{1/100}],
\]

and bounds the moduli without such a divisor by

\[
\ll Q_2\left(\delta+\frac{\log\log x}{\log x}\right).
\]

That argument is tied to a regime with `delta` extremely small enough that the displayed interval is nonempty and to a different theorem decomposition. In Route097's symmetric collar

\[
\delta=t-\frac12\in\left(\frac1{66},\frac1{34}\right),
\]

so `28 delta` is already about `0.424` to `0.824`, far above `1/100`. The interval used in that Maynard proof is therefore not a usable substitute for the Route097 factor interval. More fundamentally, the explicit giant-prime family above proves directly that the Route097 complement is positive density.

## 8. Decision for Route097

**Classification: `proved_lemma / route_negative`.**

Proved from the Maynard exponent hypotheses plus standard PNT/squarefree/Mertens facts:

1. After optimizing `rho`, the legal small-divisor exponent interval is exactly
   \[
   J_t=(2t-1,(4-7t)/5).
   \]
2. For every fixed `t` in `(17/33,9/17)` there are relative-open giant-prime/cofactor configurations with no divisor in `J_t`.
3. Such configurations contain a positive-density squarefree family, quantitatively
   \[
   \#\mathcal F_{s_0,s_1}(X^t)
   \sim \frac6{\pi^2}X^t\log\frac{t-s_0}{t-s_1}.
   \]
4. The absolute Möbius mass of this residual is the same positive-density quantity.
5. Each Möbius sign separately occurs on a positive-density bad subfamily.
6. Prime residuals are `asymp X^t/log X`; fixed-open semiprime residuals are `asymp X^t/log X` with `mu=+1`, and the full small-prime semiprime range is `asymp X^t loglog X/log X`.
7. The raw scalar signed sum over the broad `p*m` family can cancel by ordinary Möbius/PNT input, but exploiting that cancellation once it is multiplied by Route097's modulus-dependent discrepancy is a new arithmetic problem, not an anatomy/sparsity argument.

Therefore

\[
\boxed{\text{anatomy alone cannot make Route097 a complete-shell theorem.}}
\]

The viable next target is not a sharper density estimate for the nonfactorable complement. It must be an arithmetic estimate/recombination that treats the giant-prime/cofactor residual (or a theorem that genuinely averages it with the Möbius sign before absolute values).

Goldbach remains open.


