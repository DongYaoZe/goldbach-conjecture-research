# G259 RESULT — Vaughan identity attack A

## Verdict

**Partial region / theorem near-miss.**

Applying Vaughan's identity to the von Mangoldt variable **before** any destructive norm inequality gives a useful new reduction: both Vaughan Type-I pieces are removable by the already-audited maximal all-residue Möbius Bombieri–Vinogradov theorem, while a symmetric cutoff forces both factors in the remaining Type-II piece above `N^{1/4-o(1)}`.

Thus the old highly unbalanced fixed `k=2` slice is not intrinsic to this coordinate system: Vaughan recombination absorbs all `b<=N^{1/4-o(1)}` contributions into Type I / the short endpoint. The first surviving obstruction is instead a central fixed-target bilinear two-Möbius form. I found no currently checked large-sieve/BV/dispersion theorem that estimates it at `o(N/log N)`.

Goldbach remains open.

---

## Averaging source

Start from Route118, for any fixed desired saving exponent `J`,

\[
\mathcal P_R(N)
=\sum_{q\le Q}c_R(q)S_q(N)+O_J(NL^{-J}),
\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]

where `L=log N`,

\[
Q=Q_J=\exp(O_J((\log\log N)^4))=N^{o(1)},
\]

and the surviving q-support is `q=1` or `R<q<=Q`.

Use the exact convolution identity

\[
\Lambda
=\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\Lambda_{\le V}
+\mu_{>U}*\Lambda_{>V}*1.
\tag{1}
\]

Let

\[
X_*=N/Q,
\qquad
H=X_*^{1/2}L^{-B_0-3},
\qquad
U=V=H^{1/2}=N^{1/4-o(1)},
\tag{2}
\]

where `B_0` is chosen from maximal Möbius-BV with enough spare logarithmic saving.

There are two successful averaging families.

1. In the first Type-I term
   \[
   \sum_{d\le U}\mu(d)\sum_{dk+qm=N}\mu(m)\log k,
   \]
   fixing `(q,d)` puts `m` in one residue class modulo the **actual modulus**
   \[
   a=d/(d,q).
   \]
   The divisor variable `d` therefore supplies the modulus average required by Möbius-BV. Abel summation costs only `O(L)`.

2. In the second Type-I term, first collapse `h=d\ell`:
   \[
   \eta_{U,V}(h)=\sum_{d\ell=h\atop d\le U,\ell\le V}\mu(d)\Lambda(\ell),
   \qquad |\eta_{U,V}(h)|\le\sum_{\ell|h}\Lambda(\ell)=\log h.
   \]
   The Möbius variable then lies in one residue class modulo
   \[
   a=h/(h,q),
   \]
   and `h<=UV=H` remains inside the square-root BV range.

For fixed q, grouping by the actual modulus costs at most `tau(q)` choices of the gcd. Route118's coefficient budget

\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4
\]

absorbs this after the BV estimate.

**No successful averaging source remains for Type II.** The q-family is sparse and contains an isolated q=1 atom; the divisor/slope average leads to fixed-intercept two-Möbius correlations rather than a one-Möbius progression family.

---

## Fixed-N audit

### Type I

Fixed `N` is **not fatal**. For fixed `(q,d)` or `(q,h)`, `N` merely determines the residue class of `m` modulo `d/(d,q)` or `h/(h,q)`. The external Möbius-BV theorem maximizes over **all** residue classes, including nonprimitive ones, and over all endpoints. Therefore the N-dependent class is legal.

### Type II

Fixed `N` is again the obstruction. Define

\[
\beta_V(b)=\sum_{\ell|b\atop \ell>V}\Lambda(\ell),
\qquad 0\le\beta_V(b)\le\log b.
\]

The exact survivor is

\[
\boxed{
T_{II}^{(V)}(N)=
\sum_{q\le Q}c_R(q)
\sum_{d>U,b>V\atop db<N,\ q\mid N-db}
\mu(d)\beta_V(b)
\mu\!\left(\frac{N-db}{q}\right).
}
\tag{3}
\]

The q=1 atom is

\[
\boxed{
T_{II,1}^{(V)}(N)=
\sum_{d>U,b>V\atop db<N}
\mu(d)\beta_V(b)\mu(N-db).
}
\tag{4}
\]

This is a pointwise every-target bilinear two-Möbius correlation.

Cauchy is useful only diagnostically. On a dyadic box `d~D`, `b~B`, it produces off-diagonal sums

\[
\sum_{d\sim D}
\mu(N-b_1d)\mu(N-b_2d).
\tag{5}
\]

The diagonal contribution alone is harmless: using `DB<=N` and `D<=N^{3/4+o(1)}` it gives at most `N^{7/8+o(1)}`. But trivial treatment of the off-diagonal returns essentially `DBL`, as large as `NL`, while the target is `o(N/L)`. Hence destructive Cauchy loses about two logarithms at the top scale and does not prove the needed estimate. A new theorem must supply cancellation in the fixed-intercept family (5), averaged over growing slopes, or exploit the one specific signed `c_R` aggregate without localization stability.

---

## Quantitative ledger

For each fixed `J>0` choose `Q,U,V` as above.

### q range and selector norms

\[
Q=\exp(O_J((\log\log N)^4))=N^{o(1)},
\]

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\]

### Vaughan cutoffs

\[
U=V=(N/Q)^{1/4}L^{-B_0/2+O(1)}=N^{1/4-o(1)},
\]

\[
UV=(N/Q)^{1/2}L^{-B_0+O(1)}=N^{1/2-o(1)}.
\]

### Type I-A

Actual modulus `a=d/(d,q)<=U`. Abel variation is `O(L)`. After grouping gcds, coefficient multiplicity is at most `tau(q)`. Maximal Möbius-BV plus the selector norm gives

\[
\sum_{q\le Q}c_R(q)A_q=O_J(NL^{-J}).
\]

### Type I-B

After collapsing `h=d\ell`, `h<=UV` and `|eta(h)|<=log h<=L`. Actual modulus `h/(h,q)<=UV`. Hence

\[
\sum_{q\le Q}c_R(q)B_q=O_J(NL^{-J}).
\]

### Small-Lambda endpoint

There are at most `V/q+1` terms for each q, so

\[
\sum_{q\le Q}|c_R(q)C_q|
\ll L(V+Q)(\log R)^2
=N^{1/4+o(1)}
=O_J(NL^{-J}).
\]

### Type II lengths and norms

Every surviving pair obeys

\[
N^{1/4-o(1)}<d,b<N^{3/4+o(1)},
\qquad db>N^{1/2-o(1)}.
\]

On `d~D`, `b~B`,

\[
\|\mu\|_2\le D^{1/2},
\qquad
\|\beta_V\|_\infty\le L,
\qquad
\|\beta_V\|_2\le B^{1/2}L,
\]

with

\[
D,B\in[N^{1/4-o(1)},N^{3/4+o(1)}],
\qquad
N^{1/2-o(1)}\ll DB\ll N.
\]

There are `O(L^2)` dyadic boxes. The required total estimate remains

\[
T_{II}^{(V)}(N)=o(N/L).
\]

---

## Primary-source ledger

### External theorem actually used

**M. Ram Murty and Akshaa Vatwani, “A remark on a conjecture of Chowla,” J. Ramanujan Math. Soc. 33 (2018), 111–123, Proposition 3, printed p.115.**

The proposition states that for every `A>0` there is `B=B(A)` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\ (q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Verified details: all residue classes (not merely coprime), maximal endpoint, square-root/log modulus range, and only `A` controls the required `B`. Murty–Vatwani explicitly identify this as Corollary 1 of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341. The exact usable statement above was checked in the printed Murty–Vatwani source available in the project.

### Dispersion theorem checked as a near-miss, not used as a bound

**Étienne Fouvry and Maksym Radziwiłł, “Level of distribution of unbalanced convolutions,” arXiv:1811.08672, Corollary 1.1 and Theorem 1.1.**

Their primary-source statement averages the absolute discrepancy of a separated multiplicative convolution `alpha_m beta_n` in classes `mn≡a (mod q)` over a dyadic modulus family `q~Q`, with `(q,a)=1`; Corollary 1.1 imposes a Siegel–Walfisz hypothesis on one separated sequence, and Theorem 1.1 gives the precise norm/range version.

It does **not** apply to (3): the extra factor `mu((N-db)/q)` depends jointly on `d,b,q,N`, the relevant q-set is the atom `1` plus a sparse smooth band rather than a full dyadic modulus average, relevant residues may be nonprimitive, and q=1 has no modulus average at all. Removing the quotient Möbius factor by absolute values is quantitatively fatal.

### Vaughan identity

Equation (1) was derived directly from `Lambda=mu*log`, `log=Lambda*1`, and `mu*1=epsilon`; no external Vaughan theorem is being imported.

A finite exact arithmetic sanity check for several cutoffs and fixed `(N,q)` values passed for both (1) and the decomposition of `S_q`. This is only an algebra check, not evidence for Goldbach.

---

## Reusable statement

### Vaughan–BV central-annulus lemma

For every fixed `J>0`, choose the Route118 high-q cutoff `Q=Q_J` and symmetric Vaughan cutoffs `U=V=N^{1/4-o_J(1)}` as in (2). Then, for every sufficiently large fixed even `N`,

\[
\boxed{
\mathcal P_R(N)=T_{II}^{(V)}(N)+O_J(N(\log N)^{-J}),
}
\]

where `T_{II}^{(V)}` is exactly (3), `0<=beta_V(b)<=log b`, and every survivor has

\[
N^{1/4-o(1)}<d,b<N^{3/4+o(1)},
\qquad db>N^{1/2-o(1)}.
\]

This is a rigorous partial-region reduction from exact convolution algebra + Route118 + maximal all-residue Möbius-BV.

### Sharpest no-go from this attack

Neither one-variable Möbius-BV nor the checked Fouvry–Radziwiłł multiplicative-convolution dispersion interface controls the survivor. The first exact unsupported q=1 object is the central fixed-target bilinear form (4); after Cauchy its off-diagonal theorem target is the growing-slope fixed-intercept two-Möbius family (5). Any proposed theorem uniform under ordinary q-localization must in particular control this q=1 atom because the selector support has the gap `2<=q<=R`.

---

## Goldbach

**OPEN.** No closure claim is made.