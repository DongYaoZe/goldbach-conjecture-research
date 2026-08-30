# G299 RESULT — Wright partially-fixed denominator audit on Route124

## Verdict

**Negative structural certificate, with one genuine but non-improving fixed-denominator representation and one sparse-cell positive observation.**

Route124 can legally be rewritten with a nontrivial Wright denominator factor `R_th=s>1` when `s` divides the extracted gcd `d=(a,y)`, but the required phase lift simultaneously changes `vartheta=-K` to `vartheta=-Ks`. After restoring Wright Theorem 2.1's explicit conductor and every `R`-dependent term, **all five theorem terms become worse** as `s` grows.

A different factorization `m=sr` of the primitive reciprocal denominator does improve Wright's estimate for one prescribed fixed-`s` cell. However, a fixed-power cell is already sparse, while covering a positive-density set of denominators requires `Omega(s)` distinct fixed-`R` applications; that family count dominates every Wright `R`-saving. Subpower factors change only `N^{o(1)}`.

Therefore the fixed-power Route124 deletion region is **not enlarged**:

\[
\boxed{11\alpha+2\gamma<6.}
\]

In particular, at `alpha=1/2` the Wright/BC endpoint remains `gamma<1/4`. Goldbach remains **OPEN**.

## Averaging source

For a smooth dyadic block

\[
S_{A,B,Y}(N)=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_AW_BW_Y,
\qquad AB\asymp N,
\]

put

\[
d=(a,y),\qquad a=dm,\qquad y=dn,\qquad K=N/d.
\]

On nonzero Möbius support, `a,y` are squarefree, so

\[
(d,m)=(d,n)=(m,n)=1,
\qquad mb+n=K.
\]

The exact quotient-isolating cutoff of Route124, followed by Poisson in the smooth `b` variable and reciprocity, creates the genuine averaging variable `h` and the nonzero phase

\[
\boxed{e(-Kh\bar n/m)}.
\]

No averaging over the adversarial target `N` is used.

## Fixed-N audit

Two exact facts control all attempted fixed-denominator rearrangements.

First,

\[
K=mb+n,\qquad (m,n)=1
\quad\Longrightarrow\quad
\boxed{(m,K)=1.}
\]

Hence no nontrivial divisor of the fixed quotient target `K=N/d` can divide the primitive reciprocal denominator `m`.

Second, for every `s|d`, `(n,sm)=1` and the inverse modulo `sm` reduces to the inverse modulo `m`. Consequently

\[
\boxed{
e(-Kh\bar n/m)=e(-(Ks)h\bar n/(sm)).
}
\]

Thus a gcd-derived fixed factor is legal only with

\[
R_{\rm th}=s,\qquad \vartheta=-Ks=-Ns/d.
\]

For `s=d` this becomes `R_th=d`, `vartheta=-N`. Fixed `N` is preserved, but the larger phase enters Wright's conductor factor and destroys the hoped-for gain.

The quotient selector itself cannot supply a factor: the exact quotient is

\[
(K-mb)/n=1.
\]

Allowing a quotient `>1` produces different equations `mb+un=K` and is not an exact representation of the fixed-target block.

Finally, the `d=1` layer is unavoidable and forces `R_th=1`. Therefore even a hypothetical improvement on every `d>1` layer cannot move the global Route124 fixed-power frontier unless the primitive `d=1` layer is separately controlled.

## Quantitative ledger

Write

\[
A=N^\alpha,\qquad Y=N^\gamma,\qquad d=N^\delta,
\qquad s=N^\rho,
\qquad 0\le\rho\le\delta.
\]

For the legal gcd-derived lift `s|d`, Wright's variables are

\[
A_{\rm th}\asymp A/d,\qquad
M_{\rm th}\asymp Y/d,\qquad
N_{\rm th}\asymp A/d,
\]

\[
R_{\rm th}=s,\qquad |\vartheta|=Ns/d.
\]

The coefficient `L^2` norms multiply to `(Y/d)^{1/2}N^{o(1)}`, while

\[
\frac{|\vartheta|A_{\rm th}}
{M_{\rm th}N_{\rm th}}
\asymp N^{1-\gamma+\rho}.
\]

After inserting **all** `R` factors in Wright Theorem 2.1, the five exponents are

\[
\boxed{E_1=rac14+rac78\alpha+rac34\gamma-rac{15}{8}\delta+rac12\rho,}
\]

\[
\boxed{E_2=rac14+rac98\alpha+rac12\gamma-rac{15}{8}\delta+rac58\rho,}
\]

\[
\boxed{E_3=rac14+rac45\alpha+rac{17}{20}\gamma-rac{19}{10}\delta+rac7{20}\rho,}
\]

\[
\boxed{E_4=rac14+\alpha+rac{11}{20}\gamma-rac95\delta+rac12\rho,}
\]

\[
\boxed{E_5=rac14+rac{11}{8}\alpha+rac14\gamma-rac{15}{8}\delta+rac12\rho.}
\]

Every `rho` coefficient is strictly positive. Thus the legal nontrivial fixed denominator is termwise inferior to `R_th=1`. The theorem's additional requirement `R_th << M_th^C` may also exclude large-`d` layers; it cannot rescue them.

At `delta=rho=0`, the fifth term gives

\[
E_5<1
\iff
\boxed{11\alpha+2\gamma<6},
\]

which is exactly Route124.

### Fixed divisor of the primitive denominator

If instead one restricts to a prescribed cell `m=sr`, then

\[
A_{\rm th}=A/d,\quad M_{\rm th}=Y/d,\quad
N_{\rm th}=A/(ds),\quad R_{\rm th}=s,\quad \vartheta=-K.
\]

The coefficient norm gains `s^{-1/2}`. Relative to the unrestricted `R=1` `d`-layer, the five exponent changes are

\[
\boxed{
(-3/8,-1/2,-1/2,-13/20,-7/8)\rho.
}
\]

So one fixed-`s` cell genuinely improves.

But each `s\asymp P` divides only `O(M/P+1)` denominator values in a length-`M` interval. Covering a positive proportion of the denominator family requires `Omega(P)` distinct fixed `s` values. Wright Theorem 2.1 fixes `R` and supplies no signed average over this family, so summing separate applications restores `+rho` and changes the exponents by

\[
\boxed{
(5/8,1/2,1/2,7/20,1/8)\rho,
}
\]

all positive. A single fixed-power cell is moreover already power-sparse in the original `(a,b)` count. Hence fixed-power denominator factors are either sparse or lose their gain after the full family count; subpower factors are `N^{o(1)}`-inert.

The outer gcd sum has only `tau(N)=N^{o(1)}` layers, and the divisor choices `s|d` add at most another `N^{o(1)}` factor. These do not alter the displayed fixed-power inequalities.

The Poisson zero mode is unchanged:

\[
|S^{h=0}_{A,B,Y;d}|\ll (Y/d)\log N,
\]

so the fixed-`R` experiment produces no new zero-mode issue or saving.

## Route126 atom guardrail

Trying to obtain `R_th` from `b` or from `(m,b)` does not evade the localization obstruction. Ordinary `b`-localization can isolate `b=2`; then `(m,b)` is only `1` or `2`, and the odd-`m` sublayer has `R_th=1` exactly. Thus any localization-stable theorem still contains the fixed-target `b=2` atom described in Route126.

No positive Cauchy/BDH shortcut was used here.

## Primary-source ledger

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, **Theorem 2.1, p.4** (source label `BCimprovement`; local primary TeX SHA256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`).

The theorem estimates

\[
\mathcal B(M,N,A;R)=
\sum_{a\in\mathcal A,m\in\mathcal M,n\in\mathcal N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta a\bar m/(nR)\right)
\]

with arbitrary dyadically supported complex coefficient sequences measured in `L^2`, primitive condition `(m,nR)=1`, `M<<N^2`, and polynomially bounded fixed factor `R<<M^C`. Its dependence on the nonzero integer phase `vartheta` is explicit through

\[
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}.
\]

The theorem averages the three trilinear variables, not the Goldbach target. Wright states immediately after it that `R=1` recovers Bettin–Chandee (7.2). These are exactly the hypotheses used above; no Siegel–Walfisz or residue-class averaging theorem is imported into this attachment.

## Reusable statement

**Lemma (Route124 partially-fixed-denominator no-go).**
Let a fixed-target Route124 dyadic block be reduced exactly by

\[
d=(a,y),\quad a=dm,\quad y=dn,\quad K=N/d,
\quad mb+n=K,\quad (m,n)=1.
\]

Then:

1. `(m,K)=1`, and the exact quotient selector equals `1`.
2. Any `s|d` can be inserted into Wright's denominator by the exact identity
   \[
   e(-Kh\bar n/m)=e(-(Ks)h\bar n/(sm)),
   \]
   but after restoring the phase conductor and all `R`-terms, each of Wright's five exponents increases by a positive multiple of `log_N s`.
3. Factoring `m=sr` improves a single prescribed fixed-`s` cell, but a fixed-power cell is sparse; positive-density coverage requires `Omega(s)` different fixed-`R` cells, and the resulting family count exceeds every fixed-`R` gain in Wright Theorem 2.1.
4. Consequently any useful fixed factor on the hard bulk is at most subpower and hence fixed-power-exponent inert. The unavoidable `d=1` layer has `R_th=1` exactly.

Therefore Wright's partially-fixed-modulus parameter alone cannot enlarge Route124 beyond

\[
\boxed{11\alpha+2\gamma<6}.
\]

## Exact checker

`outputs/G299/wright_R_ledger.py` checks the rational exponent ledger exactly and verifies the modular phase lift on finite squarefree-support solutions. The final run checked **28,890** exact phase identities and passed all assertions, including `(m,K)=1`.

## Goldbach

**OPEN.** This result is a structural no-go for one proposed extension of Route124, not a resolution of the remaining fixed-target two-sign core.
