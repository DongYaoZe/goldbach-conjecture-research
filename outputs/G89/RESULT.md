# G89 RESULT — balanced Omega=3 can be removed exactly and cheaply; the full factor-scale strip cannot

Date: 2026-08-29
Durable child: `goldbach-g89-260829`
Logical session: `s_c3c3b4cd7410c7128dd6fea6`

**Status: exact local structural progress plus a global budget obstruction. This does not prove Goldbach.**

No Lean/lake command was run. No push was performed. All new files are under `outputs/G89/`.

## Executive verdict

There is a legal cross-low/high divisor recombination which neutralizes the Route053/G80 canonical balanced `Omega=3` obstruction **without** destroying the Route010 margin — but only when it is applied to a quantitatively narrow factor-scale sector.

For a squarefree critical complement

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\]

put

\[
D=p_1p_2,
\qquad
\alpha=\frac{\sqrt N}{(\log N)^L},
\]

and assume the canonical Route053 geometry

\[
p_1,p_2<\alpha,
\qquad D>\alpha,
\qquad p_3>\alpha.
\]

The exact low-divisor coefficient in Huang--Li/Route006 is

\[
\boxed{L_\alpha(m)=\log D.}
\]

Route053 decomposes the exact high-divisor coefficient as

\[
\boxed{
H_\alpha(m)
=
\underbrace{\log(p_3/D)}_{\text{mutual-high pair}}
+
\underbrace{(-\log p_3)}_{k=1,p_1,p_2\text{ low complements}}
=-\log D.
}
\]

Therefore

\[
\boxed{
L_\alpha(m)-\log p_3
=
\log(D/p_3)
=-\log(p_3/D),
}
\]

and hence the complete selected `Omega=3` complement cancels exactly:

\[
\boxed{L_\alpha(m)+H_\alpha(m)=0.}
\]

This is the only honest way the matching `S1` contribution absorbs G80's `-\log p_3`: it consumes essentially **all** of the selected positive `S1` coefficient `\log D`, leaving the negative of the already-small Route053 first difference, which then cancels the mutual-high pair. Since `D,p_3` are both root-scale,

\[
\frac{\log p_3}{\log D}
=1+O_L\!\left(\frac{\log\log N}{\log N}\right).
\]

So there is no hidden cheap pointwise compensator. The cost is almost one-for-one.

The useful new point is that **a fixed balanced factor box is cheap globally**. Let `C_bal` be a fixed dyadic quarter--quarter--half box, or a polylogarithmic quarter-root shell with only `(loglog N)^{O(1)}` boxes. If

\[
A_{C}(N)
:=
\sum_{m\in C_{bal}}
\Lambda(N-m)\log(p_1p_2),
\]

then the same audited two-linear-form upper sieve as Route035/G80 gives

\[
A_C(N)
\ll
\mathfrak S(N)
\frac{N(\log\log N)^{O(1)}}{\log^2N}
=
o\!\left(\frac N{\log N}\right).
\]

Deleting this selected family from **both** physical `S1` and physical `S2` is therefore exact and costs only `o(N/log N)` from the parent positive reserve. Route010's sharp counterexample forcing survives unchanged at leading order:

\[
\boxed{
\mathcal E^{\,C}_{\triangle,H}(N)
\le
-\bigl(2e^\gamma\log2-o(1)\bigr)
\frac N{\log^2N}
}
\]

for at least one remaining modified dyadic block of any sufficiently large hypothetical counterexample.

This gives a genuine local resolution of the G80 fixed-box obstruction. G80 correctly proved that the isolated low-complement physical mass can itself be `Omega(N/log^2N)` on infinitely many even targets; G89 shows that its **matching positive `S1` mass has the same local scale and may be spent exactly**, while the global Route010 reserve is one logarithm larger.

However, the maneuver cannot be extended indiscriminately over the entire ordered `Omega=3` internal factor-scale band. If `D~sqrt N` but the least factor ranges through a fixed exponent interval

\[
N^g\lesssim p_1\lesssim N^{1/4},
\qquad
p_2\asymp D/p_1,
\qquad
 g=\frac12-\frac3{11.49}=0.238903394\ldots,
\]

then factor-scale aggregation restores one logarithm. The prime-pair scale measure contains the nonzero integral

\[
\boxed{
I(g)
=
\int_g^{1/4}\frac{du}{u(1/2-u)}
=
2\log\frac{1/2-g}{g}
=0.1776624274\ldots .
}
\]

Thus a fixed factor box has two separate prime-density logarithms, but summing the `O(log N)` internal scales leaves only one:

\[
\boxed{
A_C(\text{full internal strip})
\text{ has natural/upper-sieve scale }
\mathfrak S(N)\frac N{\log N},
}
\]

up to root-shell polylogarithms. An independent PNT averaging construction shows that the loss is genuine: for any fixed-width substrip strictly inside `(g,1/4)`, there are infinitely many even `N` with

\[
\boxed{A_C(N)\ge c\frac N{\log N}}
\]

for some fixed `c>0`. Hence a uniform `o(N/log N)` deletion theorem for the full strip is false.

This is dangerous because the parent reserve is not the huge `S1` main term `\mathfrak S(N)N`; it is only

\[
B(N)
=
\mathfrak S(N)(1-\mathcal A(N))N.
\]

In the primorial-like extremal regime,

\[
B(N)\sim e^\gamma\frac N{\log N},
\qquad
\mathfrak S(N)\asymp e^\gamma\log\log N.
\]

So deleting only about a `1/log N` fraction of `S1` can nevertheless cost **more than the entire Route010 reserve by a factor of order `loglog N`**. No remaining bad block is then forced by the present argument.

The final G89 classification is therefore:

- balanced/polylogarithmic canonical `Omega=3` shell: **exactly removable and budget-safe**;
- full ordered `Omega=3` internal factor-scale strip: **exactly removable algebraically but not universally budget-safe**;
- canonical balanced `Omega=4`: **do not spend `S1`**; Route035/G57 already removes the physical high sector absolutely;
- unrestricted repeated composite-sector deletion: **forbidden/circular**, because iterating the exact identity over all composite `m` merely rebuilds the original von Mangoldt support;
- Goldbach conjecture: **open**.

The next viable parent step is to split the `Omega=3` residual-prime sector by **internal factor scale**: use G89's exact cross-low/high deletion only on the balanced/polylog quarter shell, and attack the remaining unbalanced strip by a separate Type-I/dispersion/switching estimate or by a support-coupled constant strong enough for Route014.

---

## 1. Primary-source normalization

I read the cached current v2 TeX of Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott--Halberstam conjecture*, arXiv:2005.03811v2, directly at

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

without modifying it.

The source states

\[
\Lambda(n)=\sum_{d\mid n}\mu(d)\log(1/d),
\]

defines

\[
\Lambda_\alpha(n)
=\sum_{d\mid n,\ d\le\alpha}\mu(d)\log(1/d),
\qquad
\widetilde\Lambda_\alpha(n)
=\sum_{d\mid n,\ d>\alpha}\mu(d)\log(1/d),
\]

and after inserting squarefree support writes the Goldbach convolution as `S1(alpha)+S2(alpha)` up to the standard prime-power error. It also explicitly changes the high divisor to its complementary divisor `k` with the moving condition

\[
k<\frac{N-n}{\alpha}.
\]

G89 uses this exact physical split and Route006's repaired triangular moving endpoint. It does not use Huang--Li's later rectangularization of equation (18).

The source's `S1` asymptotic is the parent starting point; at the classical BV root cutoff Route006 supplies the unconditional version

\[
S_1(\alpha)
=
\mathfrak S(N)N+O_A(N/\log^A N).
\]

---

## 2. Exact divisor-side identity in the critical `Omega=3` cell

For squarefree `m`, define

\[
L_\alpha(m)
:=-\sum_{\substack{d\mid m\\d\le\alpha}}
\mu(d)\log d,
\qquad
H_\alpha(m)
:=-\sum_{\substack{d\mid m\\d>\alpha}}
\mu(d)\log d.
\]

Then

\[
L_\alpha(m)+H_\alpha(m)=\Lambda(m).
\tag{2.1}
\]

For squarefree composite `m`, the right side is zero.

Now let

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\]

with

\[
p_1,p_2<\alpha,
\qquad
p_1p_2>\alpha,
\qquad
p_3>\alpha.
\tag{2.2}
\]

This is the Route053/G80 critical cutoff pattern. Put `D=p1p2`.

The only nontrivial low divisors are `p1,p2`, so

\[
\boxed{L_\alpha(m)=\log p_1+\log p_2=\log D.}
\tag{2.3}
\]

The high divisors are

\[
p_3,\quad p_1p_2,\quad p_1p_3,\quad p_2p_3,\quad m,
\]

with physical coefficients

\[
+\log p_3,
\quad
-\log(p_1p_2),
\quad
-\log(p_1p_3),
\quad
-\log(p_2p_3),
\quad
+\log m.
\]

Their total is

\[
\boxed{H_\alpha(m)=-\log D.}
\tag{2.4}
\]

as required by (2.1).

Route053 refines (2.4) according to complementary-divisor side. The mutual-high terms are

- high divisor `D`, complementary modulus `p3`: `-log D`;
- high divisor `p3`, complementary modulus `D`: `+log p3`.

They sum to

\[
\boxed{R_{\rm root}(m)=\log(p_3/D).}
\tag{2.5}
\]

The remaining complementary moduli `1,p1,p2` sum to

\[
\boxed{Q_{\rm low}(m)=-\log p_3.}
\tag{2.6}
\]

Thus

\[
H_\alpha=R_{\rm root}+Q_{\rm low},
\]

and, crucially,

\[
\boxed{
L_\alpha+Q_{\rm low}
=
\log(D/p_3)
=-R_{\rm root}.
}
\tag{2.7}
\]

Equation (2.7) is the exact answer to the task's first question. The matching low-divisor contribution does absorb `-log p3`, but only by spending the whole `+log D` available on that `m`; the remaining mismatch is exactly the Route053 finite difference.

The task-local `recombination_probe.py` checks (2.3)--(2.7) on an explicit squarefree example and also checks the factor-scale integral below. All assertions pass.

---

## 3. The exact partial-recombination lemma

Let `C` be any **proper**, divisor-side-independent family of squarefree composite complements `m` for which the prime-factor geometry and cutoff pattern are fixed before the low/high split. For the `Omega=3` sector above, define

\[
A_C(N)
:=
\sum_{\substack{m=p_1p_2p_3\in C}}
\Lambda(N-m)\log(p_1p_2).
\tag{3.1}
\]

Then the selected physical contribution to `S1` is exactly `+A_C`, while the selected complete physical contribution to `S2` is exactly `-A_C`. Hence

\[
\boxed{
(S_1-A_C)+(S_2+A_C)=S_1+S_2.
}
\tag{3.2}
\]

This is an exact partial recombination.

It is **not** a new identity for the full Goldbach convolution; (3.2) is just the divisor identity restricted to a selected composite family. Its usefulness comes from choosing `C` so that:

1. `C` is a genuinely proper factor sector;
2. the complement of `C` is still treated independently;
3. the spent positive mass `A_C` is smaller than the parent Route008/010/014 reserve.

If one keeps enlarging `C` until it contains every squarefree composite complement, the method becomes exactly the forbidden tautology: all composite low/high divisor contributions disappear and one has merely reconstructed the original von Mangoldt support.

### Centering discipline

The operation is physical. The Route006 centered block mean has no pointwise divisor involution. Therefore the legal ordering is:

1. retain/evaluate the whole unfiltered mean as in Route006/011;
2. remove the selected physical high contributions from their actual `k` blocks;
3. remove the matching selected physical `S1` mass;
4. never invent a factor-restricted mean.

This is exactly the localization discipline required by G70/G74.

---

## 4. How the parent margin changes

Write the parent decomposition schematically as

\[
\widetilde r(N)
=
B(N)+E(N)+o(N/\log^A N),
\tag{4.1}
\]

where

\[
B(N)
=
\mathfrak S(N)\bigl(N-C_\mu(N)\bigr)
\ge
(e^\gamma-o(1))\frac N{\log N}
\tag{4.2}
\]

by Routes008/010.

After deleting `C`, keep the same unfiltered mean and define the modified physical error by removing the actual selected physical `S2` terms. Since their total is `-A_C`,

\[
B_C(N)=B(N)-A_C(N),
\qquad
E_C(N)=E(N)+A_C(N).
\tag{4.3}
\]

The total (4.1) is unchanged.

If `N` is a hypothetical counterexample, then

\[
E_C(N)
\le
-B_C(N)+o(N/\log^A N).
\tag{4.4}
\]

Therefore the partial recombination is useful **if and only if the new base `B_C` remains positive with enough size**.

If

\[
A_C=o(N/\log N),
\tag{4.5}
\]

then

\[
B_C
\ge
(e^\gamma-o(1))N/\log N.
\]

Route010 has

\[
J
=
\frac{\log N}{2\log2}+O(\log\log N)
\]

nonempty dyadic `k` blocks. Pigeonhole applied to the **modified** physical blocks yields

\[
\boxed{
E_{C,H}(N)
\le
-\bigl(2e^\gamma\log2-o(1)\bigr)
\frac N{\log^2N}
}
\tag{4.6}
\]

for at least one block.

More generally, if

\[
A_C\le(c+o(1))N/\log N
\]

with a universal `c<e^gamma`, then the surviving block constant becomes at least

\[
2\log2\,(e^\gamma-c).
\]

No such universal constant is currently available for the full internal factor strip discussed below.

---

## 5. Balanced quarter-root boxes are cheap enough

Take `C` to be one fixed factor box

\[
p_1\asymp P_1,
\quad
p_2\asymp P_2,
\quad
p_3\asymp P_3,
\]

inside the canonical balanced geometry, with

\[
P_1,P_2=N^{1/4+o(1)},
\qquad
P_3=N^{1/2+o(1)},
\qquad
P_1P_2P_3\ll N.
\]

Fix `p1,p2` and let `D=p1p2`. The proper-prime part of (3.1) requires the two linear forms

\[
t=p_3,
\qquad
N-Dt
\]

to be prime. The standard dimension-two upper sieve gives

\[
\#\{t\in J:t,N-Dt\in\mathbb P\}
\ll
\frac{P_3}{(\log P_3)^2}
\prod_{\substack{\ell\mid DN\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{5.1}
\]

The large prime factors of `D` change the local product by `1+o(1)`; its `N`-part is the Goldbach singular factor up to the standard normalization. Restoring

- `Lambda(N-Dp3)`, costing at most one logarithm;
- the selected `S1` coefficient `log D`, costing one logarithm;

spends the two sieve logarithms. The remaining two prime sums `p1,p2` contribute their two prime-density logarithms. Thus one fixed box satisfies

\[
\boxed{
A_C(\text{box})
\ll
\mathfrak S(N)\frac N{\log^2N}
}
\tag{5.2}
\]

up to harmless local constants.

The proper prime-power and `(D,N)>1` sectors are power-negligible by the same CRT/root-count argument used in G80/Route035, so they do not alter (5.2).

Uniformly

\[
\mathfrak S(N)\ll\log\log(3N).
\]

Therefore a fixed number of boxes costs `o(N/log N)`. More generally, if the balanced shell confines each `p_i` to a polylogarithmic neighborhood of its quarter/root scale, a dyadic partition uses only `(loglog N)^{O(1)}` boxes and

\[
\boxed{
A_{C_{bal}}
\ll
\frac{N(\log\log N)^{O(1)}}{\log^2N}
=o(N/\log N).
}
\tag{5.3}
\]

Combining (5.3) with (4.6) proves the local positive result claimed in the executive summary.

### Reconciliation with G80

G80 proved, by varying the target, that its isolated fixed-box low-complement remainder can satisfy

\[
-L_{\rm low}(N)
\gg N/\log^2N
\]

on infinitely many even `N`.

There is no contradiction. On the same tuples,

\[
A_C(N)
=
\Lambda(N-m)\log(p_1p_2)
\]

has the same natural size because `log(p1p2)` and `log p3` are both `(1/2+o(1))log N`. G80's negative mass is real; G89 pays for it with a real positive `S1` mass of the same local size. What makes the operation viable is only that the **global** Route010 reserve is one logarithm larger.

---

## 6. Factor-scale aggregation restores the missing logarithm

The balanced-box proof must not be summed blindly over a fixed power-width interval of internal factors.

Keep

\[
D=p_1p_2\asymp\sqrt N
\]

in one root-size block, but let

\[
p_1=N^{u+o(1)},
\qquad
p_2=N^{1/2-u+o(1)}.
\]

In the ordered Wu/Li residual-`P1` geometry the least factor may range, with fixed positive width, from

\[
g=\frac12-\frac3{11.49}=0.238903394\ldots
\]

to `1/4`.

A prime-pair count for `D` has scale density

\[
\frac{du}{u(1/2-u)}.
\]

Thus

\[
\boxed{
I(g)
=
\int_g^{1/4}\frac{du}{u(1/2-u)}
=
2\log\frac{1/2-g}{g}
=0.177662427413\ldots>0.
}
\tag{6.1}
\]

The key point is not the decimal constant but that it is a **nonzero fixed constant**. In dyadic language, there are `Theta(log N)` internal-factor scales. Summing them converts the fixed-box semiprime count from a two-prime-density scale

\[
\sqrt N/\log^2N
\]

to the integrated semiprime scale

\[
\sqrt N/\log N.
\]

Consequently the analogue of (5.2) for the full internal strip is only

\[
\boxed{
A_C(\text{full strip})
\ll
\mathfrak S(N)\frac N{\log N}
}
\tag{6.2}
\]

for a fixed root block, with only additional polylogarithmic factors if the whole mutual root band is partitioned crudely.

This is precisely the scale-aggregation warning already encountered in G70/G74. G89 shows that it applies just as strongly to the positive `S1` mass one proposes to spend.

---

## 7. The full-strip `N/log N` scale is genuinely attained on average

Equation (6.2) is not merely a weak upper-sieve artifact. A PNT averaging construction shows that a fixed-width internal substrip cannot satisfy a uniform little-`o` bound.

Fix numbers

\[
g<u_0<u_1<1/4
\]

and let `X` tend to infinity. Put `Q=sqrt X`. Choose primes as follows:

\[
p_1\in[X^{u_0},X^{u_1}],
\]

choose `p2` prime so that

\[
0.42Q<p_1p_2<0.43Q,
\]

choose

\[
0.45Q<p_3<0.46Q,
\qquad
X<q<1.01X,
\]

and define

\[
N=p_1p_2p_3+q.
\tag{7.1}
\]

For large `X`:

- all four primes are odd, so `N` is even;
- `p1<p2<p3`;
- `p1>N^g` because `u0>g` by fixed margin;
- `p1,p2<alpha(N)` by a power;
- `p1p2` and `p3` are both constant multiples of `sqrt X`, hence exceed `alpha(N)=sqrt N/(log N)^L`;
- `q>X>p1p2p3`, so the reflected value is a proper prime and is coprime to the complement;
- the selected complement is squarefree and lies in the exact canonical mutual-high `Omega=3` geometry.

By the prime number theorem plus partial summation,

\[
\#\{(p_1,p_2):0.42Q<p_1p_2<0.43Q\}
\gg
\frac Q{\log X}
\int_{u_0}^{u_1}\frac{du}{u(1/2-u)}
\gg \frac Q{\log X}.
\tag{7.2}
\]

Also

\[
\#\{p_3\in(0.45Q,0.46Q)\}
\gg \frac Q{\log X},
\]

while Chebyshev/PNT gives

\[
\sum_{X<q<1.01X}\log q\gg X.
\]

Every tuple contributes at least

\[
(1/2+o(1))\log X\cdot\log q
\]

to the selected `S1` mass of its resulting target. Therefore

\[
\sum_{1.18X<N<1.22X\atop N\ {m even}}
A_C(N)
\gg
\frac{Q}{\log X}
\frac{Q}{\log X}
X\log X
\gg
\frac{X^2}{\log X}.
\tag{7.3}
\]

There are only `O(X)` even targets in this interval, so some even `N` satisfies

\[
\boxed{A_C(N)\gg N/\log N.}
\tag{7.4}
\]

Taking disjoint growing `X` gives infinitely many such targets.

Thus

\[
A_C(\text{fixed-width internal strip})
=o(N/\log N)
\]

is **false uniformly over even `N`**.

As with G80, this varying-target theorem says nothing about whether the resulting `N` are hypothetical Goldbach counterexamples. It does, however, rule out the desired all-even uniform negligibility statement and confirms that the scale loss in Section 6 is real.

---

## 8. Why the deletion can exhaust Route010 while using very little of `S1`

The full low-divisor main term is

\[
S_1(\alpha)
\sim
\mathfrak S(N)N.
\]

A full-strip deletion at the scale (6.2) uses only

\[
\frac{A_C}{S_1}
\asymp
\frac1{\log N}
\]

of this large main term.

But the Route008/010 **reserve** is

\[
B(N)
=
\mathfrak S(N)(1-\mathcal A(N))N,
\tag{8.1}
\]

not `S1` itself.

For the primorial-like extremizers of Route010,

\[
\mathfrak S(N)
\sim e^\gamma\log\log N,
\]

while

\[
1-\mathcal A(N)
\sim
\frac1{\log N\log\log N}.
\]

Hence

\[
B(N)
\sim
 e^\gamma\frac N{\log N}.
\tag{8.2}
\]

By contrast the full-strip upper/natural scale is

\[
\mathfrak S(N)\frac N{\log N}
\asymp
 e^\gamma\frac{N\log\log N}{\log N}.
\tag{8.3}
\]

Thus a deletion amounting to only a `1/log N` fraction of `S1` can exceed the entire worst-case parent reserve by a factor `asymp loglog N`.

This is the decisive reason the full-strip partial recombination cannot currently be promoted to a universal parent route.

---

## 9. Route014 support-aware budget

Route014 refines the reserve using the least missing odd prime `q=q(N)`. Put

\[
y=\min\{q^2,\log N\}.
\]

Then

\[
B(N)
\ge
(e^\gamma-o(1))N
\left(
\frac{\log y}{q^2}+
\frac1y
\right).
\tag{9.1}
\]

For a fixed root block, compare the full-strip cost

\[
A_C\ll\mathfrak S(N)N/\log N.
\]

At the normalized level the common singular factor means the relevant ratio is governed schematically by

\[
\frac1{\log N\,(1-\mathcal A(N))}.
\tag{9.2}
\]

This yields three useful regimes.

### Early missing prime: `q^2=o(log N)`

The support hole gives much more reserve than the universal worst case. With sufficient separation from the transition (and after accounting for the harmless root-shell `loglog` partitions), a full internal-strip deletion of size `mathfrak S(N)N/log N` is affordable.

### Transition: `q^2~log N`

Route014 gives

\[
B(N)
\gg
N\log\log N/\log N.
\]

The possible deletion is of the same order because `mathfrak S(N)` can also be `asymp loglog N`. A correctly normalized explicit constant is needed. The current two-linear-form upper-sieve bookkeeping does not provide a strict parent-facing inequality.

### Dense/primorial-like support: `q^2>>log N`

The reserve approaches the universal `e^gamma N/log N` scale while the deletion can remain `mathfrak S(N)N/log N`. No positive residual margin follows.

Therefore Route014 does enlarge the safe region for the recombination, but it does not remove the dense-support obstruction.

---

## 10. Complement-`Omega` disposition

### `Omega=3`

This is the useful case.

- balanced/polylog quarter shell: exact deletion plus (5.3) gives a genuine analytic gain;
- fixed-power-width internal scale strip: exact algebra remains true, but Section 7 shows the spent `S1` mass is naturally `N/log N`, so universal margin preservation fails.

### `Omega=4`

For the canonical balanced root cell, every singleton factor is below `alpha` while every pair is above it; the complete low/high divisor identity also gives exact cancellation if one insists on using it.

But this is strategically wrong. Route035/G57 already proves the canonical physical high `Omega=4` contribution is

\[
o(N/\log^2N)
\]

absolutely. Spending positive `S1` to delete it would only weaken the parent margin. G89 therefore leaves that `S1` mass untouched.

### Other composite `Omega`

For every squarefree composite `m`, (2.1) says the complete low and high divisor coefficients sum to zero. This does **not** mean all such sectors should be canceled. Sector-by-sector deletion is useful only after its positive `S1` cost is budgeted. Otherwise repeated recombination converges immediately to the original tautological von Mangoldt identity.

### `Omega=1`

Here

\[
L_\alpha(m)+H_\alpha(m)=\Lambda(m)=\log m,
\]

not zero. It is genuine prime support and cannot be eliminated by the composite cancellation.

---

## 11. G80 versus G81 after G89

The exact low-complement algebra in both children is correct:

\[
Q_{\rm low}=-\log p_3.
\]

On the question of uniform negligibility, Route054 correctly retains G80's stronger conclusion: its varying-target PNT argument refutes an all-even uniform `o(N/log^2N)` statement for the isolated fixed-box low remainder. G81's narrower statement that the mathematical little-`o` had not been refuted applies only if one insists on a lower bound for each fixed arbitrary target; that is not needed to refute a uniform all-even theorem.

G89 does not dispute G80. It changes the architecture: rather than trying to prove the isolated negative mass small, it cancels a **selected balanced box** against the matching positive `S1` mass and checks that the amount spent is below the global parent reserve.

---

## 12. Parent-facing classification

| Claim | G89 verdict |
|---|---|
| Huang--Li physical low/high split is the exact setting for the recombination | **verified from v2 primary TeX** |
| canonical `Omega=3` low-divisor coefficient | **`+log(p1p2)` exactly** |
| Route053 mutual-high coefficient | **`log(p3/(p1p2))` exactly** |
| G80 low-complement coefficient | **`-log p3` exactly** |
| low `S1` + low-complement high piece | **negative of the mutual-high first difference exactly** |
| complete selected `Omega=3` low+high contribution | **zero exactly** |
| absorbing `-log p3` uses only a tiny fraction of the selected `S1` coefficient | **refuted; it uses `1+o(1)` of it pointwise** |
| deleting a proper selected composite factor sector is algebraically legitimate | **yes** |
| this may be done after inventing a factor-restricted centered mean | **no** |
| fixed balanced factor box deletion cost | **`O(mathfrak S(N)N/log^2N)`** |
| polylogarithmic balanced quarter shell cost | **`o(N/log N)`** |
| Route010 leading bad-block constant survives balanced-shell deletion | **yes** |
| G80 fixed-box obstruction therefore remains fatal | **no; it can be paid from matching local `S1` at sub-margin cost** |
| full ordered internal factor strip also costs `o(N/log N)` | **refuted** |
| internal scale integral for Wu/Li `g` | **`0.1776624274...`, nonzero** |
| factor-scale aggregation restores one logarithm | **yes** |
| infinitely many even targets have full-substrip deletion cost `>=cN/log N` | **proved by PNT averaging** |
| full-strip deletion is universally compatible with Route010 worst support | **not proved / generally unsafe by present budget** |
| Route014 makes early-hole regimes safer | **yes** |
| Route014 resolves transition/dense support automatically | **no; constants/new input required** |
| canonical balanced `Omega=4` should also be canceled against `S1` | **no; keep its positive `S1`, use Route035/G57** |
| indiscriminate composite-sector cancellation is new progress | **no; it is the forbidden tautology** |
| Goldbach conjecture | **open** |

---

## 13. Recommended parent continuation

The exact G89 operation should be promoted only in the following **budgeted** form.

1. Define a balanced `Omega=3` factor sector `C_bal` by ordered prime factors, exact Route006 cutoff, and a polylogarithmic quarter-root shell.
2. Remove **all physical low and high divisor terms** for `m in C_bal` together. Do not remove only `k=1,p1,p2`, and do not partition the centered mean.
3. Charge its positive `S1` mass using the two-linear-form bound (5.3). This is `o(N/log N)` and hence does not change Route010's leading constant.
4. Keep canonical `Omega=4` positive `S1` mass; delete its high physical contribution by Route035/G57 instead.
5. Partition the remaining `Omega=3` residual-prime sector by the internal exponent `u=log p1/log N`. The fixed-power-width unbalanced strip is now the first survivor. It needs a different mechanism — likely Type-I/structured-modulus dispersion/switching, or a support-coupled explicit constant tied to Route014 — because simply extending the G89 deletion spends the parent reserve.

This is a real narrowing of the parent obstruction: **the G80 balanced canonical box is no longer itself the blocker; the blocker moves to factor-scale aggregation / unbalanced `Omega=3` and dense-support budgeting.**

## Bottom line

**Yes, the Route053 `-log p3` derivative can be absorbed by a matching low-divisor `S1` contribution in a legal, non-circular way — provided the recombination is restricted to a balanced factor sector whose `S1` cost is `o(N/log N)`.** In that regime the entire selected `Omega=3` cell disappears exactly and the Route010 bad-block constant `2e^gamma log2` survives.

**No, one cannot remove the whole ordered `Omega=3` scale strip this way.** Internal factor-scale aggregation restores a logarithm; the amount of positive `S1` spent rises to `N/log N` scale (with the singular factor), and a PNT average proves this is genuinely attained on infinitely many even targets. In primorial-like support that cost can exceed the entire Route010 reserve even though it is only a vanishing fraction of `S1` itself.

The correct continuation is therefore a hybrid: exact cross-low/high deletion for the balanced/polylog `Omega=3` shell, different analytic treatment for the unbalanced internal scales, and Route014-aware bookkeeping in the dense-support regime.
