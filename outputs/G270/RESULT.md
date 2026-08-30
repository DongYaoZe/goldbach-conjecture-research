# G270 RESULT — explicit-formula / zero-density attack B

## Verdict

**Negative certificate, with one proved exact conductor lemma.**

For the Route118 post-BV survivor, the standard Dirichlet-character explicit-formula / zero-density architecture does **not** close the fixed-target problem.

There are two failures, either one already sufficient to stop the route:

1. treating the selector variable `q` as the character modulus leaves the exact Route121 `q=1` atom untreated on every selector-retained additive share;
2. after expanding `Lambda` and using the actual Möbius progression, the unit character modulus is not q but
   \[
   \boxed{a_0=d/(d,N)}.
   \]
   On the clean `q=1`, `(d,N)=1`, `d\asymp N^\theta` survivor with `theta>1/2`, the progression has only `N^{1-theta}` terms. Even an ideal GRH-scale characterwise bound of size `N^{1/2+o(1)}` is worse than this trivial short-progression bound. Thus zero-density exponent optimization cannot repair the geometry once one has reduced to independent characterwise estimates.

A new **signed cross-character/cross-d bilinear theorem**, a specially nonlocalizable signed `c_R(q)` cross-share theorem, or an average over N would be required. The first two are new hard fixed-target input; the third changes the theorem.

This is a no-go for the tested explicit-formula/zero-density method class, not an impossibility theorem for every conceivable explicit-formula identity.

## Averaging source

The available averages are:

- **Selector q:** after Route118 truncation,
  \[
  q=1\quad\text{or}\quad R<q\le Q_A,
  \qquad Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.
  \]
  This is not a usable average for the hard retained shares. Route121 proves coefficientwise that if `s_R(y)<=R`, no nonzero `q>1` correction can divide that share. Hence q=1 is isolated there.

- **Actual character family:** after the exact gcd reduction below, characters have modulus
  \[
  a_0=d/(d,N),
  \]
  and primitive conductor `f|a_0`. This is a genuine family as d varies with fixed N. Classical hybrid zero-density theorems average zero counts over this kind of primitive conductor family. However they do so with nonnegative counts. If the fixed-target phases and the outer `mu(d)` sign are discarded, the resulting good-character bound is too large on every fixed-power block above the square root.

- **Target N:** an average over N would create the missing orthogonality/mean-square resource for the residue phases or additive convolution. G270 forbids replacing the every-N target by such an averaged theorem.

**Conclusion:** a modulus/character average exists, but no audited zero-density average preserves the signed fixed-N structure needed past the square-root collar. There is no usable averaging source in the tested architecture that eliminates the need for a new fixed-target bilinear estimate.

## Fixed-N audit

Fix `q,d` in
\[
dk+qm=N.
\]
Put `g=(d,q)`. If `g\nmid N` there are no solutions. If `g|N`, write
\[
d=ga,\quad q=gq_0,\quad N=gN_0,\quad (a,q_0)=1.
\]
Then
\[
ak+q_0m=N_0.
\]
Let
\[
h=(N_0,a)=\frac{(N,d)}g.
\]
The congruence `q_0m\equiv N_0 (mod a)` forces `h|m`. Writing
\[
m=hn,\quad a=ha_0,\quad N_0=hN_1
\]
gives
\[
\boxed{a_0k+q_0n=N_1},
\qquad
(a_0,q_0)=(a_0,N_1)=1.
\]
Thus
\[
n\equiv N_1q_0^{-1}\pmod{a_0}
\]
is a reduced residue class and
\[
\boxed{a_0=\frac d{(d,N)}}.
\]
A character modulo `a_0` is induced from a primitive character of conductor
\[
\boxed{f\mid d/(d,N)}.
\]
At explicit-formula height `|t|<=T` the analytic conductor is of order `f(T+2)`.

The reduced n-length is
\[
\boxed{Y_{q,d}=\frac{N(d,q)}{q(N,d)}}
\]
and the number of terms in its residue class is
\[
\boxed{K_{q,d}=\frac{Y_{q,d}}{a_0}
      =\frac{N(d,q)}{qd}
      =\frac{N/q}{d/(d,q)}}.
\]

This reduction is fully compatible with fixed N; fixed N simply determines the reduced residue `N_1q_0^{-1}`. The fatal step is later: a nonnegative zero-density treatment loses the `chi(N_1q_0^{-1})` phase and/or the outer Möbius sign needed for fixed-target cancellation.

For `q=1`, `(d,N)=1` one has
\[
a_0=d,\qquad Y=N,\qquad K=N/d.
\]
Route118 leaves `d>N^{1/2}L^{-B}`. Hence for any fixed `theta` with `1/2<theta<1`, the survivor contains dyadic blocks
\[
d\asymp D=N^\theta,
\qquad K\asymp N^{1-\theta}<N^{1/2}.
\]
Primitive conductors can be as large as `f\asymp D`; the relevant analytic conductor range is therefore up to `D(T+2)`, not the subpower selector bound `Q_A`.

If one grants an ideal characterwise bound
\[
\sum_{n\le N}\mu(n)\chi(n)\ll N^\alpha L^C,
\]
then improving the trivial progression bound `K=N/D` by `L^{-C_1}` requires
\[
N^\alpha L^C\ll \frac ND L^{-C_1},
\]
that is
\[
\boxed{\alpha<1-\theta-(C+C_1)\frac{\log L}{\log N}}.
\]
For `theta>1/2`, this requires an exponent strictly below `1/2` by a power-scale margin. Therefore the natural GRH square-root exponent `alpha=1/2` is already the wrong size. A pointwise explicit formula cannot cross the fixed-power post-square-root region by merely improving zero-density constants.

## Quantitative ledger

Let
\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3).
\]

### Selector geometry

Route118 supplies
\[
Q_A=R\exp(C_A\log(2R)\log L)
=\exp(O_A((\log\log N)^4))=N^{o(1)},
\]
with relevant support
\[
q=1\quad\text{or}\quad
R<q\le Q_A,
\quad P^+(q)\le R,
\quad \operatorname{rad}(q)>R.
\]
The coefficient norms are
\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\]
The high-q tail is `O_A(NL^{-A})`.

### Post-BV survivor

With `X_q=N/q`, Route118 has already removed
\[
\frac d{(d,q)}\le \frac{X_q^{1/2}}{(\log X_q)^B}.
\]
The missing target is
\[
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k
=o(N/L).
\]

### Exact conductor/length ledger

For every surviving `(q,d)` with `(d,q)|N`:
\[
\boxed{a_0=d/(d,N)},
\qquad
\boxed{f\mid a_0},
\]
\[
\boxed{Y_{q,d}=N(d,q)/(q(N,d))},
\qquad
\boxed{K_{q,d}=N(d,q)/(qd)}.
\]
At height T the primitive analytic conductor is `asymp f(T+2)`.

The clean q=1 coprime block has
\[
D=N^\theta,\quad 1/2<\theta<1,
\qquad
Y=N,\quad K=N^{1-\theta},\quad f\le D,
\]
and primitive components with `f\asymp D` occur.

### Loss from termwise control

A q=1 dyadic block has about `D K\asymp N` pairs before the logarithmic weight. With `log k\asymp L` away from endpoint blocks, the absolute weighted scale is `asymp NL`, while the desired scale is `o(N/L)`: approximately two logarithmic powers of cancellation are needed.

A characterwise square-root bound `N^{1/2+o(1)}` does not supply even a first saving over the trivial `K=N^{1-theta}` when `theta>1/2`; it loses the power `N^{theta-1/2}`. Therefore taking absolute values after independent character estimates is quantitatively fatal.

A uniform pointwise estimate of the much stronger shape
\[
|S_q^{\rm surv}(N)|\ll \frac{N}{qL^C}
\]
with any fixed `C>1` would sum successfully through
`sum |c_R(q)|/q <<(log R)^2`, because `(log R)^2=L^{o(1)}`. But this hypothesis contains q=1 and is precisely the unproved fixed-target hard slice; it is not supplied by zero density.

### Zero-density scale

Jutila's primitive-family theorem below gives, for
\[
Q=N^\theta,\qquad T=N^\tau,\qquad \alpha=1-\eta,
\]
\[
N^*(1-\eta,T,Q)
\ll N^{(2+\varepsilon)\eta(2\theta+\tau)}.
\]
At
\[
\eta=C\frac{\log L}{\log N},
\]
this is only a polylogarithmic upper bound on the number of bad zeros, not a pointwise zero-free conclusion. More fundamentally, even a completely good family with an effective characterwise exponent `alpha>=1/2` cannot improve the `theta>1/2` short progression.

## Primary-source ledger

### 1. Jutila — exact theorem used

Matti Jutila, **“On Linnik's constant,”** *Mathematica Scandinavica* **41** (1977), 45–62, DOI `10.7146/math.scand.a-11701`.

Primary PDF, **Theorem 1, p.46**. It defines
\[
N(\alpha,T,q)=\sum_{\chi\pmod q}N(\alpha,T,\chi),
\qquad
N^*(\alpha,T,Q)=\sum_{q\le Q}\sum_{\chi\pmod q}^{*}N(\alpha,T,\chi),
\]
where `*` denotes primitive characters, and for
\[
\boxed{4/5\le\alpha\le1,\quad T\ge1}
\]
states
\[
\boxed{N(\alpha,T,q)\ll_\varepsilon(qT)^{(2+\varepsilon)(1-\alpha)}}
\]
and
\[
\boxed{N^*(\alpha,T,Q)\ll_\varepsilon(Q^2T)^{(2+\varepsilon)(1-\alpha)}}.
\]

**Uniformity/hypothesis audit:** the second estimate averages primitive characters over all moduli `q<=Q`; the first sums characters modulo one q. It is a zero-count theorem, not an estimate with the Route118 coefficients, not a signed average in `mu(d)`, and not an every-character zero-free statement. Nonprimitive characters from our orthogonality must first be reduced to primitive conductors `f|a_0`; the resulting conductor remains within the exact range above. `Q,T` may be chosen as functions of N within the stated range, but this does not turn the average zero count into fixed-N signed cancellation.

### 2. Huxley — broad hybrid-density benchmark used for the endpoint range

M. N. Huxley, **“An Imperfect Hybrid Zero-Density Theorem,”** *Journal of the London Mathematical Society* s2-13 (1976), 53–56, DOI `10.1112/jlms/s2-13.1.53`.

The primary publisher abstract (main theorem stated on the article's first page/abstract) gives for
\[
\boxed{Q,T\ge1,\quad \alpha\ge1/2}
\]
the number of zeros `beta+it` with `beta>=alpha`, `|t|<=T` of Dirichlet L-functions formed with **primitive** characters of moduli at most Q as
\[
\boxed{O((QT)^{40(1-\alpha)/9+\varepsilon})},
\]
and records the earlier competing estimate
\[
\boxed{O((Q^2T)^{12(1-\alpha)/5+\varepsilon})}.
\]

**Uniformity/hypothesis audit:** primitive characters, `Q,T>=1`, `alpha>=1/2`; again a nonnegative zero count with no Route118 coefficient or fixed-residue phase. Its deepest stated endpoint `alpha=1/2` is already insufficient for a q=1 block `D=N^theta`, `theta>1/2`, because a characterwise `N^{1/2}` scale exceeds the actual progression length `N/D`.

### Inspected but not used as an input

Corrigan–Zhao, *Zero density theorems for families of Dirichlet L-functions*, Bull. Aust. Math. Soc. 108 (2023), Theorem 1.1, was inspected as a possible sparse-modulus theorem. It was rejected before quantitative use: the selector q-family is not the actual character-modulus family after the gcd reduction, and its sparse/well-distributed modulus hypotheses were not established for the selector support. No conclusion above depends on that theorem.

## Reusable statement

### Lemma G270.1 — exact unit-conductor reduction

For fixed integers `N,q,d>=1` in `dk+qm=N`, put `g=(d,q)`. If `g\nmid N`, there is no solution. If `g|N`, then after removing all gcd forced by the residue class, the Möbius variable may be written `m=hn` so that
\[
a_0k+q_0n=N_1,
\qquad
(a_0,q_0)=(a_0,N_1)=1,
\]
with
\[
\boxed{a_0=d/(d,N)}.
\]
Hence multiplicative character orthogonality uses characters modulo `a_0`, induced from primitive conductor `f|a_0`, and the reduced summation length and number of progression terms are
\[
\boxed{Y_{q,d}=N(d,q)/(q(N,d))},
\qquad
\boxed{K_{q,d}=N(d,q)/(qd)}.
\]
This is an exact algebraic lemma.

### Proposition G270.2 — localization-stable explicit-formula / zero-density no-go

Consider any proposed proof of the Route118 survivor that:

1. is stable under an ordinary smooth q-localizer;
2. on the isolated q=1 slice expands the reduced Möbius progression by Dirichlet characters;
3. then controls characters individually, or by a nonnegative zero-density majorant whose good-character contribution has effective exponent `alpha>=1/2`, without a new signed cross-character/cross-d estimate.

Then this method cannot prove the required `o(N/log N)` bound for all fixed even N.

**Proof.** Route121 permits a smooth q-localizer that selects q=1 alone. In the q=1 subfamily `(d,N)=1`, `d\asymp D=N^theta` with any fixed `theta>1/2`, Lemma G270.1 gives character length `Y=N`, modulus `d`, and only `K=N/D=N^{1-theta}` progression terms. Any independent good-character estimate on scale `N^alpha`, `alpha>=1/2`, is no smaller than `N^{1/2}`, hence is larger than the trivial K by the power `N^{theta-1/2}`. Reverting to the trivial K and summing the dyadic d-block yields no logarithmic saving (with the `log k` weight the available majorant is of order `N log K`, versus target `o(N/L)`). A nonnegative zero-density count can reduce the number of bad characters but does not restore the discarded fixed-N character phases or outer Möbius signs; without an additional signed family estimate it cannot change this good-character length obstruction. Therefore the stated method class does not close the q=1 survivor. ∎

**Escape clauses:** this proposition does not rule out (i) a new signed bilinear/dispersion theorem exploiting the d/character family without triangle inequality, (ii) a theorem for the one fixed nonlocalizable signed `c_R` aggregate that genuinely couples different additive shares, or (iii) an average over N. None is supplied by the audited zero-density theorems.

## Goldbach

**OPEN.** No full proof or contradiction of the Goldbach conjecture is claimed.
