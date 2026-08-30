# G136 RESULT — Stieltjes least-prime moments are legal, but present Chen/Wu/Runbo bounds do not control the moving least-prime tail

Date: 2026-08-29  
Durable child: `goldbach-g136-260829`  
Logical session: `s_38af610dfbfb8fabfb93e1a5`  
Session run: `r_9a355273c11a9f23c2dcf981`

## Executive verdict

**Verdict: partial algebraic success, analytic failure before Route010 constants can be closed.**

At the sign-optimal cutoff

\[
\alpha=N^{1/3},
\]

the primitive squarefree nonrough semiprime complement

\[
m=pq,\qquad p<q,\qquad p\le \alpha<q
\]

has the already-audited full-centered coefficient

\[
\boxed{\mathfrak S(N)-\log p+o(1).}
\]

There is a completely legal way to avoid multiplying a one-sided Chen inequality by this sign-changing coefficient: organize the semiprimes by their **canonical least prime** and write the logarithmic moment as a Stieltjes/layer-cake integral of nonnegative cumulative counts. That algebra is exact.

Moreover, on a hypothetical Goldbach counterexample, Runbo Li's published total lower bound

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2},
\qquad \mathfrak S(N)=2C(N),
\]

can legally be converted, after power-negligible square/short/nonprimitive cleanup, into a positive **Lambda-weighted total semiprime term**

\[
\boxed{
\mathfrak S(N)T_2(N)
\ge (0.9864-o(1))\mathfrak S(N)^2\frac{N}{\log N}.
}
\]

So the Stieltjes proposal is not vacuous.

But the decisive missing input is an **upper bound for the cumulative least-prime tail as the threshold moves**. None of the cited Wu/Runbo/Matomaki--Zuniga results states such a uniform family. Their useful inequalities are one-sided sieve certificates produced after positivity operations; they are not identities that may be localized by an arbitrary moving condition `P^-(m)>=y` after the fact.

The failure is already visible on an explicit fixed-power interval. Put

\[
\kappa_1=\frac1{11.49}=0.0870322019\ldots.
\]

For every compact interval

\[
0<u_0<u<u_1<\kappa_1,
\]

a main-scale semiprime

\[
p=N^{u+o(1)},\qquad q=N^{1-u+o(1)},\qquad pq\asymp N
\]

has

\[
\mathfrak S(N)-\log p=-(u+o(1))\log N<0,
\]

yet the exact Wu/Runbo Lemma-2.2 configuration weight is

\[
\boxed{w_{\rm Wu}(u)=0.}
\]

throughout that whole band. Thus the first negative fixed-power least-prime band is literally invisible to the record Chen certificate. Stieltjes integration cannot manufacture information about a cumulative distribution that the underlying theorem does not provide.

There is also no ordinary lower-beta-sieve repair at `z=N^(1/3)`: even granting Runbo's maximum stated Goldbach distribution level

\[
\theta=\frac{19101}{32000}=0.59690625\ldots,
\]

gives

\[
s=3\theta=1.79071875<2,
\]
so the standard lower linear-sieve function is exactly `f(s)=0`.

The missing semiprime theorem is therefore a **new cumulative least-prime moment inequality**, not another total `P_2` count. The logically weakest semiprime scalar condition is the exact relative bound

\[
\boxed{
M_2(N)-\mathfrak S(N)T_2(N)
\le (e^\gamma-\delta)\frac{N}{\log N}
}
\tag{CLM-exact}
\]

for some fixed `delta>0`. To use only Runbo's currently published total lower bound for `T_2`, a convenient stronger sufficient form is

\[
\boxed{
M_2(N)
\le
\left(0.9864\,\mathfrak S(N)^2+e^\gamma-\delta\right)
\frac{N}{\log N}.
}
\tag{CLM}
\]

Here `M_2` and `T_2` are defined below. Existing sources prove neither `(CLM-exact)` nor `(CLM)`; standard prime-pair heuristics in fact predict a much larger fixed-power semiprime moment, so the stronger `(CLM)` is not a promising standalone conjecture.

Finally, even `(CLM)` would only control the semiprime layer. G122/G128 exhibit genuine negative `Omega>=3` and truncated smooth-core cells. The weakest **parent-complete** target remains a signed coupled endpoint Buchstab inequality for the whole `eta=1/3` packet before factorwise absolute values.

Goldbach remains open.

---

## 1. Exact clean semiprime packet

Write

\[
S:=\mathfrak S(N),\qquad \alpha=N^{1/3}.
\]

On the bulk primitive squarefree sector, Routes064/069 and G123/G128 give

\[
C_{N,\alpha}(m)
=W_{\rm high,\alpha}(m)+S\mu(m)+o_A((\log N)^{-A}).
\tag{1.1}
\]

For a distinct-prime semiprime

\[
m=pq,\qquad p<q,
\]

there are three geometries.

1. `p,q>alpha`: the semiprime is alpha-rough, `W_high=0`, and
   \[
   C_{N,\alpha}(pq)=+S+o(1).
   \tag{1.2}
   \]
2. `p<=alpha<q`: the low divisors are exactly `1,p`, so
   \[
   W_{\rm high}(pq)=-\log p,
   \]
   and
   \[
   \boxed{C_{N,\alpha}(pq)=S-\log p+o(1).}
   \tag{1.3}
   \]
3. `p,q<=alpha`: then
   \[
   pq\le \alpha^2=N^{2/3}.
   \]
   The entire such complement range has only `O(N^(2/3))` possible `m` and is power-negligible after logarithmic weights. It is therefore removed before the main-scale Stieltjes analysis rather than silently classified by (1.3).

Prime squares are non-squarefree and are likewise a separate `O(sqrt N)` family. The Route064 prime-power bookkeeping already requires them to be kept outside the squarefree formula.

This leaves a canonical main-scale decomposition: every nonrough squarefree semiprime has exactly one smaller factor `p<=alpha<q`, while every rough semiprime has `alpha<p<q`.

---

## 2. Least-prime uniqueness: no ambiguity if the object is defined correctly

For a distinct-prime squarefree semiprime `m=pq` with `p<q`,

\[
\boxed{p=P^-(m)}
\tag{2.1}
\]

is unique. Therefore a cumulative count indexed by `P^-(m)` has no hidden two-to-one multiplicity.

This should not be confused with the extracted-prime variables inside Wu's `Upsilon_i`. In the standard sieve notation `A_d`, an extracted divisor is removed and the residual cofactor is sifted. For some `Upsilon_i`, either prime of a semiprime can be an extracted factor, and the configuration coefficient can count more than one extracted choice. Route009's exact reconstruction is explicit about this: `U_3,U_4` count extracted factors in specified ranges, not the event that the **least** factor lies there.

Hence the safe rule is

\[
\boxed{\text{define the Stieltjes variable by }P^-(m),\text{ never by ``some extracted prime''}.}
\tag{2.2}
\]

With (2.2), there is no least-prime nonuniqueness. If one attempts to read individual `Upsilon_i` as least-prime cumulative counts, double counting is immediate.

---

## 3. Exact nonnegative cumulative counting functions

Assume from now on that `N` is a sufficiently large hypothetical Goldbach counterexample; this is the only regime in which Route010 needs to be contradicted.

After deleting the power-negligible ranges described in Section 5, define the Lambda-weighted nonrough semiprime measure

\[
d\nu_N(p)
:=
\sum_{\substack{n\ {
m prime},\ n+pq=N\\
 p<q,\ p\le\alpha<q\\
 pq\ {
m squarefree},\ (pq,N)=1}}
(\log n)\,\delta_p,
\tag{3.1}
\]

where each representation occurs exactly once because `p=P^-(pq)`.

Define the lower cumulative function

\[
A_N(y):=\nu_N([2,y])
=
\sum_{\substack{n+pq=N\\P^-(pq)=p\le y\le\alpha}}
\log n,
\qquad 2\le y\le\alpha,
\tag{3.2}
\]

and the upper tail

\[
B_N(y):=\nu_N([y,\alpha])
=
\sum_{\substack{n+pq=N\\y\le p=P^-(pq)\le\alpha}}
\log n.
\tag{3.3}
\]

Both are nonnegative. `A_N` is increasing and right-continuous; `B_N` is decreasing. No Route006 sign is inserted into either definition.

The least-prime logarithmic moment is

\[
M_2(N)
:=
\int_{[2,\alpha]}\log t\,dA_N(t)
=
\sum_{\substack{n+pq=N\\p\le\alpha<q}}
(\log n)(\log p).
\tag{3.4}
\]

This is exactly the negative derivative-sized term of the nonrough semiprime packet.

---

## 4. Stieltjes and layer-cake identities are exact

Integration by parts for the step function `A_N` gives

\[
\boxed{
M_2(N)
=
(\log\alpha)A_N(\alpha)
-
\int_2^\alpha \frac{A_N(t)}{t}\,dt.
}
\tag{4.1}
\]

There is no missing lower endpoint term: `A_N(2^-)=0`. An atom at `p=2` is included correctly in the Stieltjes integral.

Equivalently, using

\[
\log p=\log2+\int_2^p\frac{dt}{t},
\]

Tonelli's theorem for the nonnegative measure gives the more useful tail identity

\[
\boxed{
M_2(N)
=(\log2)A_N(\alpha)
+
\int_2^\alpha \frac{B_N(t)}{t}\,dt.
}
\tag{4.2}
\]

Formula (4.2) is the cleanest version for hostile purposes: every integrand is nonnegative, so no one-sided sieve inequality has been multiplied by a changing sign.

Let

\[
z_0:=e^S.
\tag{4.3}
\]

The genuinely negative part of the nonrough semiprime coefficient satisfies the exact layer-cake identity

\[
\boxed{
\sum (\log n)(\log p-S)_+
=
\int_{z_0}^{\alpha}\frac{B_N(t)}{t}\,dt.
}
\tag{4.4}
\]

For even `N`, the standard singular-series bound is

\[
S\ll\log\log(3N),
\]
so

\[
z_0=N^{o(1)}\ll N^\varepsilon
\]

for every fixed `epsilon>0`. On the even-primorial Route010 extremizers,

\[
S\sim e^\gamma\log\log N,
\qquad
z_0=(\log N)^{e^\gamma+o(1)}.
\tag{4.5}
\]

Thus the automatically nonnegative least-prime range

\[
p\le e^{S}
\tag{4.6}
\]

is genuinely nontrivial but only subpower/polylogarithmic in the worst local geometry. It does not reach any fixed-power interval.

---

## 5. Legal use of Runbo's total `P_2` lower bound

A useful part of the G135 idea survives hostile checking.

Runbo Li proves

\[
D_{1,2}(N)
\ge
1.9728\,C(N)\frac{N}{(\log N)^2},
\qquad S=2C(N),
\tag{5.1}
\]

where `D_{1,2}(N)` counts prime `n` for which `N-n` has at most two prime factors.

If `N` is a Goldbach counterexample, the case `N-n` prime is absent. We may then remove the following families from (5.1).

- `N-n=r^2`: at most `O(sqrt N)` choices.
- `N-n<=N^(2/3)`: at most `N^(2/3)` choices, which also removes the both-factors-`<=alpha` sector.
- `(N-n,N)>1`: if `n` is prime and a prime divisor of `N-n` also divides `N`, then it divides `n`; hence `n|N`. There are only `O(omega(N))` such prime degeneracies.
- `n<=N/(log N)^4`: at most `N/(log N)^4` integers, hence `o(N/(log N)^2)`.
- the standard fixed prime-power/squarefree replacement errors already audited in Route064.

Because `C(N)` is bounded below by a positive absolute constant, these deletions are `o(C(N)N/log^2N)`.

On the surviving set,

\[
\log n
=
\log N+O(\log\log N)
=(1+o(1))\log N.
\tag{5.2}
\]

Let `T_2(N)` denote the sum of `log n` over all surviving primitive squarefree semiprime complements, including both the nonrough `p<=alpha<q` and rough `alpha<p<q` branches. Then (5.1)--(5.2) give the legal literature-dependent consequence

\[
\boxed{
T_2(N)
\ge
(1.9728-o(1))C(N)\frac{N}{\log N}
=
(0.9864-o(1))S\frac{N}{\log N}.
}
\tag{5.3}
\]

Multiplying (5.3) by the **constant positive scalar** `S` is legal:

\[
\boxed{
S T_2(N)
\ge
(0.9864-o(1))S^2\frac{N}{\log N}.
}
\tag{5.4}
\]

No sign-changing function of `p` has been introduced. This is the strongest clean positive dividend from the published record count that I found.

---

## 6. Exact semiprime Stieltjes decomposition

The rough semiprime coefficient is `+S`; the nonrough coefficient is `S-log p`. Consequently, after the same negligible bookkeeping,

\[
\boxed{
\mathcal P_2(N)
=S\,T_2(N)-M_2(N)+o(N/\log N),
}
\tag{6.1}
\]

where `M_2` contains only the nonrough least-prime logarithmic moment (3.4).

From (6.1), the exact weakest scalar condition for the semiprime packet is

\[
M_2(N)-S T_2(N)
\le (e^\gamma-\delta)\frac{N}{\log N}.
\tag{6.2a}
\]

If one uses no information about `T_2` beyond the current Runbo lower bound (5.4), a convenient stronger sufficient estimate is

\[
M_2(N)
\le
\left(0.9864S^2+e^\gamma-\delta\right)
\frac{N}{\log N}
\tag{6.2b}
\]

for some fixed `delta>0`. Then

\[
\mathcal P_2(N)
\ge
-(e^\gamma-\delta+o(1))\frac{N}{\log N}.
\tag{6.3}
\]

Using (4.2), the stronger sufficient estimate (6.2b) is exactly the cumulative theorem

\[
\boxed{
(\log2)A_N(\alpha)
+
\int_2^\alpha\frac{B_N(t)}{t}\,dt
\le
\left(0.9864S^2+e^\gamma-\delta\right)
\frac{N}{\log N}.
}
\tag{CLM}
\]

This is the weakest convenient **semiprime-level corrected theorem** produced by the Stieltjes strategy when one uses Runbo's current total lower constant exactly as published.

It is a new theorem target. It is not a consequence of the cited literature.

---

## 7. First exact failure: the Wu/Runbo certificate is zero on a whole negative least-prime band

Take Wu/Runbo's parameter

\[
\kappa_1=\frac1{11.49}=0.087032201914\ldots.
\tag{7.1}
\]

Fix constants

\[
0<u_0<u_1<\kappa_1.
\tag{7.2}
\]

Consider a main-scale primitive squarefree semiprime cell

\[
p=N^{u+o(1)},
\qquad
q=N^{1-u+o(1)},
\qquad
u_0\le u\le u_1,
\qquad
pq\asymp cN<N.
\tag{7.3}
\]

Since `u<1/3`, this is nonrough relative to `alpha=N^(1/3)`, and (1.3) gives

\[
C_{N,\alpha}(pq)
=S-u\log N+o(\log N)
=-(u+o(1))\log N<0.
\tag{7.4}
\]

Direct configuration-level inspection of Wu Lemma 2.2 gives

\[
\boxed{w_{\rm Wu}(u)=0\qquad(0<u<\kappa_1).}
\tag{7.5}
\]

The reason is exact: the base sifted terms require the smaller factor to survive the `N^{kappa_1}` sieve, all extracted-factor corrections begin at `N^{kappa_1}` or above, and the four-extracted-prime terms cannot apply to a semiprime.

Therefore (7.2)--(7.5) exhibit a **nontrivial fixed-power interval of genuinely negative Route006 semiprimes to which the final Wu/Runbo certificate assigns no weight at all**.

This is the first exact analytic failure of the hoped-for cumulative exploitation. It does not depend on a delicate numerical inequality: the certificate contribution is literally zero.

The other Wu main-scale bands have configuration weights

\[
1,2,3
\]
respectively on

\[
[\kappa_1,\kappa_2),\quad
[\kappa_2,g),\quad
[g,1/3),
\]
where

\[
\kappa_2=1/6.18,
\qquad
g=1/2-3\kappa_1.
\]

But those pointwise configuration weights do **not** imply published cumulative inequalities for `B_N(y)`. Wu's final statement is one global one-sided linear combination, and Runbo estimates its fixed switched pieces. Localizing the final theorem to an arbitrary moving `y` is an additional theorem, not partial summation.

---

## 8. Why the Stieltjes trick does not repair one-sidedness automatically

The trick succeeds only if one has inequalities for the actual nonnegative functions `A_N(y)` or `B_N(y)`.

The primary sources show why the current certificates cannot simply be reinterpreted that way.

### Wu 2008

Wu Lemma 2.2 gives a lower inequality for a fixed linear combination of `Upsilon_i`. In the proof, immediately after equation (2.3), a term is explicitly **dropped by non-negativity**. Later Buchstab relations are combined with further one-sided comparisons. Therefore the final certificate is not an equality of arithmetic functions indexed by least prime.

### Matomaki--Zuniga Alterman 2025

Their switching framework starts with a weight `W(n)`, then explicitly sets

\[
W^+(n)=\max(W(n),0)
\]

and replaces the switched bad contribution by one carrying

\[
|\mu(n)|W^+(n).
\]

They subsequently factor the smallest prime and apply an upper linear sieve. This is precisely suited to a nonnegative almost-prime observable and deliberately erases the Mobius sign.

### Runbo Li 2026

Runbo's Lemma 3.1 is Wu Lemma 2.2 at `kappa_1=1/11.49`, `kappa_2=1/6.18`. The hard switched terms are then bounded one-sidedly; for example `S_11` is converted by Chen switching and upper-estimated, and the `S_14,S_15` treatment uses a Harman monotonic enlargement. The final constant `1.9728` is a bound for the **total nonnegative** `D_{1,2}` observable.

Accordingly, Stieltjes integration avoids the illegal operation

\[
(\text{one-sided Chen inequality})\times(S-\log p),
\]

but it does not turn that theorem into

\[
B_N(y)\le \text{explicit function of }y
\]

uniformly for every moving `y`. That missing implication is exactly the new content one would need.

---

## 9. Moving-cutoff uniformity is not a technical epsilon

The desired identity integrates over every threshold

\[
2\le y\le N^{1/3}.
\]

A finite list of fixed Buchstab thresholds is not enough unless the errors and constants can be controlled after interpolation.

There are two equivalent ways to see the direction problem.

From (4.1),

\[
M_2=(\log\alpha)A_N(\alpha)-\int_2^\alpha A_N(t)\frac{dt}{t}.
\]

An **upper** bound for `M_2` needs an upper bound for the endpoint `A_N(alpha)` but benefits from **lower** bounds for the entire moving family `A_N(t)`. Independent coarse upper/lower bounds do not automatically match their main terms.

From (4.2),

\[
M_2=(\log2)A_N(\alpha)+\int_2^\alpha B_N(t)\frac{dt}{t},
\]

one sees the requirement more directly: one needs **upper bounds for the least-prime tails `B_N(t)`**, uniformly over the integration range, with enough correlation between adjacent thresholds to retain the sharp main cancellation.

Runbo's headline `D_{1,2}` theorem is a lower bound for the total count, i.e. the wrong direction for the moment tail. Individual switched upper bounds concern specific sieve cells, not `P^-(m)>=t` uniformly in `t`.

This is a theorem-interface failure, not an endpoint bookkeeping issue.

---

## 10. Ordinary lower sieve cannot isolate the rough positive tail at the endpoint

One might try to repair the previous problem by separately lower-bounding the favorable rough semiprimes `P^-(m)>alpha`, thereby pairing them against the nonrough moment.

At sieve cutoff

\[
z=\alpha=N^{1/3},
\]

a level of distribution `D=N^theta` gives linear-sieve parameter

\[
s=\frac{\log D}{\log z}=3\theta.
\tag{10.1}
\]

The standard lower linear-sieve function satisfies

\[
f(s)=0\qquad(s\le2).
\]

Thus:

- classical BV `theta=1/2` gives `s=3/2` and zero lower main;
- Runbo's maximum stated `theta=19101/32000` gives
  \[
  s=\frac{57303}{32000}=1.79071875<2
  \]
  and still zero lower main.

A positive ordinary lower sieve at `N^(1/3)` would require

\[
\boxed{\theta>2/3.}
\tag{10.2}
\]

The modern Chen switching gains do not amount to such a lower-sieve theorem for the exact least-prime tails.

---

## 11. Local singular factor: a moving least-prime theorem must retain it

For a fixed primitive small prime `p` the residual simultaneous-prime problem is

\[
q\ {
m prime},
\qquad
N-pq\ {
m prime}.
\]

The local two-linear-form singular factor is

\[
\boxed{
\mathfrak S_p(N)
=
\mathfrak S(N)\frac{p-1}{p-2}
}
\tag{11.1}
\]

for odd `p\nmid N` (with the usual separate treatment of `p=2`). If `p|N`, the primitive slice degenerates: `N-pq` is divisible by `p`, so a prime value forces the corresponding prime-power exception.

Therefore a genuine cumulative theorem in `p` cannot simply attach the same factor `C(N)` to every slice. It must either retain (11.1) inside the `p`-sum or prove that replacing it by `S(N)` is uniformly harmless in the range at hand.

On the blind fixed-power band (7.2),

\[
\frac{p-1}{p-2}=1+O(N^{-u_0}),
\]

so

\[
\mathfrak S_p(N)=(1+o(1))\mathfrak S(N)
\]

uniformly. Hence the blind-band obstruction is **not** an artifact of a local-factor mismatch. The local correction matters most for very small/subpower `p`, exactly where the Stieltjes integral begins.

---

## 12. Constants versus the Route010 reserve

Route010 gives, on a sufficiently large Goldbach counterexample,

\[
\boxed{
\mathcal E_\triangle(N;\alpha)
\le
-(e^\gamma-o(1))\frac{N}{\log N},
\qquad
e^\gamma=1.781072417990\ldots.
}
\tag{12.1}
\]

The legal Runbo positive dividend (5.4) is

\[
0.9864\,S^2\frac{N}{\log N}.
\tag{12.2}
\]

But the least-prime moment has a very different natural scale if one estimates fixed-power `p` cells separately. A standard two-linear-form upper sieve on a multiplicative dyadic `p`-shell, after restoring the weights `log(N-pq)` and `log p`, has envelope

\[
O_u\left(S\frac{N}{\log N}\right).
\tag{12.3}
\]

A fixed exponent interval contains `Theta(log N)` multiplicative dyadic shells, so termwise summation gives only

\[
O(SN),
\tag{12.4}
\]

which is vastly larger than (12.1), and larger than (12.2) by a factor of order `log N/S`.

Along the Route010 primorial extremizers,

\[
S\sim e^\gamma\log\log N,
\]

so that loss is of order

\[
\frac{\log N}{\log\log N}.
\]

This is a rigorous **method-envelope diagnosis**, not a lower bound for the actual semiprime moment.

For scale calibration only, the standard prime-pair heuristic predicts that the Wu-blind range `0<u<kappa_1` alone contributes derivative moment constant

\[
2\log\frac1{1-\kappa_1}
=0.1821093389\ldots
\]

on the `C(N)N` scale, equivalently

\[
0.09105466945\ldots\,S(N)N.
\]

The whole `0<u<1/3` semiprime derivative has heuristic constant

\[
2\log(3/2)=0.8109302162\ldots
\]

on the `C(N)N` scale. These numbers are **heuristic only** and are not used to refute `(CLM)` rigorously. They do explain why a semiprime-only theorem at the `N/log N` Route010 scale is structurally implausible: alpha-invariance strongly suggests that cancellation with higher Omega/smooth-core sectors is essential.

---

## 13. What range actually works?

There are three different meanings of “works”, and they should not be conflated.

### 13.1 Exact Stieltjes representation

It works on the **entire** nonrough semiprime range

\[
2\le p=P^-(pq)\le N^{1/3}<q.
\]

No sign or double-counting problem occurs in the identity itself.

### 13.2 Pointwise sign-safe range

The centered coefficient is nonnegative whenever

\[
\log p\le S,
\qquad	ext{i.e.}\qquad
p\le e^{S}.
\]

This is a legal nontrivial range that needs no Chen estimate at all. On worst-case primorial targets it reaches only

\[
p\le(\log N)^{e^\gamma+o(1)}.
\]

The rough semiprime range `p>alpha` is also pointwise favorable with coefficient `+S`.

### 13.3 Published Chen/Wu/Runbo control of the negative fixed-power range

I find **no nontrivial fixed-power negative interval** for which the cited final theorems supply the required cumulative least-prime upper bound. In fact the very first band

\[
N^{u_0}\le p\le N^{u_1},
\qquad
0<u_0<u_1<1/11.49,
\]

has exact Wu/Runbo certificate weight zero.

Above `1/11.49`, the configuration weights become positive, but obtaining a threshold-uniform upper bound for `B_N(y)` from the published global one-sided combination is still an unproved localization step.

Thus the Stieltjes idea produces a useful **theorem design**, not a current theorem application.

---

## 14. Weakest corrected theorem: semiprime level and parent-complete level

### 14.1 Semiprime-only correction

If one insists on separating the semiprime packet from all higher-Omega cells, the exact weakest scalar condition is `(CLM-exact)`, namely `M_2-S T_2 <= (e^gamma-delta)N/log N`. If one wants a theorem stated only in terms of the least-prime moment plus Runbo's already-published total lower constant, the clean stronger sufficient theorem is `(CLM)`:

\[
(\log2)A_N(\alpha)
+
\int_2^\alpha\frac{B_N(t)}{t}\,dt
\le
\left(0.9864S^2+e^\gamma-\delta\right)
\frac{N}{\log N}.
\]

A still more theorem-facing version would give an explicit function `U_N(t)` such that

\[
B_N(t)\le U_N(t)
\]

uniformly for `2<=t<=alpha`, with the exact local factor `(p-1)/(p-2)` built into `U_N`, and with

\[
(\log2)A_N(\alpha)
+
\int_2^\alpha\frac{U_N(t)}t\,dt
\le
\left(0.9864S^2+e^\gamma-\delta\right)
\frac{N}{\log N}.
\tag{14.1}
\]

This is strictly weaker than asking for an asymptotic distribution of least primes; only the integrated moment needs to beat the stated scalar.

But it is not known, and the heuristic scale warning in Section 12 makes it unlikely to be the right standalone endpoint theorem.

### 14.2 Parent-complete correction

Even a proof of `(CLM)` does not settle Route010, because the endpoint packet contains negative non-semiprime cells. G128's exact branch table includes, among others,

\[
a=p_1p_2\le\alpha,\qquad r=q>\alpha,
\]

with coefficient `-S+o(1)`, as well as negative `a=p,r=P2` and `a>alpha` truncated-Boolean cells.

Therefore the weakest complete endpoint target remains a coupled signed inequality of the form

\[
\boxed{
\mathcal P_{1/3}(N)
\ge
-(e^\gamma-\delta)\frac{N}{\log N},
}
\tag{14.2}
\]

where `P_{1/3}` is the exact full Route006 endpoint packet retaining together

- the positive alpha-rough `P2` parent;
- the negative `a=p,r=P1` semiprime children;
- the negative/positive `a=p,r=P2` and composite smooth-core descendants;
- the alternating `P0/P1/P2` residual branches;
- the true whole centered mean or its globally justified replacement;
- the primitive/nonprimitive and prime-power bookkeeping.

A cumulative Stieltjes variable can still be one component of a proof of (14.2), but the cumulative object must couple the adjacent Buchstab/Omega layers rather than isolate `P2` alone.

---

## 15. Failure table

| proposed step | G136 verdict | exact reason |
|---|---|---|
| Use `p=P^-(pq)` as Stieltjes variable | **legal** | unique on distinct squarefree semiprimes |
| Read a generic extracted prime in Wu `Upsilon_i` as the least prime | **illegal** | extracted-factor sums can count multiple choices; residual-cofactor semantics |
| Write the log moment by Stieltjes integration | **proved exact** | equations (4.1)--(4.2) |
| Write the negative part as a nonnegative tail integral | **proved exact** | equation (4.4) |
| Use Runbo `D_{1,2}` total lower bound on a hypothetical Goldbach counterexample | **legal after cleanup** | prime-complement branch vanishes; squares/short/nonprimitive pieces are negligible |
| Convert it to Lambda-weighted total semiprime mass | **legal** | remove `n<=N/log^4N`, then `log n=(1+o(1))log N` |
| Obtain `S*T_2 >=0.9864 S^2 N/log N` | **literature-dependent proved consequence** | `S=2C(N)` |
| Obtain moving least-prime tails `B_N(y)` from Wu/Runbo headline theorem | **not justified** | no such uniform threshold family is stated; final certificate is one-sided and fixed-cell |
| First negative fixed-power band is covered by Wu/Runbo weight | **false** | `w_Wu(u)=0` for all `0<u<1/11.49` |
| Ordinary lower sieve isolates rough `P2` at `N^(1/3)` | **false** | even `theta=19101/32000` gives `s<2`, hence `f(s)=0` |
| Ignore p-dependent local singular factor | **unsafe in general** | exact slice factor is `S(N)(p-1)/(p-2)` |
| Local factor fixes the blind-band failure | **no** | on fixed-power `p`, ratio is `1+o(1)` |
| Current constants close Route010 after Stieltjes | **no** | missing moment theorem; shellwise positive bounds lose `log N/S` scale |
| Semiprime-only cumulative theorem would by itself prove Goldbach | **false** | negative higher-Omega/smooth-core endpoint cells survive |
| Full signed coupled endpoint theorem (14.2) would suffice | **yes, conditional theorem target** | directly beats Route010 counterexample reserve |

---

## 16. Primary-source provenance checked directly

1. **Jie Wu**, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764. Cached PDF SHA-256: `6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`. Inspected Lemma 2.2 and equations (2.3)--(2.6), including the explicit non-negativity deletion after (2.3).
2. **Kaisa Matomaki and Sebastian Zuniga Alterman**, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025). Cached PDF SHA-256: `D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`. Inspected the linear-sieve functions and the switching setup defining `W^+=max(W,0)` and the `|mu|W^+` switched weight.
3. **Runbo Li**, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61. Cached PDF SHA-256: `1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`. Inspected Theorems 1.1--1.2, the `19101/32000` distribution statement, Lemma 3.1, Chen switching for `S_11`, its one-sided estimate, the Harman device for later terms, and the final `1.9728` constant.

Local structural inputs checked: both Route064 notes, Routes069/070/071, Route010, Route009, and G118/G122/G123/G128/G131.

No Lean/lake command was run. No push was performed. All G136-created project files are under `outputs/G136/`.

---

## Bottom line

The least-prime Stieltjes idea survives its **algebra audit**. It gives an exact and sign-legal representation of the bad semiprime logarithmic moment, and the total Runbo `P_2` lower bound contributes one legitimate positive term.

It fails as a current proof method at the next step: the literature does not provide the needed moving least-prime cumulative tails, and the first fixed-power negative semiprime band `0<u<1/11.49` is exactly invisible to the Wu/Runbo certificate. This is earlier and stronger than a mere failure of the final numerical constant.

The useful output is therefore a sharpened theorem target. A future result must control the **integrated least-prime tail**, with its local factor and uniform moving cutoff, or—more plausibly—embed that Stieltjes moment inside the full signed Buchstab/Omega packet so the order-`N` cross-sector cancellations demanded by alpha-invariance occur before one-sided sieve estimates erase them.

Goldbach remains open.
