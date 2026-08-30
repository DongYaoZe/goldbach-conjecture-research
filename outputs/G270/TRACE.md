# G270 TRACE — explicit-formula / zero-density attack B

Date: 2026-08-30
Role: adversarial independent child
Durable child: `goldbach-g270-260830`
Logical session: `s_890c477cb6147bbf2614c44e`

## 0. Scope and source discipline

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G270.md`, and the cited parent routes 111, 116, 117, 118, 120, 121, 122 independently. I did **not** read G269 RESULT/TRACE or use G269 as evidence.

The task is to test whether a Dirichlet-character explicit formula plus zero-density can control the fixed-even-target residual without either (i) pointwise GRH-strength information or (ii) averaging the target N. The target error scale is `o(N/log N)`.

Notation throughout:

\[
L=\log N,\qquad R=\exp((\log\log(3N))^3).
\]

Route118 gives
\[
\mathcal P_R(N)=\sum_{q<N}c_R(q)S_q(N),\qquad
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
with
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
\]
The exact support facts are
\[
c_R(q)=0\quad(2\le q\le R),
\]
and after the certified high-q truncation only
\[
q=1\quad\hbox{or}\quad R<q\le Q_A,
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}
\]
matters. Also
\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\]

Expanding `Lambda=mu*log` gives
\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
Route118 has already removed, by maximal all-residue Möbius BV, the actual-modulus Type-I range
\[
\frac d{(d,q)}\le \frac{(N/q)^{1/2}}{(\log(N/q))^B}.
\]
The remaining aggregate is the object to attack.

## 1. Attempt A — use the selector q as the Dirichlet-character modulus for the prime variable

One can rewrite
\[
S_q(N)=\sum_{p\equiv N\pmod q}\Lambda(p)\,\mu((N-p)/q).
\]
At first glance this suggests applying a prime-in-progressions explicit formula at modulus q. This does **not** map to the standard explicit formula for
\(\psi(x;q,a)\): the coefficient `mu((N-p)/q)` changes with p and is precisely the second oscillatory sign which Route118 is trying to preserve. Removing it by absolute values loses the hard cancellation.

More importantly, Route121 gives an exact same-share support obstruction. For a fixed additive share
\[
y=N-dk,
\]
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
\]
If `s_R(y)<=R`, then no nonzero q>1 correction coefficient can divide y. Hence on every selector-retained share the q-sum is literally the q=1 atom.

Therefore a standard q-family zero-density argument cannot be the missing cancellation on retained support. An ordinary smooth multiplicative localizer can select q=1 alone because the actual support has a gap `2<=q<=R`. Any estimate stable under such q-localization inherits the q=1 problem.

This is the first exact obstruction for the selector-q explicit-formula route. The surviving q>R family is not a same-share character family available to average the retained q=1 atom.

## 2. Attempt B — expand Lambda and derive the **actual** character modulus

The correct place a multiplicative character can enter is the Möbius progression arising from
\[
dk+qm=N.
\]
Fix q,d. Put
\[
g=(d,q).
\]
If `g` does not divide N there are no solutions. Assume `g|N` and write
\[
d=ga,\qquad q=gq_0,\qquad N=gN_0,
\qquad (a,q_0)=1.
\]
Then
\[
ak+q_0m=N_0,
\]
so
\[
q_0m\equiv N_0\pmod a.
\]
Let
\[
h=(N_0,a).
\]
Because q0 is a unit mod a, every solution has `(m,a)=h`, hence `h|m`. Write
\[
m=hn,\qquad a=ha_0,\qquad N_0=hN_1.
\]
After division by h,
\[
\boxed{a_0k+q_0n=N_1},
\qquad
(a_0,q_0)=1,\quad (a_0,N_1)=1.
\]
Thus n lies in the reduced residue class
\[
n\equiv N_1q_0^{-1}\pmod{a_0}.
\]
Now
\[
h=(N/g,d/g)=\frac{(N,d)}g,
\]
so the unit character modulus is exactly
\[
\boxed{a_0=\frac d{(d,N)}}.
\]
This is independent of selector q.

A character modulo a0 is induced from a primitive character of conductor
\[
\boxed{f\mid a_0=\frac d{(d,N)}}.
\]
If a Perron/explicit-formula contour is truncated at height T, the corresponding analytic conductor is of size
\[
\boxed{f(T+2)}
\]
(up to the conventional absolute constants in the analytic-conductor normalization).

The n-variable length is
\[
Y_{q,d}=\frac{N/q}{h}
=\boxed{\frac{N(d,q)}{q(N,d)}}.
\]
The number of terms in its one residue class is
\[
\frac{Y_{q,d}}{a_0}
=\boxed{\frac{N(d,q)}{qd}}
=\frac{N/q}{d/(d,q)}.
\]
This reproduces exactly the Route118 actual-modulus geometry after the gcd reduction.

### Möbius Dirichlet series

For a nonzero Möbius term, h is squarefree and `(h,n)=1`; then
\[
\mu(hn)=\mu(h)\mu(n).
\]
For a character chi mod a0, in `Re s>1`,
\[
\sum_{(n,h)=1}\frac{\mu(n)\chi(n)}{n^s}
=\frac1{L(s,\chi)}
\prod_{p\mid h}(1-\chi(p)p^{-s})^{-1}.
\]
So this is an inverse-L-function problem. Nontrivial zeros of `L(s,chi)` are poles of the generating Dirichlet series; a zero-counting theorem alone does not bound the residues (`1/L'(rho,chi)` in the simple-zero model). A usable contour argument must additionally control `1/L` away from and around zeros. I do not rely on this extra difficulty for the main no-go below; the length/conductor obstruction already kills the characterwise route even if one grants it an ideal zero-free output.

## 3. Clean q=1 diagnostic slice

For q=1, `g=1`. On the subfamily `(d,N)=1`,
\[
a_0=d,\qquad f\mid d,\qquad Y=N,
\]
and the progression contains
\[
K=N/d
\]
terms. The Route118 q=1 survivor contains
\[
d>N^{1/2}L^{-B}.
\]
In particular it contains any fixed-power dyadic block
\[
d\asymp D=N^\theta,\qquad 1/2<\theta<1,
\]
with `(d,N)=1`, for which
\[
K\asymp N/D=N^{1-\theta}<N^{1/2}.
\]
Primitive conductors as large as `f\asymp D` occur in the character decomposition. Thus, at height `|t|<=T`, the family contains analytic conductors of order `D(T+2)`, with `D` extending from the square-root collar to fixed powers arbitrarily close to N.

This is the correct conductor range for the diagnostic; the subpower selector bound `q<=Q_A` is **not** the relevant conductor bound after Lambda is expanded.

## 4. Pointwise explicit-formula ledger — even square-root character control is insufficient above the square root

Suppose, favorably, that an explicit-formula argument for every character in the q=1 coprime block yielded an unweighted twisted-Möbius bound of the schematic form
\[
\sum_{n\le N}\mu(n)\chi(n)\ll N^\alpha L^C.
\]
After character orthogonality and triangle inequality this gives at best `N^alpha L^C` for one residue class. The trivial progression bound is K=N/D.

To improve the trivial K by even `L^{-C_1}`, one needs
\[
N^\alpha L^C\ll \frac{N}{D}L^{-C_1},
\]
i.e.
\[
\boxed{\alpha<1-\theta-(C+C_1)\frac{\log L}{\log N}}.
\]
For every fixed-power post-square-root block `theta>1/2`, this requires `alpha<1/2-o(1)`.

Hence an ideal GRH-scale characterwise exponent `alpha=1/2` does not improve the short progression for any `theta>1/2`; it is already larger than the trivial K by the power `N^{theta-1/2}`. At the exact square-root scale it gives no logarithmic saving, while the weighted target needs logarithmic saving after the outer d sum.

This is stronger than “GRH would be needed”: **character-by-character GRH-scale cancellation is still the wrong shape beyond the square-root collar.** A successful method must retain cancellation across characters/moduli and/or the outer Möbius sign, rather than bound each residue-class sum separately.

The logarithmic weight does not rescue the argument. In a dyadic q=1 block `d~D`, `k\ll K=N/D`, so the raw weighted size is
\[
D\,K\,\log K\asymp N\log K.
\]
The required final scale is `o(N/L)`, so for blocks with `log K\asymp L` one needs roughly two powers of logarithmic cancellation relative to termwise magnitude. Taking absolute values over d after a merely pointwise character estimate forfeits that required cancellation.

## 5. Primary zero-density theorem check

### Jutila 1977, Theorem 1, p.46

Primary source: Matti Jutila, *On Linnik's constant*, Mathematica Scandinavica 41 (1977), 45–62, DOI `10.7146/math.scand.a-11701`.

Jutila defines
\[
N(\alpha,T,q)=\sum_{\chi\pmod q}N(\alpha,T,\chi)
\]
and the primitive-family count
\[
N^*(\alpha,T,Q)=\sum_{q\le Q}\sum_{\chi\pmod q}^{*}N(\alpha,T,\chi).
\]
For
\[
\boxed{4/5\le\alpha\le1,\qquad T\ge1}
\]
Theorem 1 gives, for every epsilon>0,
\[
\boxed{N(\alpha,T,q)\ll_\varepsilon(qT)^{(2+\varepsilon)(1-\alpha)}}
\]
and
\[
\boxed{N^*(\alpha,T,Q)\ll_\varepsilon(Q^2T)^{(2+\varepsilon)(1-\alpha)}}.
\]
(The theorem is a zero-count average over characters/conductors, not a fixed-character pointwise zero-free theorem.)

For a dyadic conductor ceiling `Q=N^theta` and height `T=N^tau`, write `alpha=1-eta`. The primitive-family bound becomes
\[
N^*(1-\eta,T,Q)
\ll N^{(2+\varepsilon)\eta(2\theta+\tau)}.
\]
At the logarithmic zero-free displacement needed for only log savings,
\[
\eta=C\frac{\log L}{\log N},
\]
this permits
\[
L^{(2+\varepsilon)C(2\theta+\tau)+o(1)}
\]
bad zeros. Thus the theorem does not even assert that the bad set is empty; it is intrinsically an averaging input.

More decisively, even the **good-character** contour model with exponent `alpha>=4/5` cannot improve a post-square-root progression: for `theta>1/2`, the necessary condition is `alpha<1-theta<1/2`.

### Huxley 1976 main hybrid density bound

Primary source: M. N. Huxley, *An Imperfect Hybrid Zero-Density Theorem*, Journal of the London Mathematical Society s2-13 (1976), 53–56, DOI `10.1112/jlms/s2-13.1.53`.

The publisher's primary-source abstract states the main range
\[
\boxed{Q,T\ge1,\qquad \alpha\ge1/2}
\]
for primitive Dirichlet characters modulo at most Q, with zero count
\[
\boxed{O((QT)^{40(1-\alpha)/9+\varepsilon})},
\]
and records the earlier competing estimate
\[
\boxed{O((Q^2T)^{12(1-\alpha)/5+\varepsilon})}.
\]
Even granting a best-case characterwise output at the deepest endpoint `alpha=1/2`, the q=1 block with `theta>1/2` has only `K=N^{1-theta}<N^{1/2}` terms per progression. Thus an `N^{1/2}` character bound does not beat the trivial progression bound. The problem is geometric before the numerical density exponent is optimized.

## 6. What averaging source actually exists?

There are three candidate averages:

1. **Selector q.** This is subpower and has an exact support gap. On selector-retained shares q>R is absent coefficientwise, so it does not average the q=1 atom.

2. **Actual moduli / characters a0=d/(d,N), f|a0.** This is a genuine family even with N fixed. However standard zero-density estimates count zeros with nonnegative weights. Once the phases `bar(chi)(N_1q_0^{-1})` and the outer `mu(d)` are discarded, the method becomes a first-moment/triangle treatment of residue classes. The pointwise length test above shows that its good-character bound cannot improve the large-modulus short progression when `a0` exceeds the square-root scale. To exploit this family one needs a new signed bilinear/dispersion theorem preserving cross-character or cross-d cancellation; zero density by itself is not that theorem.

3. **Target N.** Averaging N would make the residue phases or additive convolution accessible to Parseval/BDH/circle-method mean squares. That is a legitimate route for almost-all or averaged Goldbach statements, but it violates the every-fixed-N requirement of G270.

Therefore fixed N is not fatal to writing character orthogonality; it is fatal to converting the available nonnegative density average into the required signed fixed-target bilinear cancellation.

## 7. Cauchy / absolute-value audit

No claim below uses termwise absolute values as if harmless.

- Route118's selector coefficient norm allows a uniform estimate
  \[
  |S_q^{\rm surv}(N)|\ll \frac{N}{qL^C}
  \]
  with any fixed `C>1` to imply the target after summing `|c_R(q)|`, because `(log R)^2=L^{o(1)}`. But this uniform statement includes q=1 and is exactly the overstrong fixed-target hard slice.

- In a q=1 dyadic block `d~D`, absolute summation after only trivial inner control gives `~N log K`, whereas the target is `o(N/L)`: a deficit of about `L^2` when `log K~L`.

- Replacing the inner progression by an ideal pointwise square-root character bound does not help for `D>N^{1/2}` because `sqrt(N)>N/D`. Thus the loss is not merely a missing logarithm; it is a power `N^{theta-1/2}` on a block `D=N^theta`.

Consequently any successful use of the d/character family must keep a signed average rather than pass to independent characterwise estimates.

## 8. Sparse-family theorem check (rejected before use)

I also inspected Corrigan–Zhao, *Zero density theorems for families of Dirichlet L-functions* (Bull. Aust. Math. Soc. 108 (2023), 224–235), Theorem 1.1. It treats primitive characters over a prescribed sparse, well-distributed set of moduli. I did not import its numerical bound into the proof because the candidate selector-q family is not the actual character-modulus family after the gcd reduction, while the actual moduli are `d/(d,N)`. Moreover no required sparse-set well-distribution hypothesis for the selector support was established. This branch was rejected as a theorem-interface mismatch, not used as evidence for the final bound.

## 9. Frozen mathematical conclusion before RESULT

Strongest safe conclusion:

- **Proved conductor lemma:** for `dk+qm=N`, after complete gcd reduction the unit residue modulus is `d/(d,N)`, primitive conductor divides it, and the reduced Möbius length is `N(d,q)/(q(d,N))`.
- **Negative certificate for standard explicit-formula/zero-density architectures:** selector-q density cannot touch the retained q=1 atom; actual-modulus characterwise density/zero-free control cannot improve the fixed-power post-square-root q=1 progression because one would need an effective exponent below `1-theta<1/2`. Even a GRH-scale `1/2` pointwise bound is the wrong size there.
- To escape, one needs either (a) a new signed cross-character/cross-d bilinear theorem that is not obtained by nonnegative zero-density plus triangle inequality, (b) a specially nonlocalizable signed `c_R` cross-q theorem coupling different additive shares, or (c) an average over N. Options (a) and (b) are precisely new hard fixed-target input; (c) changes the theorem being proved.
- This is a no-go for the tested method class, **not** an impossibility theorem for every conceivable explicit-formula identity.
- Goldbach remains OPEN.

## 10. Finite algebra sanity check

Before freezing RESULT I ran a finite check of the gcd/conductor reduction. The first naive checker nested both k and m and hit the Local Shell timeout; no mathematical conclusion was drawn from that failed run. I replaced it by an equivalent enumeration solving m from `N-dk`.

The optimized check covered 133,760 triples `(N,q,d)` with `20<=N<180`, `1<=q<20`, `1<=d<45`, and 227,309 actual positive solutions. It verified for every solution:

- `g=(d,q)` divides N;
- `h=(N/g,d/g)` divides m;
- after `m=hn`, the reduced equation `a_0 k+q_0 n=N_1` holds;
- `(a_0,q_0)=(a_0,N_1)=1`;
- `a_0=d/(d,N)` exactly.

This is only a sanity check; Lemma G270.1 is proved algebraically above and does not depend on finite computation.

## 11. Freeze record

`RESULT.md` was made read-only before durable completion.

SHA-256 of frozen `outputs/G270/RESULT.md`:

`afe9e1a7dffd9dcde822e480815146acbf0a2baabfa4cc5c15ee862e2ca4608b`

Write-scope audit: the G270-owned directory contains exactly `TRACE.md` and `RESULT.md`. The shared repository is independently dirty from parent/concurrent research activity; no G270 command wrote outside `outputs/G270` (the LWS session binding/completion operations occur in the separate LWS repository/state, as required by the task).
