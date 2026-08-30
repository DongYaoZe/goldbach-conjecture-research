# Parent Route 036 — exact balanced-semiprime MainProp nu window and new j=3/j=4 witnesses

Date: 2026-08-29

Status: **proved exponent-geometry lemma / new obstruction witnesses.**

## 1. Fix the actual balanced modulus proportions

Take a root-scale squarefree semiprime modulus

\[
q=pr,\qquad p,r=x^{1/4+o(1)}.
\]

At the zero-slack exponent level put the two positive modulus masses equal to

\[
u=1/4.
\]

For a Goldbach-sized residue, Lichtman's MainProp constraints are

\[
u_1\le\nu,
\]
\[
2\nu+u_2+2u_3\le1,
\]
\[
\frac7{32}+\nu+u_1+5u_2+2u_3\le2,
\]
\[
\frac7{16}(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3\le2.
\]

A literal balanced semiprime can occupy two different slots with exponent `1/4` each, or be bundled in one slot with exponent `1/2`.

## 2. Exhaustive six-map calculation

### Q1,Q2

Set

\[
(u_1,u_2,u_3)=(1/4,1/4,0).
\]

Constraint A gives `nu>=1/4`.  Constraint C gives

\[
\nu\le 2-\frac7{32}-\frac14-\frac54=\frac9{32}.
\]

B and D are weaker on this interval. Hence the zero-slack interval is

\[
\boxed{1/4\le\nu\le9/32}.
\]

### Q1,Q3

For `(1/4,0,1/4)`, A gives `nu>=1/4` while B gives `nu<=1/4`; this is only the endpoint `nu=1/4`.

### Q2,Q3

For `(0,1/4,1/4)`, B gives

\[
2\nu+3/4\le1,
\]

so

\[
\boxed{0\le\nu\le1/8}
\]

at first sight.  However C gives

\[
\frac7{32}+\nu+\frac54+\frac12\le2,
\]

hence

\[
\boxed{0\le\nu\le1/32}.
\]

D is weaker there.

### Bundled Q1

`(1/2,0,0)` requires both `nu>=1/2` and the ambient `nu<1/2`; only a zero-slack endpoint occurs and is unusable.

### Bundled Q2

`(0,1/2,0)` violates C even at `nu=0`.

### Bundled Q3

`(0,0,1/2)` forces `nu=0` from B, again only a degenerate endpoint.

Therefore, after restoring Lichtman's fixed positive epsilon losses, the useful balanced-semiprime convolution windows are

\[
\boxed{
0<\nu<1/32
\quad\text{or}\quad
1/4<\nu<9/32,
}
\tag{BAL-NU}
\]

with fixed margin from the endpoints.  For the root-adjacent `x^{o(1)}` thickening of the modulus box, one must also retain a fixed interior margin in `nu`.

This is much narrower than the existence envelope `T_max(nu)>1/2`, because `T_max` optimizes the semiprime factor proportions.

## 3. New j=3 balanced witness

The legal perfectly balanced `j=3` Heath--Brown block has six original factors of size

\[
x^{1/6+o(1)}.
\]

Any standard grouped subproduct made from these equal-scale factors has exponent

\[
\nu=t/6,
\qquad t=1,2,3,4,5.
\]

The only choices below `1/2` are `1/6` and `1/3`. Neither lies in (BAL-NU).  Hence the balanced semiprime box `p,r=x^{1/4+o(1)}` is **not directly controlled by MainProp under any equal-cell standard subproduct regrouping** in this perfectly balanced `j=3` witness.

This does not yet rule out another theorem or a finer unequal localization, but it is a genuine joint integer/modulus witness missed by the `T_max(1/3)>1/2` observation in G52.

## 4. New j=4 endpoint witness

The legal perfectly balanced `j=4` block has eight original factors of size

\[
x^{1/8+o(1)}.
\]

Subproduct exponents below `1/2` are

\[
1/8,\ 1/4,\ 3/8.
\]

Only `1/4` meets the closure of (BAL-NU), and it is exactly the strict theorem endpoint.  Restoring epsilon makes it unusable.  Thus the perfectly balanced `j=4` / balanced-semiprime point is also a genuine direct-MainProp endpoint witness.

A sufficiently asymmetric nearby HB cell may move a two-factor subproduct into the open interval `(1/4,9/32)`; the obstruction asserted here is the exact/root-adjacent balanced cell, not an open fixed-power neighborhood until the slack is quantified.

## 5. Relation to Route025/G53/G55

Route025/G53 established the pure `j=5`, five `x^{1/5}` variables, balanced-semiprime witness.  Route032--033, independently audited positively by G55, now removes that entire fixed `j=5` theorem-interface obstruction by medium-prime extraction plus published Bettin--Chandee.

Route036 shows that this does **not** imply full balanced-semiprime coverage. The earlier G52 statements

\[
T_{max}(1/3)>1/2,
\qquad
T_{max}(1/4)>1/2
\]

only demonstrate the existence of favorable semiprime factor proportions.  They do not cover the actual balanced point `(1/4,1/4)`.

## 6. Next target

The natural question is whether the Route032 medium-prime extraction can also repair these new witnesses.

- In `j=3`, each original factor is `x^{1/6}`, and extracting a medium prime `s<=x^{1/100}` produces a short variable in the Bettin--Chandee window; a sixfold medium-gap remainder would gain even more logarithms than Route032.
- In `j=4`, the same applies to eight original `x^{1/8}` factors.

Thus these new witnesses may be amenable to the same short-prime analytic interface even though direct MainProp fails.  What must be checked is the number of available independent original variables, HB Möbius/log coefficients, and whether the gap-sifted remainder remains below the Route006 dyadic `N/log^2N` target after all weights.

## 7. Classification

- exact balanced-semiprime MainProp usable `nu` window (BAL-NU): **proved by exhaustive six-map substitution**;
- `T_max(nu)>1/2` implies the balanced factor split is usable: **false**;
- perfectly balanced j=3 block is covered by `nu=1/3`: **false for balanced modulus proportions**;
- perfectly balanced j=4 block is covered by `nu=1/4`: **false after strict epsilon slack**;
- Route032--033 already implies all balanced-semiprime HB blocks are controlled: **false**;
- medium-prime extraction may extend to j=3/j=4: **concrete next target**;
- Goldbach conjecture: **open**.
