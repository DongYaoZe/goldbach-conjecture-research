# G279 RESULT — Coordinate change: multilinear/determinant reparameterization

## Verdict

**Positive partial-region lemma + sharp theorem boundary.**

For the post-Route111 fixed-target affine two-Möbius residual, an exact quotient-isolating Poisson transform does create a genuine trilinear Kloosterman-fraction family **before Cauchy**. Combining it with the current Bettin–Chandee intermediate bound (equivalently Wright Theorem 2.1 with `R=1`) removes a nonempty endpoint region of the hard slice:

\[
\boxed{
A=N^\alpha,\quad Y=N^\gamma,\quad \alpha\ge\tfrac12,
\qquad 11\alpha+2\gamma<6
}
\]

with any fixed margin from the boundary. At the square-root edge this is

\[
A\asymp N^{1/2},\qquad Y\le N^{1/4-\delta}.
\]

This does **not** cover the macroscopic-reflected core. On the boundary `11 alpha+2 gamma=6`, the binding published-theorem term is `N^{1+o(1)}`, so the attachment no longer proves `o(N/log N)`.

## Averaging source

Start from a smooth dyadic block of Route111,

\[
S_{A,B,Y}(N)=
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
W_A(a)W_B(b)W_Y(y),
\qquad AB\asymp N.
\]

Let `d=(a,y)`, write `a=dm`, `y=dn`, `K=N/d`; on nonzero Möbius support `(m,n)=1` and the equation is

\[
mb+n=K.
\]

Fix a smooth `Phi` supported in `(1/2,3/2)`, `Phi(1)=1`, and put

\[
F_{m,n}(t)=W_B(t/B)\log t\,\Phi((K-mt)/n).
\]

Because `(K-mt)/n` is an integer on `mt congruent K (mod n)`, `Phi` forces that integer to be exactly `1`. Hence the progression representation is **exact**, not a congruence relaxation.

Poisson modulo `n` gives an `h`-sum. After `u=(K-mt)/n` and reciprocity,

\[
\frac{\bar m}{n}-\frac1{mn}
\equiv-\frac{\bar n}{m}\pmod1,
\]

the nonzero phase is

\[
\boxed{e(-K h\bar n/m)}.
\]

Thus the new averaging variable is

\[
\boxed{h,\qquad |h|\lesssim H\asymp A/d.}
\]

This average is created while the two Möbius signs are still present.

## Fixed-N audit

Fixed `N` is preserved throughout. After the gcd split the theorem phase parameter is

\[
\vartheta=-K=-N/d\ne0,
\]

and Bettin–Chandee/Wright is uniform in a fixed nonzero phase parameter; no target average is invoked.

The quotient selector is essential. Merely replacing `mb+n=K` by the congruence `mb congruent K (mod n)` would introduce spurious equations `mb+k n=K` and would not be a legal fixed-target reduction.

The coordinate change does not solve the rest of the hard slice. If one fills back the already-controlled small-`a` range and compresses the product, the `q=1` face becomes exactly

\[
\sum_{dk+y=N}\mu(d)\mu(y)\log k
=\sum_{x+y=N}\Lambda(x)\mu(y),
\]

so the macroscopic remainder collapses back to a fixed-target prime–Möbius / selector `q=1` correlation rather than acquiring a new family parameter.

## Quantitative ledger

Route111 forces, up to logarithms,

\[
A=N^\alpha,\qquad \alpha\ge\tfrac12,
\qquad Y=N^\gamma,
\qquad AB\asymp N.
\]

For each `d|N`, the exact Poisson family maps to the theorem with

\[
A_{\rm th}\asymp A/d \quad(h),\qquad
M_{\rm th}\asymp Y/d \quad(n),\qquad
N_{\rm th}\asymp A/d \quad(m),
\]

`R=1`, `theta=-N/d`. The Poisson `1/n` and Fourier Jacobian `n/m` give a `1/m` coefficient. Hence the three `L^2` norms multiply to

\[
(Y/d)^{1/2}(d/A)^{1/2}(A/d)^{1/2}
=(Y/d)^{1/2}
\]

(up to `log^O(1) N` smooth-separation losses), while

\[
\frac{|\vartheta|A_{\rm th}}
{M_{\rm th}N_{\rm th}}
\asymp \frac NY.
\]

The theorem hypothesis `M_th << N_th^2` is `Yd << A^2`; it is automatic in the positive region because `d<=Y<A`.

For the worst case `d=1`, the five theorem terms have exponents

\[
E_1=\frac14+\frac78\alpha+\frac34\gamma,
\quad
E_2=\frac14+\frac98\alpha+\frac12\gamma,
\]
\[
E_3=\frac14+\frac45\alpha+\frac{17}{20}\gamma,
\quad
E_4=\frac14+\alpha+\frac{11}{20}\gamma,
\]
\[
\boxed{E_5=\frac14+\frac{11}{8}\alpha+\frac14\gamma.}
\]

On `alpha>=1/2`, `E5` is binding in the successful polygon. Therefore

\[
E_i<1\;(1\le i\le5)
\quad\text{whenever}\quad
\boxed{11\alpha+2\gamma<6}.
\]

More quantitatively, if

\[
11\alpha+2\gamma\le6-\delta,
\]

then the binding term is at most `N^{1-delta/8+epsilon}`; the polylogarithmic number of boxes remains `o(N/log N)` after choosing `epsilon<delta/16`.

Equivalent dominant scale bound:

\[
S^{h\ne0}_{A,B,Y}(N)
\ll_{\varepsilon}
N^{\varepsilon}(\log N)^C
N^{1/4}A^{11/8}Y^{1/4}.
\]

The Poisson zero mode is much smaller here:

\[
|S^{h=0}_{A,B,Y;d}|
\ll (Y/d)\log N,
\]

and after `d|N` aggregation it is `Y N^{o(1)}log N=o(N/log N)` throughout the positive polygon.

At `alpha=1/2`, the threshold is `gamma<1/4`; at `gamma=0`, it is `alpha<6/11`. On the line `11 alpha+2 gamma=6`, `E5=1`, so the cited theorem is a genuine near-miss rather than a closure mechanism.

## Primary-source ledger

### Bettin–Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Primary source independently inspected from the local archived TeX and arXiv PDF.

- **Theorem 1, p.2:** arbitrary coefficients on dyadic `a,m,n`, coprimality `(m,n)=1`, fixed `theta != 0`; trilinear Kloosterman-fraction bound.
- **Remark 1:** permits a controlled smooth phase perturbation / partial summation.
- The proof contains the stronger asymmetric intermediate estimate later cited as equation **(7.2)**. That intermediate form is the one used for the exponent ledger above.
- Coefficients may depend on the external fixed target through their values/support; the theorem only requires the stated support/norm hypotheses. No target averaging occurs.

### Wright 2026 current cross-check

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177v2 (7 Aug 2026), **Theorem 2.1, p.4**.

It treats

\[
\sum_{a\sim A,m\sim M,n\sim N\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e(\vartheta a\bar m/(nR))
\]

for arbitrary coefficients, with `M << N^2` and polynomially bounded `R`, and gives the five-term asymmetric bound used above. The paper explicitly states: **for `R=1`, this is Bettin–Chandee (7.2)**.

G279 has `R=1`, so this task does **not** claim any extra saving from Wright's new partially-fixed-modulus parameter. The 2026 source is used to current-audit and pin down the exact BC asymmetric theorem form.

No primitive-residue issue arises: the trilinear theorem sums over `(m,n)=1`, exactly the condition obtained after the gcd extraction. The fixed phase `theta=-N/d` is allowed to vary with `N`; the theorem statement is quantitative in `|theta|` through the displayed conductor factor.

## Reusable statement

**Lemma (fixed-target quotient-isolating BC endpoint region).**
Let `N` be fixed even. Let `S_{A,B,Y}(N)` be any smooth dyadic block of

\[
\sum_{ab+y=N}\mu(a)\mu(y)(\log b)
\]

with `AB asy N`, `A=N^alpha`, `Y=N^gamma`, and `alpha>=1/2+o(1)`. For every fixed `delta>0`, uniformly on compact smooth boxes satisfying

\[
11\alpha+2\gamma\le6-\delta,
\]

the quotient-isolating Poisson transform above, followed by Bettin–Chandee (7.2) / Wright Theorem 2.1 at `R=1`, gives

\[
S_{A,B,Y}(N)=O_{\delta}(N^{1-\eta(\delta)})
\]

for some `eta(delta)>0` (one may take any `eta<delta/8` after the standard `N^epsilon log^O(1)N` losses). Consequently any polylogarithmic union of such boxes is `o(N/log N)`.

The method creates the `h`-average at fixed `N`; no Cauchy loss precedes it. The same cited theorem gives no `o(N/log N)` on the boundary `11 alpha+2 gamma=6`, where its fifth term is `N^{1+o(1)}`.

This is a **partial-region theorem interface**, not a proof of the remaining affine two-Möbius correlation.

## Goldbach

**OPEN.** G279 removes only a narrow post-BV small-reflected endpoint sector. The macroscopic fixed-target two-Möbius / `q=1` selector core remains unresolved.
