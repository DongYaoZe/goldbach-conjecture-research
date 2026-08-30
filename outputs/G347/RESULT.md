# G347 RESULT — Route138 pre-Poisson Maynard attachment audit

## Verdict

**CERTIFIED PARTIAL THEOREM ATTACHMENT, with one source-level correction.**

Maynard's Zhang-style Type-II theorem really does apply, before Poisson, to the **centered discrepancy** of the reduced selected factorable Route125 log-lift anatomy
\[
a=q_1q_2,\qquad (a,N)=1,
\]
provided the modulus factors lie in the source's fixed-margin window. The fixed Goldbach target causes no quantifier problem because Maynard's nested residue suprema permit the choice
\[
b\equiv N\pmod{q_1},
\qquad a_{\rm res}\equiv N\pmod{q_1q_2}
\]
for every pair.

The parent Route138 epsilon-free polygon is correct as an **open-limit shorthand**, but the literal primary theorem has the same fixed small `epsilon` in all inequalities. At
\[
\alpha=1/2
\]
the exact source-level beta window is
\[
\boxed{
\frac25+3\epsilon<\beta<\frac35-3\epsilon,
}
\]
not literally the closed statement `2/5<beta<3/5` with a frozen epsilon.

This certifies a genuine centered-discrepancy subsector beyond Route135's Bettin–Chandee wall `beta=10/19`, but **does not delete the selected anatomy itself**: its arithmetic principal/zero contribution remains and may not be discarded sectorwise. Goldbach remains OPEN.

## Exact pre-Poisson reduction

Route125's lifted smooth box is
\[
\mathcal S
=-\sum_{ab+mf=N}\mu(a)(\mu*\mu)(m)
\frac{\log b\,\log f}{\log(mf)}W.
\]
Write
\[
\kappa=\mu*\mu.
\]
For fixed `a`,
\[
ab+mf=N
\iff
mf\equiv N\pmod a,
\qquad b=\frac{N-mf}{a}.
\]
On the reduced sector `(a,N)=1`, every congruence solution automatically satisfies `(mf,a)=1`. Hence define
\[
\Delta_a
=\sum_{m,f}\kappa(m)G_N(a,m,f)
\left(
1_{mf\equiv N\,(a)}-
\frac{1_{(mf,a)=1}}{\phi(a)}
\right),
\]
where
\[
G_N(a,m,f)=
\frac{\log((N-mf)/a)\log f}{\log(mf)}
W\!\left(a,\frac{N-mf}{a},m,f\right).
\]
For any selected reduced modulus anatomy `A_sel`, the exact decomposition is
\[
\boxed{
\mathcal S^{\rm red}_{\rm sel}
=
\mathcal P^{\rm red}_{\rm sel}
-
\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a,
}
\]
with retained principal term
\[
\boxed{
\mathcal P^{\rm red}_{\rm sel}
=-\sum_{a\in\mathcal A_{\rm sel}}
\frac{\mu(a)}{\phi(a)}
\sum_{m,f\atop(mf,a)=1}
\kappa(m)G_N(a,m,f).
}
\]
G347 does not estimate this principal term separately.

## Primary-source theorem audit

Primary source:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, 15 Jun 2020.

Fresh primary PDF cached at
`outputs/G347/sources/maynard_2006.08250.pdf`, SHA-256

`561508E19CD9B56A8CBB68BE5C238B213F58AA3973DBEC3EB201B7834AD56F4C`.

Primary TeX independently read at
`outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256

`E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

### Definition 1, p. 8

Maynard's Siegel–Walfisz condition requires, for every `d,q>=1`, `(a,q)=1`, and every saving exponent `A>1`,
\[
\left|
\sum_{n\sim X\atop n\equiv a(q),(n,d)=1}\alpha_n
-
\frac1{\phi(q)}
\sum_{n\sim X\atop(n,dq)=1}\alpha_n
\right|
\ll_A
\frac{X\tau(d)^{O(1)}}{(\log X)^A}.
\]

### Proposition 5.3, p. 9

Maynard's “Type II estimate near `x^{1/2}`” assumes divisor-bounded coefficients `alpha_n,beta_m`, with `alpha_n` satisfying Definition 1, and
\[
Q_1Q_2=x^{1/2+\delta},
\qquad NM\asymp x,
\]
\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\]
\[
x^{2\delta+\epsilon}Q_1<N<\frac{x^{1-\epsilon}}{Q_1}.
\]
It then gives arbitrary-log saving for
\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(a,q_1q_2)=1\\a\equiv b(q_1)}}
\left|
\sum_n\alpha_n\sum_m\beta_m
\left(
1_{nm\equiv a(q_1q_2)}-
\frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}
\right)
\right|.
\]

The theorem therefore already sums the complete dyadic `q_1,q_2` L1 family. No polynomial factor-family cardinality may be appended after applying it.

## Coefficient and Siegel–Walfisz audit

The arbitrary Route125 coefficient satisfies
\[
\kappa(m)=\sum_{d|m}\mu(d)\mu(m/d),
\qquad
|\kappa(m)|\le\tau(m).
\]
Thus it is admissible as Maynard's divisor-bounded non-SW factor.

The smooth `f` factor can be the SW sequence. More precisely, if `w` is smooth on `f\asymp F`, with bounded size and polylogarithmic total variation, then for any reduced residue `r mod q`, elementary CRT plus the divisor expansion of `1_{(f,d)=1}` gives
\[
\sum_{f\sim F\atop f\equiv r(q),(f,d)=1}w(f)
=
\frac1q
\prod_{p|d,p\nmid q}\left(1-\frac1p\right)
\int w
+O(\tau(d)(\log N)^C).
\]
Averaging the same formula over all reduced residues modulo `q` gives exactly Maynard's comparison term. Since in the claimed window `F=N^{1-\beta}` has fixed positive power length, the error is smaller than
\[
F\tau(d)^{O(1)}(\log F)^{-J}
\]
for every fixed `J`.

This remains true after normalized `log f` and polylogarithmic Mellin twists. The raw `log f` must first be normalized by a global `log N`; otherwise it is not bounded by a fixed power of `tau(f)` on primes.

## Coupled `log b/log(mf)` weight

After substituting `b=(N-mf)/a`, normalize
\[
a=A u,\qquad m=Mx,\qquad f=Fy.
\]
On a central/macroscopic smooth box, after pulling out the normalized `log f`, the remaining quotient/logarithmic weight is a smooth function
\[
H_N(u,xy).
\]
Two-dimensional Mellin inversion gives
\[
H_N(u,v)=\iint \widehat H_N(s,t)u^{is}v^{it}\,ds\,dt,
\]
and because `v=xy`,
\[
u^{is}v^{it}=u^{is}x^{it}y^{it}.
\]
Thus each Mellin component is exactly of Maynard's bilinear product form: a bounded modulus weight, a divisor-bounded `m` coefficient, and a smooth SW `f` coefficient. Polylogarithmic frequency truncation has arbitrary-log tail and only polylogarithmic transform/SW costs.

No hidden prime coefficient or illegal product weight remains.

## Fixed-N residue audit

For a selected factorization
\[
a=q_1q_2,\qquad(a,N)=1,
\]
choose in Proposition 5.3
\[
b_{q_1}=N\pmod{q_1},
\qquad
a_{q_1,q_2}=N\pmod{q_1q_2}.
\]
Then
\[
(b_{q_1},q_1)=1,
\quad
(a_{q_1,q_2},q_1q_2)=1,
\quad
a_{q_1,q_2}\equiv b_{q_1}\pmod{q_1}.
\]
The fixed target `N` is therefore handled by theorem uniformity; no target averaging is used.

## Exact alpha-beta polygon

At exponent level let
\[
A=N^\alpha,
\qquad M=N^\beta,
\qquad F=N^{1-\beta},
\]
and set
\[
Q_1=N^\rho,
\qquad Q_2=N^{\alpha-\rho},
\qquad \delta=\alpha-\frac12.
\]
Use `f` as Maynard's SW factor, so its length exponent is
\[
\gamma=1-\beta.
\]

Maynard's three literal inequalities become
\[
12\alpha-5\rho<4-10\epsilon,
\]
\[
\rho+2\alpha-1+\epsilon<1-\beta,
\]
\[
1-\beta<1-\rho-\epsilon.
\]
Equivalently
\[
\boxed{
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min(2-\beta-2\alpha-\epsilon,\,\beta-\epsilon).
}
\]
For the Route125 relevant range `alpha>=1/2`, eliminating `rho` gives precisely
\[
\boxed{22\alpha+5\beta<14-15\epsilon,}
\]
\[
\boxed{12\alpha-5\beta<4-15\epsilon.}
\]
Equivalently the literal nonempty polygon is
\[
\boxed{
\frac12\le\alpha<\frac9{17}-\frac{15}{17}\epsilon,
\qquad
\frac{12\alpha-4+15\epsilon}{5}
<\beta<
\frac{14-22\alpha-15\epsilon}{5}.
}
\]
Dropping the fixed epsilon only after moving to an open limiting statement yields Route138's parent inequalities
\[
22\alpha+5\beta<14,
\qquad
12\alpha-5\beta<4.
\]

## The claimed alpha=1/2 window

At
\[
\alpha=1/2,
\]
Maynard requires
\[
\frac25+2\epsilon<\rho<
\min(\beta-\epsilon,1-\beta-\epsilon).
\]
This interval exists exactly when
\[
\boxed{
\frac25+3\epsilon<\beta<\frac35-3\epsilon.
}
\]
Hence
\[
\boxed{2/5<\beta<3/5}
\]
is a correct epsilon-free **open-limit** window.

Writing the small complementary factor exponent as
\[
\sigma=\frac12-\rho,
\]
the literal anatomy condition is
\[
\boxed{
|\beta-1/2|+\epsilon<\sigma<1/10-2\epsilon.
}
\]
Thus Maynard's `q_1` is the large factor and `q_2` is the selected small divisor. This remains only a factorable modulus subsector.

## Exact witness beyond the Bettin–Chandee wall

Take
\[
\alpha=1/2,
\quad
\beta=11/20,
\quad
\epsilon=1/1000,
\quad
\rho=17/40.
\]
Then
\[
12\alpha-5\rho=31/8<399/100=4-10\epsilon,
\]
\[
\rho+2\alpha-1+\epsilon=213/500<9/20=1-\beta,
\]
\[
9/20<287/500=1-\rho-\epsilon.
\]
Also
\[
11/20>10/19.
\]
So a fixed-margin Maynard discrepancy cell exists strictly beyond Route135's BC wall.

## Factor-family and logarithmic ledger

Choose one canonical eligible ordered factorization for each selected squarefree `a`. Then the selected modulus sum injects into Maynard's already-present `(q_1,q_2)` L1 family. There is no `N^c`, `Q_i`, `A`, or `tau(a)` multiplicity loss.

The remaining costs are only polylogarithmic:
- normalization/restoration of `log b log f/log(mf)`;
- Mellin separation and tail truncation;
- ordinary dyadic boxes and, if desired, dyadic divisor-scale bins.

Maynard Proposition 5.3 permits an arbitrarily high fixed logarithmic saving. Taking that saving exponent larger than all bookkeeping powers yields, for every fixed `J`,
\[
\boxed{
\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a
\ll_J N(\log N)^{-J}.
}
\]
In particular the centered discrepancy is `o(N/log N)`.

The exact selected anatomy conclusion is only
\[
\boxed{
\mathcal S^{\rm red}_{\rm sel}
=
\mathcal P^{\rm red}_{\rm sel}
+O_J(N(\log N)^{-J}).
}
\]

## Reusable statement

**Pre-Poisson Maynard log-lift lemma.** Fix a central/macroscopic Route125 smooth box with `A=N^alpha`, `M=N^beta`, `F=N^(1-beta)` and `alpha>=1/2`. Restrict to squarefree reduced moduli `(a,N)=1` for which one canonical ordered factorization `a=q_1q_2` has exponent `rho` satisfying
\[
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min(2-\beta-2\alpha-\epsilon,\beta-\epsilon).
\]
Then Maynard Proposition 5.3, after exact smooth Mellin separation, gives arbitrary-log cancellation for the **centered product-progression discrepancy** uniformly for the fixed target `N`. Equivalently, in the relevant range the factorable discrepancy polygon is
\[
22\alpha+5\beta<14-15\epsilon,
\qquad
12\alpha-5\beta<4-15\epsilon.
\]
No polynomial factor-family restoration is required. The associated arithmetic principal term remains outside this lemma.

## What remains open

This audit does not provide:
1. a bound for the selected factorable principal term by itself;
2. coverage of prime/giant-prime/nonfactorable squarefree `a`;
3. a complete exterior Route125 smooth-box theorem;
4. permission to apply Route128/135 whole-box zero-mode cancellation to one anatomy sector.

Therefore Route138 is a valid **partial discrepancy mechanism**, but anatomy completion and signed principal-term recombination remain necessary.

**Goldbach remains OPEN.**
