# G349 RESULT — Route138 coefficient interface is valid after normalization and Mellin separation

Date: 2026-08-30
Durable child: `goldbach-g349-260830`
Logical session: `s_03d26e62ef29396ed972cd17`

## Verdict

**Positive coefficient lemma, with exact scope guardrails.** On every fixed-margin Route138 dyadic box for which Maynard Proposition 5.3 has a legal factorable reduced modulus window, the Route125 lifted coefficients can be put into Maynard's required form:

\[
\alpha_f=(f/F)^{it_f}
\quad\text{is the Siegel--Walfisz factor},
\qquad
\beta_m=\kappa(m)(m/M)^{it_m},
\quad \kappa=\mu*\mu,
\]

after one external logarithmic normalization and a smooth Mellin separation of the coupled weight. Uniformly for the truncated Mellin frequencies used below,

\[
|\alpha_f|\le 1,
\qquad
|\beta_m|\le \tau(m),
\]

and `alpha_f` satisfies Maynard's full Definition 1 Siegel--Walfisz condition, including the extra arbitrary coprimality parameter `d`.

Thus the specific coefficient assertion in Route138 is **not** the obstruction. The first remaining Route138 obstructions are arithmetic-anatomy completion and principal-term recombination, exactly as the parent route says.

Two corrections are mandatory:

1. the raw coefficient `log f` cannot be fed directly into Proposition 5.3, because for prime `f`, `log f` is not bounded by any fixed power of `tau(f)=2`; it must be normalized/separated first;
2. the theorem attaches only to the reduced anatomy `(a,N)=1` and only inside its fixed-margin length/factorization inequalities. It is not a theorem for all Route125 dyadic boxes or for nonprimitive residues.

Goldbach remains open.

## Starting box and normalization

Write the fixed Goldbach target as `N0` to distinguish it from Maynard's factor length notation. The lifted Route125 box is

\[
\mathcal S
=-\sum_{ab+mf=N_0}
\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\qquad \kappa=\mu*\mu,
\]

with `a~A`, `b~B`, `m~M`, `f~F`, `mf>1`, and the Route135 central/macroscopic support. In the Route138 reduced factorable anatomy,

\[
(a,N_0)=1,
\qquad a=q_1q_2,
\]

and therefore

\[
mf\equiv N_0\pmod a,
\qquad b=\frac{N_0-mf}{a}.
\]

Let `x=MF` be the product-share scale and `L=log x`. On every fixed central/macroscopic dyadic box, `log b`, `log f`, and `log(mf)` are all comparable to `L` up to fixed/polylogarithmic factors. Exactly

\[
\frac{\log b\log f}{\log(mf)}
=L\left(\frac{\log b}{L}\right)
\left(\frac{\log f}{L}\right)
\left(\frac{L}{\log(mf)}\right).
\]

Hence only one external factor `L` is needed; the remaining normalized logarithmic multiplier is bounded on the box.

After substituting `b=(N_0-mf)/a`, all smooth cutoffs and normalized log factors form a smooth function

\[
G_{N_0}(a/A,m/M,f/F)
\]

on a fixed compact subset of `(0,infinity)^3`. The central/macroscopic lower bound on both additive shares prevents a singular derivative when `N_0-mf` is differentiated. Derivatives in logarithmic coordinates cost at most fixed powers of `L`.

A three-variable Mellin/Fourier inversion in the logarithmic coordinates gives

\[
G_{N_0}(u,v,w)
=\frac1{(2\pi)^3}
\iiint \widehat G(t_a,t_m,t_f)
 u^{it_a}v^{it_m}w^{it_f}\,dt_a\,dt_m\,dt_f.
\]

For any desired power-saving tail, truncate at

\[
|t_a|,|t_m|,|t_f|\le x^\theta,
\]

where `theta>0` is fixed smaller than the minimum f-length exponent in the compact Maynard region. Smooth integration by parts makes the omitted tail `O(x^{-C})` for arbitrary fixed `C`; the crude total box cardinality is only polynomial, so this tail is negligible at `N0/log^A N0` scale. Inside the truncated cube, the Mellin transform has polylogarithmic `L1` mass after taking enough fixed derivatives. A finite simple-function approximation of this compact integral gives the requested finite separation if desired; the estimate is cleaner when written as the integral itself.

For each Mellin mode, the modulus factor `(a/A)^{it_a}` has modulus one and is harmless after Maynard's outer `L1` modulus estimate. The two product-variable coefficients are precisely

\[
\alpha_f=(f/F)^{it_f},
\qquad
\beta_m=\kappa(m)(m/M)^{it_m}.
\]

No `N0`-dependent arithmetic coefficient remains on either product variable.

## Siegel--Walfisz audit for the f-side

Maynard's Definition 1 requires, for every `d>=1`, `q>=1`, `(r,q)=1`, and every `A0>1`,

\[
\left|
\sum_{\substack{f\sim F\\f\equiv r\ (q)\\(f,d)=1}}\alpha_f
-\frac1{\phi(q)}
\sum_{\substack{f\sim F\\(f,dq)=1}}\alpha_f
\right|
\ll_{A_0}
\frac{F\tau(d)^{O(1)}}{(\log F)^{A_0}}.
\tag{1}
\]

The following elementary bounded-variation estimate is stronger than needed.

Let `g` be a complex function of bounded variation on `[F,2F]`, and define `g_f=g(f)`. Then for every `d,q,r` as above,

\[
\boxed{
\left|
\sum_{\substack{f\sim F\\f\equiv r\ (q)\\(f,d)=1}}g_f
-\frac1{\phi(q)}
\sum_{\substack{f\sim F\\(f,dq)=1}}g_f
\right|
\le
\tau(d)\bigl(\operatorname{Var}(g)+2\|g\|_\infty\bigr).
}
\tag{2}
\]

Proof: the second sum is the average over the reduced residue classes modulo `q`. Compare two reduced classes. Möbius inclusion for `(f,d)=1` leaves only divisors `e|d` with `(e,q)=1`; CRT turns each summand into one residue class modulo `eq`. Two shifted arithmetic progressions of the same step can be paired so that their connecting intervals are disjoint, giving a difference at most `Var(g)+2||g||_infinity`. Summing over `e|d` proves (2). No factor depending on `q` appears.

For

\[
g(t)=(t/F)^{it_f}
\]

we have `||g||_infinity=1` and `Var(g)<=|t_f| log 2`. On the Mellin truncation `|t_f|<=x^theta`, while `F=x^{gamma+o(1)}` with `gamma>=gamma_0>theta` uniformly on a fixed compact Maynard region. Therefore, for every fixed `A0`,

\[
\tau(d)(1+x^\theta)
\ll_{A_0}
\frac{F\tau(d)}{(\log F)^{A_0}},
\]

uniformly in the Mellin frequency. This proves Maynard's exact Definition 1, including its arbitrary `d` parameter.

If one prefers to keep a normalized factor `(log f/log F)` inside `alpha_f`, its derivative adds only `O(1)` to the variation and the same proof applies. Partial summation is therefore optional, not required.

### Endpoint / partial-summation audit

Maynard defines `f~F` as `F<f<=2F`. The argument above works for the sharp dyadic endpoints; endpoint jumps cost only the `2||g||_infinity` term in (2). If Route125's smooth cutoff is kept instead, its normalized derivative contributes only a polylogarithmic amount to total variation. If partial summation is used to remove a normalized logarithm, its two endpoint terms are again bounded-variation dyadic sequences and satisfy the same estimate. There is no hidden endpoint loss.

## kappa divisor-bound audit

Because Dirichlet convolution preserves multiplicativity,

\[
\kappa=\mu*\mu
\]

is multiplicative. At a prime power,

\[
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\qquad
\kappa(p^e)=0\quad(e\ge3).
\]

Hence

\[
|\kappa(m)|\le 2^{\omega(m)}\le\tau(m).
\tag{3}
\]

Multiplying by `(m/M)^{it_m}` does not change the modulus. Thus `beta_m` satisfies Maynard's pointwise divisor-bound hypothesis with exponent 1, uniformly in every Mellin mode.

A finite exact checker for `m<=1000` verified the local formula and `|kappa(m)|<=tau(m)` with zero failures. This is a consistency check; (3) is proved algebraically.

## Maynard primary-source map

Primary source independently checked:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, 15 June 2020.

Local primary TeX archive:

`literature/maynard_2006.08250_source.tar`

SHA-256:

`c7ad67993081a9901ae8c7a6c2d6641afab3b3e645bb1dbf2cdfcb73f0550af0`

Exact source locations:

- **Definition 1, printed p.8, equation (4.1):** the Siegel--Walfisz condition used in (1), uniform in every `d,q` and every primitive residue.
- **Proposition 5.3, printed p.9, “Type II estimate near x^(1/2)”**: for `|alpha_n|,|beta_m|<=tau(.)^A`, with `alpha_n` satisfying Definition 1, `Q1 Q2=x^(1/2+delta)`, `NM~x`,

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\qquad
x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1},
\tag{4}
\]

and then

\[
\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(r,q_1q_2)=1\\r\equiv b\ (q_1)}}
|\Delta(r;q_1q_2)|
\ll_A \frac{x}{(\log x)^A}.
\tag{5}
\]

The paper fixes one sufficiently small `epsilon` globally; printed p.7 notes that `epsilon=10^-100` would probably suffice. Thus every exponent inequality below requires a fixed positive margin, not equality at the boundary.

The printed Proposition 5.3 has an evident notation typo in the displayed divisor bound for `beta_m` (`tau(n)^A` appears where the variable is `m`); the proposition, surrounding propositions, and proof all use the standard divisor-bounded `beta_m` interpretation. Our stronger bound (3) is unaffected.

## Fixed-N audit

The Goldbach target remains fixed throughout. On the reduced anatomy `(a,N0)=1`, choose in Proposition 5.3

\[
b\equiv N_0\pmod{q_1},
\qquad
r\equiv N_0\pmod{q_1q_2}.
\]

Then `r≡b mod q1` automatically, and the two residue suprema in (5) make the estimate uniform in this adversarial fixed target. No averaging over `N0` is used.

This fails literally on `(a,N0)>1`, because Proposition 5.3 requires the residue `r` to be primitive modulo `q1q2`. Therefore G349 certifies only the reduced Route138 anatomy. It does not supply the nonreduced layers.

Likewise, Maynard controls the **centered discrepancy**

\[
1_{mf\equiv N_0\ (a)}-\frac{1_{(mf,a)=1}}{\phi(a)}.
\]

It does not prove that the principal term of the factorable anatomy is small. Route135's complete-box zero/principal cancellation may not be applied sectorwise. G349 makes no such deletion.

## Quantitative ledger

Write

\[
A=x^\alpha,
\quad Q_1=x^\rho,
\quad Q_2=x^{\alpha-\rho},
\quad F=x^\gamma,
\quad M=x^{1-\gamma}.
\]

Since `delta=alpha-1/2`, (4) becomes

\[
12\alpha-5\rho<4-10\varepsilon,
\tag{6}
\]

and

\[
\rho+2\alpha-1+\varepsilon<\gamma<1-\rho-\varepsilon.
\tag{7}
\]

Eliminating `rho` gives exactly

\[
\boxed{
22\alpha-5\gamma<9-15\varepsilon,
\qquad
12\alpha+5\gamma<9-15\varepsilon.
}
\tag{8}
\]

For Route138, `M=N0^beta`, `F=N0^(1-beta)` and `x=MF=N0^{1+o(1)}` on a macroscopic product-share box, so `gamma=1-beta+o(1)`. Fixed margins absorb the `o(1)`, and (8) becomes

\[
\boxed{
22\alpha+5\beta<14-15\varepsilon,
\qquad
12\alpha-5\beta<4-15\varepsilon.
}
\tag{9}
\]

At `alpha=1/2`,

\[
\boxed{
\frac25+3\varepsilon<\beta<\frac35-3\varepsilon.
}
\tag{10}
\]

Thus the epsilon-free shorthand `2/5<beta<3/5` is correct only as an open-limit description. In particular the Route138 overlap beyond the Route135 Bettin--Chandee wall is genuinely nonempty:

\[
10/19<\beta<3/5
\]

with a fixed positive margin chosen away from both endpoints.

### Logarithmic and outer-family costs

- raw logarithmic weight: one external factor `L` after normalization;
- Mellin transform `L1` mass: `L^{O(1)}` for each fixed smooth box;
- dyadic decomposition of `(a,b,m,f)`: at most `L^{O(1)}` boxes;
- selected factor scale `Q1`: at most another logarithmic number of choices if all scales are later summed;
- modulus pairs `(q1,q2)`: **no additional polynomial restoration**, because Proposition 5.3 already sums the complete `q1,q2` family in `L1`;
- Mellin tail: arbitrary fixed power `x^{-C}` after choosing enough integrations by parts, so even crude polynomial box cardinality is harmless.

Therefore, if the final desired error is `x/L^J`, invoke Proposition 5.3 with an exponent larger than `J` by the fixed total polylogarithmic bookkeeping constant. No exponent in (8)--(10) changes.

## Reusable statement

### Lemma G349.A — bounded-variation sequences are Maynard-SW

Let `g` be supported on one dyadic interval `(F,2F]`. For every `d,q>=1` and every `(r,q)=1`,

\[
\left|
\sum_{\substack{f\sim F\\f\equiv r(q)\\(f,d)=1}}g(f)
-\frac1{\phi(q)}\sum_{\substack{f\sim F\\(f,dq)=1}}g(f)
\right|
\le \tau(d)(\operatorname{Var}(g)+2\|g\|_\infty).
\]

Consequently any family with `Var(g)+||g||_infinity<=F^{1-delta0}` for a fixed `delta0>0` satisfies Maynard Definition 1 uniformly, with arbitrary logarithmic saving. In particular Mellin modes `(f/F)^{it}` do so uniformly for `|t|<=F^{1-delta0}`.

### Lemma G349.B — Route125 log-lift coefficient attachment

Fix a compact, fixed-margin Route138 reduced factorable dyadic region satisfying (8). After external normalization by one factor `log x`, the complete smooth/logarithmic Route125 box weight admits a truncated Mellin separation whose modes have

\[
\alpha_f=(f/F)^{it_f},
\qquad
\beta_m=(\mu*\mu)(m)(m/M)^{it_m},
\]

with `alpha` satisfying Maynard Definition 1 uniformly and `|beta_m|<=tau(m)`. Hence Maynard Proposition 5.3 applies mode-by-mode and, after integrating the Mellin transform and restoring all logarithmic families, gives its stated arbitrary-log estimate for the **centered discrepancy of the reduced factorable anatomy**.

It gives no estimate for the anatomy's principal term, the nonfactorable complement, or the nonreduced `(a,N0)>1` layers.

## Goldbach

**OPEN.** G349 validates the coefficient/Siegel--Walfisz interface needed by Route138; it does not complete the modulus anatomy or prove binary Goldbach.
