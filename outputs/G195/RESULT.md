# G195 RESULT — hostile primary-source certification of the Route097 Maynard corridor

## Classification

**Verdict:** `literature-dependent partial_positive`, with an important bookkeeping qualification.

The core Route097 claim survives hostile checking against James Maynard's primary source *Primes in arithmetic progressions to large moduli III: Uniform residue classes* (`outputs/G127/sources/maynard_III/Uniform.tex`, arXiv source cached locally). On the **factorable, reduced-residue, fixed-share smooth arithmetic subsector**, Maynard's Zhang-style Type-II proposition applies before Poisson and gives an arbitrarily-logarithmic bound for the complete centered product-progression discrepancy. The exponent map in G183 is correct.

For the orientation in which the Goldbach Möbius divisor `a` is the modulus, write

\[
A=X^\alpha,\qquad C=X^\gamma,\qquad D=X^{1-\gamma},
\]

where `X\asymp N_G` is the fixed product scale and `N_G` is the even Goldbach target. For an eligible squarefree modulus choose a factorization

\[
a=q_1q_2,\qquad Q_1=X^\rho,\qquad Q_2=X^{\alpha-\rho}.
\]

Then, with Maynard's fixed small `\varepsilon>0`, the exact theorem-facing exponent conditions are

\[
12\alpha-5\rho<4-10\varepsilon,
\tag{1}
\]

and

\[
\rho+2\alpha-1+\varepsilon<\gamma<1-\rho-\varepsilon.
\tag{2}
\]

Eliminating `\rho` gives

\[
\boxed{22\alpha-5\gamma<9-15\varepsilon,\qquad
12\alpha+5\gamma<9-15\varepsilon.}
\tag{3}
\]

Thus the `\varepsilon`-free limiting open corridor is exactly

\[
\boxed{22\alpha-5\gamma<9,\qquad12\alpha+5\gamma<9.}
\tag{4}
\]

The reflected orientation is obtained by exchanging `\alpha,\gamma`.

On the diagonal `\alpha=\gamma=t`, the actual source inequality is

\[
17t<9-15\varepsilon,
\]

and hence, for every fixed compact point below the limiting endpoint,

\[
\boxed{t<9/17.}
\]

This is strictly beyond the direct complete-shell Bettin–Chandee endpoint `t<17/33`.

The rational witness

\[
\boxed{t=21/40,\qquad \rho=37/80}
\]

survives all checked hypotheses. It lies outside the BC polygon and satisfies Maynard's theorem whenever `\varepsilon<1/800`.

However, the result must **not** be promoted to a complete-shell deletion. Maynard centers against a reduced-residue arithmetic principal term

\[
\frac1{\phi(a)}\sum_{(cd,a)=1}(\cdots),
\]

whereas Route088's Poisson `h=0` term is an `1/a` continuous/discrete zero-frequency average for each fixed `c`. These two objects are not identical boxwise, especially in the high-high regime where the `d`-length may be shorter than `a`. Therefore the Maynard principal term must be retained on the partial factorable anatomy and recombined with the complementary anatomies before Route093 can be invoked. Route097 is certified only as a **centered discrepancy theorem for a partial arithmetic subsector**, not as a zero-mode theorem and not as a complete-shell extension.

This gives no Goldbach closure.

---

## 1. Exact pre-Poisson object

Route086 gives, for `d>1`,

\[
\sum_{ab+cd=N_G}\mu(a)\mu(c)\log b\log d.
\]

On a smooth fixed-share box with

\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad d\asymp D,
\qquad AB\asymp CD\asymp X\asymp N_G,
\]

fixing `a,c,d` determines

\[
b=\frac{N_G-cd}{a},
\]

and integrality is equivalent to the exact congruence

\[
\boxed{cd\equiv N_G\pmod a.}
\tag{5}
\]

Restrict to

\[
(a,N_G)=1.
\tag{6}
\]

Then every solution of (5) automatically satisfies

\[
(cd,a)=1,
\]

hence also `(c,a)=(d,a)=1`. Thus the exact centered progression discrepancy may be written schematically as

\[
\Delta(a)=
\sum_{c\asymp C}\sum_{d\asymp D}
\mu(c)\log d\,F_a(c,d)
\left(
\mathbf 1_{cd\equiv N_G\,(a)}-
\frac{\mathbf 1_{(cd,a)=1}}{\phi(a)}
\right),
\tag{7}
\]

where `F_a(c,d)` contains the fixed-share smooth cutoffs and `\log b`.

For a factorable modulus subfamily `\mathcal F`, the target theorem-facing quantity is

\[
\sum_{a\in\mathcal F}\mu(a)U(a/A)\Delta(a).
\tag{8}
\]

The outer Möbius sign is not used for cancellation in the positive argument; after absolute values it is bounded by `1`.

---

## 2. Exact Maynard primary-source statement

Maynard defines the Siegel–Walfisz condition by requiring, for every `d,q\ge1`, every reduced residue `r mod q`, and every fixed `A>1`,

\[
\left|
\sum_{\substack{n\sim N\\n\equiv r\,(q)\\(n,d)=1}}\alpha_n
-
\frac1{\phi(q)}
\sum_{\substack{n\sim N\\(n,dq)=1}}\alpha_n
\right|
\ll_A \frac{N\tau(d)^{O(1)}}{(\log N)^A}.
\tag{9}
\]

Immediately afterward the source explicitly states that `\alpha_n=\mu(n)` satisfies this condition.

The decisive proposition is the source label `prpstn:Zhang`, titled “Type II estimate near `x^{1/2}`”. It assumes

\[
Q_1Q_2=x^{1/2+\delta},\qquad NM\asymp x,
\]

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\tag{10}
\]

\[
x^{2\delta+\varepsilon}Q_1<N<\frac{x^{1-\varepsilon}}{Q_1},
\tag{11}
\]

with `\alpha_n` Siegel–Walfisz and both coefficient sequences divisor-bounded. Its conclusion is

\[
\sum_{q_1\sim Q_1}\sup_{(r_1,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(r,q_1q_2)=1\\r\equiv r_1\,(q_1)}}
\left|
\sum_{n\sim N}\alpha_n
\sum_{m\sim M}\beta_m
\left(
\mathbf1_{nm\equiv r\,(q_1q_2)}
-
\frac{\mathbf1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}
\right)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{12}
\]

This is already an `L^1` sum over the **complete dyadic `q_1,q_2` family**. That fact is decisive for the factor-family bookkeeping below.

The source also states globally that `\varepsilon` is one fixed very small real number and remarks that `10^{-100}` would probably suffice. Thus the witness requirement `\varepsilon<1/800` is comfortably compatible with the source convention.

---

## 3. Coefficient and Siegel–Walfisz slot audit

Use Maynard's `n`-slot for the Goldbach variable `c`:

\[
N_{\rm src}=C=X^\gamma,
\qquad \alpha_c=\mu(c)
\]

before smooth twisting. This is the correct asymmetric placement because Maynard only requires the `n`-sequence to be Siegel–Walfisz.

Use the arbitrary `m`-slot for `d`:

\[
M_{\rm src}=D=X^{1-\gamma},
\qquad \beta_d=\frac{\log d}{\log X}\times(\text{bounded smooth twist}).
\]

Since `d\ll X^{O(1)}`, the normalized factor `\log d/\log X` is bounded. Restoring `\log X` costs only one logarithm.

The `c`-cutoff and the multiplicative twists arising from separation of a smooth product weight preserve the Siegel–Walfisz property. This follows by partial summation from the same uniform Siegel–Walfisz estimate for `\mu` cited by Maynard. For the frequency range needed to approximate a fixed smooth box to arbitrary logarithmic accuracy, the resulting losses are polynomial in `\log X` and are absorbed by choosing the `A` in (12) larger.

No power loss enters through the coefficient norms.

---

## 4. Smooth `log b` and box-weight separation

This is the main theorem-interface point that cannot simply be ignored.

On the congruence box

\[
\log b=\log(N_G-cd)-\log a.
\tag{13}
\]

The second term is an outer modulus weight of size `O(\log X)` and may be pulled outside the Maynard discrepancy before applying the triangle inequality.

The first term and the `b`-shell cutoff occur through a smooth function of the scaled variables

\[
u=a/A,\qquad z=cd/X,
\]

for example

\[
W_B\!\left(\frac{N_G-cd}{aB}\right)
\log(N_G-cd).
\tag{14}
\]

In a fixed macroscopic additive-share box the support stays away from `N_G-cd=0`, so this is a smooth function on a compact rectangle with derivative losses at most polylogarithmic in the promoted polylog collars. A standard separated-variable Fourier/Mellin expansion gives, to error `O((\log X)^{-J})`, a sum/integral of terms

\[
f_j(a/A)\,g_j(cd/X),
\]

with total `L^1` coefficient mass `\log^{O_J(1)}X`. Mellin-separating `g_j(cd/X)` then gives products of one-variable twists

\[
c^{it}d^{it}.
\]

Thus after separation:

- the `a` dependence is an outer bounded/polylog weight and is discarded under the theorem's `L^1` absolute sum;
- the `c` dependence is `\mu(c)` times a smooth multiplicative twist and remains Siegel–Walfisz;
- the `d` dependence is arbitrary bounded/divisor-bounded and is legal in Maynard's `\beta_m` slot;
- `\log b\log d` and the separation itself cost only fixed powers of `\log X`.

Therefore the smooth box does not create a hidden polynomial restoration factor. This certification is for the fixed-share smooth interior; no claim is made here for a genuinely singular additive endpoint without the separate Route092 treatment.

---

## 5. Factorable modulus and residue primitivity

Because `\mu(a)` vanishes unless `a` is squarefree, every contributing modulus may be assumed squarefree. If an eligible `a` has a selected divisor in the required dyadic range, choose one canonical factorization

\[
a=q_1q_2,
\qquad q_1\sim Q_1,
\qquad q_2\sim Q_2.
\tag{15}
\]

For squarefree `a`, the factors are automatically squarefree and coprime. The Maynard proposition itself does not require us to sum over only one factorization; it sums all dyadic pairs. Hence choosing one pair per eligible modulus only produces a subset of the theorem's nonnegative `L^1` sum.

Let the source's residue variables be denoted `r_1` modulo `q_1` and `r` modulo `q_1q_2` to avoid collision with the Goldbach variable `b`. Set

\[
r\equiv N_G\pmod{q_1q_2},
\qquad r_1\equiv N_G\pmod{q_1}.
\tag{16}
\]

If `(a,N_G)=1`, then

\[
(r,q_1q_2)=1,\qquad(r_1,q_1)=1,\qquad r\equiv r_1\pmod{q_1},
\]

which is exactly the residue compatibility required by (12).

Therefore

\[
\left|
\sum_{a\in\mathcal F}\mu(a)U(a/A)\Delta(a)
\right|
\le
\log^{O(1)}X
\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}
\sup|\Delta(q_1q_2)|,
\tag{17}
\]

and the right side is already Maynard's theorem family.

**No `Q_1`, `Q_2`, `X^{\rho/2}`, `X^\rho`, or divisor-count power is to be restored afterward.** Multiple admissible factorizations of one modulus only enlarge the theorem's right side; a canonical choice prevents overcounting in the target decomposition.

The factorization is asymmetric: at the rational witness the theorem's `q_1` is the large factor and `q_2` the small complement. Interchanging the two slots would fail the `7/12` exponent condition.

---

## 6. Independent exponent derivation

Let

\[
Q_1=X^\rho,
\qquad Q_2=X^{\alpha-\rho},
\qquad \delta=\alpha-\frac12,
\qquad N_{\rm src}=C=X^\gamma.
\]

Then (10) becomes

\[
7\rho+12(\alpha-\rho)<4-10\varepsilon,
\]

hence

\[
12\alpha-5\rho<4-10\varepsilon.
\tag{18}
\]

The two sides of (11) become

\[
\rho+2\alpha-1+\varepsilon<\gamma
\tag{19}
\]

and

\[
\gamma<1-\rho-\varepsilon.
\tag{20}
\]

Equivalently,

\[
\rho>rac{12\alpha-4+10\varepsilon}{5},
\]

\[
\rho<\gamma-2\alpha+1-\varepsilon,
\qquad
\rho<1-\gamma-\varepsilon.
\tag{21}
\]

There exists such a `\rho` precisely when the lower bound is below both upper bounds. These two comparisons give

\[
22\alpha-5\gamma<9-15\varepsilon,
\]

\[
12\alpha+5\gamma<9-15\varepsilon,
\]

which proves (3).

In the strict high-high regime `\alpha,\gamma\ge1/2`, the upper bound `\rho<1-\gamma-\varepsilon` automatically gives `\rho<1/2<\alpha`, so both dyadic factors have positive exponent and the `q_1<x^{1/2-\varepsilon}` condition used in Maynard's proof is consistent.

An exact-arithmetic grid check of the `\varepsilon=0` inequalities on `\alpha,\gamma\in[0.500,0.550]` found no mismatch between existence of a `\rho` interval and the two eliminated inequalities. The symbolic elimination above is the proof; the grid was only a sign/transcription check.

---

## 7. Hostile stress test of the rational witness

Take

\[
\alpha=\gamma=t=\frac{21}{40},
\qquad
\rho=\frac{37}{80}.
\]

Then

\[
\delta=\frac1{40},
\qquad
\alpha-\rho=\frac1{16}.
\]

Thus

\[
Q_1=X^{37/80},
\qquad Q_2=X^{1/16},
\qquad C=X^{21/40},
\qquad D=X^{19/40}.
\]

### Factorability inequality

\[
7\rho+12(\alpha-\rho)
=7\frac{37}{80}+12\frac1{16}
=\frac{319}{80}
=4-\frac1{80}.
\]

So (10) holds whenever

\[
10\varepsilon<\frac1{80},
\qquad\text{i.e.}\qquad
\boxed{\varepsilon<1/800.}
\]

### Lower Siegel–Walfisz length

\[
\rho+2\delta
=\frac{37}{80}+\frac4{80}
=\frac{41}{80}
<\frac{42}{80}=\gamma.
\]

The margin is `1/80`, so the lower bound in (11) holds for `\varepsilon<1/80`.

### Upper Siegel–Walfisz length

\[
\gamma=\frac{42}{80}
<\frac{43}{80}=1-\rho,
\]

again with margin `1/80`.

Thus the determinant/factorability condition is the tightest source hypothesis, and `\varepsilon<1/800` suffices for all three.

### Outside Bettin–Chandee

At this point Route094's direct BC exponents are

\[
E_1=\frac3{20}+\frac{33t}{20}
=\frac{813}{800}
=1+\frac{13}{800}>1,
\]

\[
E_2=\frac{15t}{8}
=\frac{63}{64}<1.
\]

Thus the witness lies strictly outside the certified BC polygon because its first BC term has excess `13/800`.

The endpoint gap remains

\[
\frac9{17}-\frac{17}{33}=\frac8{561}>0.
\]

No source hypothesis checked here refutes the witness.

---

## 8. `q_1,q_2` family restoration audit

This is a positive certification, not merely absence of a found flaw.

The theorem conclusion has the exact order

\[
\sum_{q_1}\sup_{r_1}
\sum_{q_2}\sup_r
|\text{discrepancy}(q_1,q_2;r)|.
\]

For every selected modulus `a=q_1q_2`, the target contributes at most the corresponding absolute discrepancy. Summing a canonical selected pair for each eligible modulus gives a **subsum** of Maynard's nonnegative theorem sum. Therefore there is no external factor count left to restore.

This differs fundamentally from fixed-factor Wright/BC attachments in which one first fixes a polynomial-size factor, proves a bound, and later has to sum the whole frozen-factor family. Here both factor variables are already summed by the primary theorem before the absolute-value estimate is returned.

This part of G183/Route097 is certified.

---

## 9. Principal term is not the Poisson zero mode

This is the main bookkeeping qualification found by G195.

Maynard controls the discrepancy relative to

\[
P_M(a)
:=
\frac1{\phi(a)}
\sum_{\substack{c\asymp C,d\asymp D\\(cd,a)=1}}
\mu(c)\log d\,F_a(c,d).
\tag{22}
\]

By contrast, if Route088 Poisson is performed for fixed coprime `a,c`, its `h=0` term has the schematic form

\[
P_P(a,c)
:=
\frac1a\int F_{a,c}(t)\,dt
\tag{23}
\]

(or its corresponding smoothed discrete zero-frequency average), followed by summation over `c`.

Even when `(c,a)=1`,

\[
\frac1{\phi(a)}\sum_{(d,a)=1}F(d)
\]

is not identically

\[
\frac1a\sum_d F(d).
\]

The difference is an arithmetic local-factor/coprimality correction and need not be small for one high-high box; indeed in the post-BC diagonal range `D<X^{1/2}<A` up to small exponents, so one cannot justify equality by long progression averaging in `d`.

Consequences:

1. Maynard gives a small **AP discrepancy** `actual progression - P_M`.
2. It does not by itself give a small Route088 **nonzero Poisson sum** `actual progression - P_P`.
3. `P_M` must remain attached to the factorable arithmetic anatomy until the complementary modulus anatomies are restored.
4. Route093's complete-shell zero-mode cancellation cannot be applied to `P_M` on the partial factorable subfamily.
5. The global singular-series major from the cumulative completion must still be counted exactly once.

Thus wording such as “Maynard deletes the factorable shell” or “the Maynard principal is the shell zero mode” would be false. The correct certified statement is the partial centered-discrepancy result.

---

## 10. Exact certified scope

G195 certifies the following scope.

### Certified

- `d>1` Route086 fixed-share smooth boxes;
- orientation with modulus `a` and `(a,N_G)=1`;
- squarefree contributing moduli (`\mu(a)\ne0`) possessing a selected factorization `a=q_1q_2` in the required dyadic ranges;
- `c` in Maynard's Siegel–Walfisz coefficient slot;
- `d` in the arbitrary coefficient slot after normalizing `\log d`;
- smooth `b`-weight and `\log b` separation with only polylogarithmic cost;
- complete `q_1,q_2` theorem-family aggregation with no missing polynomial restoration;
- the source-epsilon corridor (3), and hence the limiting corridor (4);
- the diagonal limiting endpoint `9/17`;
- the rational witness `(21/40,21/40;37/80)`.

### Not certified by this theorem

- moduli with no compatible factorization;
- nonreduced layers `(a,N_G)>1`;
- the reflected side unless its own modulus factorization/reduced-residue hypotheses hold;
- the `d=1` centered atom;
- additive endpoints outside the fixed-share smooth regime without invoking separate endpoint machinery;
- deletion of the factorable principal term;
- complete Route093 shell zero-mode cancellation on an arithmetic subsector;
- a complete-shell post-BC extension.

The symmetric complete-shell frontier therefore remains a different statement from the factorable arithmetic-subsector frontier.

---

## 11. Recommended parent wording

A safe promotion of Route097 is:

> On the reduced factorable `a`-modulus arithmetic subsector of a fixed-share smooth `d>1` Route086 box, Maynard's Zhang-style Type-II proposition gives arbitrary logarithmic saving for the centered reduced-residue progression discrepancy in the limiting exponent region `22\alpha-5\gamma<9`, `12\alpha+5\gamma<9` (with the source's fixed `15\varepsilon` margin retained in any literal theorem statement). The theorem already sums the full dyadic `q_1,q_2` family, so no polynomial factor-family restoration is missing. On the diagonal the limiting endpoint is `9/17`, and `t=21/40`, `\rho=37/80` is a valid strict witness. The associated `1/\phi(a)` arithmetic principal term is retained and is not to be identified boxwise with the Route088 Poisson zero mode; therefore this is not a complete-shell deletion.

That statement survived this hostile primary-source audit.

Goldbach remains open.
