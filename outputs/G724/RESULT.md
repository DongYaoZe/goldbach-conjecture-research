# G724 RESULT — anisotropic ternary primes: simultaneous slope averaging removes the polynomial-coefficient loss for tensorized weights

Date: 2026-08-31
Durable child: `goldbach-g724-260831`
Status: **NEW POSITIVE AVERAGED/TENSORIZED STAGE-B THEOREM + SCALED-MAJOR LEMMA; exact physical non-tensor packet remains OPEN. Goldbach OPEN.**

## Verdict

G724 does **not** prove the full physical U1 Stage-B theorem. It does identify and prove a substantially stronger architecture than the frozen-coefficient approaches audited in G704/G707.

On the hostile-certified Stage-B packet

\[
\boxed{A p_1-Bp_2=c n},
\qquad
p_1,p_2\asymp G,\quad n\asymp P,
\]

with

\[
D:=P/G,\qquad A,B\asymp D,\qquad
P^{1/3}<D<P^{3/7},\qquad 0<|c|=O(1),
\]

G724 proves:

1. **Scaled major arcs collapse to ordinary global major arcs.** If both scaled frequencies `A alpha` and `B alpha` lie on polylogarithmic small-denominator G-scale major arcs, then `alpha` itself lies on one global major arc of polylogarithmic denominator. The polynomial slope sizes do not create a new major-arc obstruction.

2. **Simultaneously averaging the two slope families removes the anisotropic `D` loss.** For a tensorized physical coefficient, keep both `(A,p_1)` and `(B,p_2)` families inside the circle integral before positivity. Exact product rigidity gives
   \[
   \left\|\sum_{A,p}z_{A,p}e(Ap\alpha)\right\|_2^2
   =\sum_{A,p}|z_{A,p}|^2.
   \]
   Since `DG=P`, the two slope-prime L2 norms together cost only `P`, while the aggregate main over `D^2` slope pairs has natural scale
   \[
   D^2G^2=P^2.
   \]
   A standard arbitrary-log minor-arc saving on the long prime therefore gives
   \[
   \boxed{
   \mathcal E_{minor}^{tensor}
   \ll P^2(\log P)^{-M+O(1)}
   }
   \]
   for every fixed `M`.

3. The same proof works for a polylogarithmic **projective tensor decomposition** of the joint weight. Thus a low-projective-rank theorem for the actual physical coefficient would close Stage B with the required relative `L^{-delta}` error.

The reason this does not yet close the real packet is exact and narrow. The inherited coefficient has the form

\[
W_{12}(n)
=c_{h_1}\overline{c_{h_2}}\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
 \overline{w_n(h_2,r_2,p_2)}.
\]

For each **fixed** `n` this is rank one across the two sides, but the Gram vector itself varies with `n`. Freezing `n` removes the independent long-prime exponential sum that supplies the minor-arc saving. No hostile-certified result currently gives a polylogarithmic projective decomposition in `n`, and G724 does not manufacture one.

Therefore the former vague target “a polynomial-coefficient ternary-prime theorem” is sharpened to:

\[
\boxed{
\text{prove a low-projective-rank decomposition of the exact }w_n
\text{ or a vector-valued joint minor-arc theorem.}
}
\]

U1 Stage B, U1 equality, and Goldbach remain **OPEN**.

---

## 1. Certified starting geometry

Route342 hostile-certifies the exact arithmetic centering. G724 attacks only

\[
\mathcal R_{SS}^{E}
=\sum_\omega W_\omega
\bigl(\mathcal I_\omega-
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}\bigr),
\]

not the already-separated arithmetic main.

Route360 hostile-certifies

\[
P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]

\[
G=N^{3/2-2\beta},\qquad D=P/G,
\]

and the exact anisotropic equation above. Writing

\[
G=P^\theta,
\]

one has

\[
\boxed{\frac47<\theta<\frac23},
\qquad
\boxed{\frac13<1-\theta<\frac37}.
\]

Thus

\[
\boxed{D^2/P=P^{1-2\theta}\le P^{-1/7+o(1)}}.
\tag{724.1}
\]

The exact physical prime-pair solution parameter remains

\[
T=G^2/P<G^{1/2},
\]

so the fixed-coefficient circle-Cauchy route stays power-critical exactly as G707 found.

---

## 2. New scaled-major intersection lemma

Fix a polylogarithmic parameter

\[
\mathcal Q=(\log P)^C.
\]

Say `alpha` is A-major if for some `(a,q)=1`, `q<=mathcal Q`,

\[
\left|A\alpha-\frac aq\right|
\le\frac{\mathcal Q}{G}.
\tag{724.2}
\]

In the original alpha coordinate this is an interval of width

\[
\asymp\frac{\mathcal Q}{AG}
\asymp\frac{\mathcal Q}{P}
\]

around `a/(Aq)`.

Suppose alpha is simultaneously A-major and B-major, with rational centers

\[
\frac{a_1}{Aq_1},\qquad
\frac{a_2}{Bq_2}.
\]

If the centers differ, their rational separation is at least

\[
\frac1{ABq_1q_2}
\gg\frac1{D^2\mathcal Q^2}.
\]

But simultaneous membership gives separation at most

\[
2\mathcal Q/P.
\]

By (724.1),

\[
D^2\mathcal Q^3/P\to0,
\]

so the two centers must be equal for sufficiently large P.

Use `(A,B)=1`. Write `g=(A,a_1)`, `A=gA'`, `a_1=ga_1'`. Equality of the centers gives

\[
a_1'Bq_2=a_2A'q_1.
\]

Since `(A',a_1'B)=1`, one has `A'|q_2`. Hence the reduced denominator of the common rational is

\[
A'q_1\le q_1q_2\le\mathcal Q^2.
\]

Therefore

\[
\boxed{
\mathfrak M_A\cap\mathfrak M_B
\subseteq\mathfrak M_{global}(\mathcal Q^2).
}
\tag{724.3}
\]

This is an exact structural statement independent of any prime theorem.

### Consequence for major arcs

If

\[
\alpha=a/q+\beta,\qquad q\le\mathcal Q^2,
\]

then multiplying by A or B only reduces the rational denominator to a divisor of q, and

\[
A\beta,B\beta\ll \mathcal Q^{O(1)}/G
\]

on the usual P-scale global major arcs because `AG,BG~P`.

Thus polynomial slope height is not itself a major-arc obstruction. Standard prime major-arc estimates plus Route342's exact conditioned singular-series bookkeeping give arbitrary fixed logarithmic precision for frozen **separated smooth/local tensor weights** throughout the physical coefficient range.

No claim is made here that the full joint `w_n` has already been separated.

---

## 3. Exact product L2 identity across the complete slope family

Let

\[
F_u(\alpha)
=\sum_{A\sim D}\sum_{p\sim G}
 u_{A,p}\Lambda(p)e(Ap\alpha).
\]

Because `D<G` by a fixed positive power on every compact strict U1 cell, for large N

\[
Ap=A'p',\quad p,p'\asymp G\text{ prime}
\]

forces `p=p'` and then `A=A'`. Hence for arbitrary complex coefficients

\[
\boxed{
\int_0^1|F_u(\alpha)|^2d\alpha
=\sum_{A,p}|u_{A,p}|^2\Lambda(p)^2.
}
\tag{724.4}
\]

This rederives G707's exact diagonal, but G724 uses it in a different direction: the diagonal is favorable when **both** slope families remain in the same ternary circle integral and the comparison scale is the complete `D^2` aggregate.

For bounded/log-controlled one-count slope coefficients,

\[
\|F_u\|_2^2\ll DG(\log P)^{O(1)}
=P(\log P)^{O(1)}.
\tag{724.5}
\]

The physical representation `A=a_2r_1` is in fact one-count at the residual-prime scale. Here `R=H^2` and `D=HR=H^3`, so two distinct prime divisors `r,r'\asymp R` of one `A\asymp D` would force `rr'\gg R^2=H^4\gg H^3\asymp A`, impossible for large N. Thus grouping by A introduces no divisor-function `P^{o(1)}` multiplicity in this theorem interface.

---

## 4. Main positive theorem: tensorized simultaneous-slope minor arcs

Consider one separated tensor component

\[
W(A,p_1;B,p_2;n)
=u_{A,p_1}v_{B,p_2}t_n.
\tag{724.6}
\]

The exact ternary incidence is represented by

\[
\int_0^1
F_u(\alpha)F_v(-\alpha)E_t(-\alpha)d\alpha,
\]

where

\[
E_t(\alpha)
=\sum_{n\sim P}t_n\Lambda(n)e(cn\alpha).
\]

Assume `t_n` is in the standard smooth/local residue-class class for which the usual prime minor-arc theorem gives, for every fixed `M`,

\[
\sup_{\alpha\in\mathfrak m}|E_t(\alpha)|
\ll P(\log P)^{-M}\mathcal T(t),
\tag{724.7}
\]

with only a fixed seminorm/local-modulus budget `mathcal T(t)`.

Now take the positive norms only after retaining both slope families:

\[
\begin{aligned}
\left|
\int_{\mathfrak m}
F_u(\alpha)F_v(-\alpha)E_t(-\alpha)d\alpha
\right|
&\le
\|E_t\|_\infty\|F_u\|_2\|F_v\|_2.
\end{aligned}
\]

Using (724.4)--(724.5),

\[
\boxed{
\mathcal E_{minor}^{tensor}
\ll P^2(\log P)^{-M+O(1)}.
}
\tag{724.8}
\]

But the natural Lambda-weighted aggregate main over all `A,B~D` has scale

\[
\boxed{D^2G^2=(DG)^2=P^2.}
\tag{724.9}
\]

Thus (724.8) supplies an arbitrary prescribed relative logarithmic saving by taking M sufficiently large.

### Why this is genuinely new relative to the fixed-slope route

For one frozen `(A,B)`, putting a discrepancy on the long prime and restoring the two short factors costs `D`; putting it on one short prime costs `D^{1/2}`. These are the G707 fixed-power losses.

In (724.8), the `D` slope count is already inside each exact L2 norm. Since `DG=P`, its square-root contribution is exactly the mass that the `D^2` aggregate main itself contains. There is no extra polynomial penalty left to restore.

The mechanism is therefore:

\[
\boxed{
\text{sum both slopes first}\;
\longrightarrow\;
\text{exact product-diagonal L2}\;
\longrightarrow\;
\text{long-prime minor-arc log saving}.
}
\]

No Möbius/root-number sign is used in this positive theorem.

---

## 5. Projective tensor criterion

The proof extends immediately to

\[
W=\sum_\rho
u_\rho(A,p_1)v_\rho(B,p_2)t_\rho(n)
\]

provided

\[
\boxed{
\sum_\rho
\mathcal T(t_\rho)
\|u_\rho\Lambda\|_2
\|v_\rho\Lambda\|_2
\ll P(\log P)^C
}
\tag{724.10}
\]

for some fixed C. Then

\[
\boxed{
\mathcal E_{minor}
\ll P^2(\log P)^{-M+C}.
}
\tag{724.11}
\]

The corresponding major-arc tensors are source-legal by Section 2, with Route342 supplying the exact conditioned singular-series normalization. Consequently:

> **Low-projective-rank Stage-B criterion.** If the exact physical U1 Stage-B coefficient admits a decomposition satisfying (724.10) with fixed polylogarithmic cost, with the long-prime factors source-legal for the uniform minor-arc estimate (724.7), and with all three prime factors belonging uniformly to the separated smooth/local class needed for the standard major-arc expansions, then the required relative `L^{-delta}` anisotropic ternary-prime asymptotic follows.

This is a substantially weaker successor than asking for a theorem uniform separately in every frozen polynomial pair `(A,B)`.

---

## 6. Why this criterion does not yet apply to the exact physical weight

The exact inherited coefficient is

\[
W_{12}
=c_{h_1}\overline{c_{h_2}}\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
 \overline{w_n(h_2,r_2,p_2)}.
\tag{724.12}
\]

All one-count, smooth, gcd, fixed-target and reciprocity couplings remain inside `w_n`.

For a fixed hard prime `n`, (724.12) is indeed a rank-one Gram coefficient between the two physical sides. But that does **not** prove (724.10): the Gram vector itself depends on n. Freezing n removes the independent long-prime exponential sum `E_t` whose minor-arc cancellation drove (724.8).

A generic expansion of the family of n-dependent Gram vectors could have polynomial projective rank. Such a loss cannot be paid by the desired fixed logarithm. G674 explicitly requires that this joint coefficient not be factorized artificially.

Hence G724 does not claim that the physical packet is tensorized. The precise live analytic problem is now one of the following:

\[
\boxed{
\begin{array}{l}
\text{(i) prove a polylog-projective decomposition of the actual }w_n;\\
\text{or}\\
\text{(ii) prove a vector-valued minor-arc estimate for the n-dependent Gram family}\n
\text{that reproduces the }P^2L^{-\delta}\text{ bound directly.}
\end{array}}
\tag{724.13}
\]

This is the main sharpened successor theorem from G724.

---

## 7. Literature boundary

Direct primary-source checks confirm the following.

- Standard/Helfgott prime major-minor arc technology is strong enough for the separated tensor theorem above. The coefficient height A,B is absorbed by the exact rescaling; it is not the limiting issue.
- Choi--Kumchev shows that polynomial coefficients in ternary linear prime equations can be treated for small-solution/existence questions, but does not provide the prescribed `G,G,P` singular-series-centered local asymptotic with fixed relative log error and the U1 coefficient.
- The Perelli--Pintz, Bienvenu, MSTT/MTTW and Vaughan interfaces already hostile-audited in G704/G707 remain no-matches for the exact physical packet.

No withdrawn/corrected theorem is used positively.

---

## 8. What remains and what is eliminated

After G724, the following statements are source-safe.

- The polynomial coefficient range `P^(1/3)<A,B<P^(3/7)` is **not** by itself a major-arc barrier.
- Fixed-coefficient direct circle Cauchy is still exactly critical.
- One-sided positive slope dispersion is still exactly diagonal and insufficient.
- **Two-sided slope aggregation is useful**: for tensor/projective weights it removes the anisotropic restoration loss completely and gives arbitrary log minor-arc saving.
- The remaining obstruction is the exact n-dependent non-tensor physical weight, not the bare polynomial coefficient height.

The exact physical target remains

\[
\boxed{
\mathcal R_{SS}^{E}
\ll Q_0P(\log N)^{-4-\delta}
}
\]

for some fixed `delta>0`. G724 does not prove this final estimate.

---

## 9. Claim classification

| Claim | Status |
|---|---|
| Route342 exact arithmetic centering | **hostile-certified input** |
| Route360 anisotropic ternary geometry | **hostile-certified input** |
| `D^2/P<=P^(-1/7+o)` | **proved exponent lemma** |
| scaled-major intersection (724.3) | **proved_lemma** |
| polynomial slope height causes a new major-arc obstruction | **NO; refuted structurally for separated tensor interface** |
| product injectivity / exact L2 (724.4) | **proved_lemma** |
| tensorized two-slope minor theorem (724.8) | **literature-dependent proved theorem under explicit coefficient hypotheses** |
| polylog projective criterion (724.10)--(724.11) | **proved theorem under stated norm + source-legal tensor-factor hypotheses** |
| exact physical `w_n` satisfies low projective rank | **OPEN / not assumed** |
| vector-valued n-dependent Gram minor theorem | **OPEN successor theorem** |
| exact physical Stage-B extra log | **NOT PROVED** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Diagnostic checker

`outputs/G724/CHECKER.py` returns

```text
beta_strip theta=(4/7,2/3), D_exp=(1/3,3/7): PASS
D^2/P <= P^(-1/7+o): PASS
scaled-major rational intersection -> global denominator <= Q^2: PASS
aggregate D*G=P and D^2 G^2=P^2: PASS
Ap product injectivity in D<G aspect: PASS
checks=PASS
```

Finite checks are diagnostic only.

## Parent-facing conclusion

G724 finds that the polynomially growing slopes are not the fundamental Stage-B obstruction. Their major arcs synchronize automatically because `D^2/P<=P^(-1/7+o)`. More importantly, if both slope families are retained before positivity, the exact injectivity of `Ap` makes their two L2 costs match the `D^2` aggregate main exactly. For tensorized/projective weights, ordinary long-prime minor-arc cancellation then gives any fixed logarithmic saving.

The physical packet fails to fall under this theorem only because its exact Gram vector `w_n` moves with the hard prime n. The next theorem should therefore target **low projective rank or vector-valued minor-arc cancellation of that n-dependent Gram family**, rather than a generic coefficient-uniform ternary-prime theorem for every frozen A,B.

**U1 Stage B remains OPEN. Binary Goldbach remains OPEN.**
