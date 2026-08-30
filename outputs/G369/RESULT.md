# G369 RESULT — Maynard does not yet monetize the G356 canonical balanced split

Date: 2026-08-30
Durable child: `goldbach-g369-260830`

## Verdict

**Sharp theorem-interface no-match, with a nontrivial conditional window.**

G356 proves that the primitive all-small H5 core can be canonically written

\[
u=de,
\qquad
u^{1/3}\le d,e\le u^{2/3},
\qquad
\kappa(u)=\kappa(d)\kappa(e).
\]

That factorability does **not** currently give a new legal Maynard centered-discrepancy sector.

There are two natural orientations.

1. **Keep the original Route125 modulus `a` and use `d` or `e` as Maynard's Siegel--Walfisz sequence.** The published Maynard length geometry is genuinely favorable: if one illegally deletes the canonical selector, Props.5.1--5.3 admit cells beyond the Route138 square-root wall `beta=3/5`. An exact witness is
   \[
   \boxed{\alpha=1/2,\quad\beta=13/20,\quad\sigma=43/100.}
   \]
   But the exact coefficient is
   \[
   \kappa(d)\kappa(e)\Xi(d,e),
   \]
   where `Xi` is the deterministic G356 selector. After grouping `t=ef`, the would-be coefficient on `t` depends on `d`, so the sum is not of Maynard's one-variable form `alpha_d beta_t`. Freezing `d` restores a polynomial `D=N^sigma` family count, which no arbitrary logarithmic theorem saving can absorb. Thus the first obstruction is **coefficient separability / selected-factor SW**, not exponent geometry.

2. **Use `u=de` itself as the Maynard modulus by reducing `ab congruent N (mod u)`.** Then the obstruction is purely quantitative. G356 guarantees only modulus factors between `u^(1/3)` and `u^(2/3)`. Maynard Prop.5.1 and Prop.5.2 would force `beta<12/25`, while Prop.5.3 would force `beta<6/13`; all are below `1/2`. Prop.5.4 has both a variable-count mismatch and a much shorter arbitrary-factor window. Hence this orientation is impossible throughout the H5 range `beta>1/2`.

Therefore G369 finds **no new certified H5 deletion** from the G356 balance alone. It does, however, isolate a concrete future target: a polylog-complexity tensorization/SW theorem for the exact canonical selected-factor coefficient would immediately make the formal Maynard window relevant and could reach beyond `beta=3/5`.

Goldbach remains **OPEN**.

---

## Averaging source

The only external averaging theorem used is Maynard's L1 average over **factorable moduli**, not an average over the fixed Goldbach target.

Primary source:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250; Memoirs AMS 306 (2025), no.1544.

Primary local source independently read:

`outputs/G127/sources/maynard_III/Uniform.tex`

SHA-256:

`e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.

Relevant exact statements:

- **Definition 1, printed p.8, equation (4.1):** Siegel--Walfisz condition, uniform in every auxiliary coprimality parameter `d`, every modulus `q`, and every primitive residue.
- **Proposition 5.1, printed pp.8--9:** two-factor Type II estimate with `QR=x^(1/2+delta)` and a distinguished modulus factor `R` in the Maynard window.
- **Proposition 5.2, printed p.9:** three-factor Type II variant near the `x^(2/5)` sequence range.
- **Proposition 5.3, printed p.9, label `prpstn:Zhang`:** Zhang-type Type II estimate near balanced sequence lengths.
- **Proposition 5.4, printed p.10:** one arbitrary divisor-bounded factor and three actual smooth factors.

All four conclusions are centered product-progression discrepancy bounds with complete modulus-family averaging and primitive residue suprema. The paper fixes one sufficiently small positive `epsilon`, so every exponent region below is understood with a fixed positive margin from the displayed open-limit boundary.

No Maynard proposition averages the Goldbach target `N`.

---

## Fixed-N audit

Write the fixed even target as `N0`.

In the sequence-side orientation the exact pre-Poisson congruence is

\[
def\equiv N_0\pmod a.
\]

On the reduced layer `(a,N0)=1`, Maynard's primitive residue supremum legally contains the fixed residue `N0 mod a`. For Prop.5.3 choose the outer residue `b=N0 mod q1` and the full residue `N0 mod q1q2`; the required compatibility is automatic. Thus the formal mapping preserves adversarial fixed `N0`.

In the alternative modulus orientation,

\[
ab\equiv N_0\pmod u,
\]

and the same statement is true on `(u,N0)=1`. Nonreduced `u` would require a separate gcd descent and is not claimed.

Hence the failure below is **not** a wrong averaging quantifier. It occurs before that: coefficient separability in the sequence orientation, and source factor-size inequalities in the modulus orientation.

---

## Quantitative ledger

Let

\[
A=N_0^\alpha,
\qquad
M=N_0^\beta,
\qquad
F=N_0^{1-\beta+o(1)},
\qquad
\beta>\alpha\ge\frac12
\]

in the primitive all-small H5 exterior. G356 gives a canonical dyadic split

\[
D=N_0^\sigma,
\qquad
E=N_0^{\beta-\sigma},
\qquad
\boxed{\beta/3\le\sigma\le2\beta/3.}
\tag{1}
\]

The theorem scale is `x=N0^(1+o(1))` on a macroscopic product-share box.

### 1. Formal sequence-side Prop.5.1 map

Keep modulus `a`. Put Maynard's distinguished modulus factor

\[
R=x^\rho,
\qquad
Q=x^{\alpha-\rho},
\qquad
\delta=\alpha-1/2.
\]

If `d` were a legal SW side of length `x^sigma`, Prop.5.1 requires, suppressing the fixed epsilon/log margins,

\[
\boxed{6\alpha-3<\rho<\frac85-3\alpha,}
\]

\[
\boxed{3\alpha-\rho-1<\sigma<2-3\alpha.}
\tag{2}
\]

At `alpha=1/2`, the union over `rho` gives the formal interval

\[
\boxed{2/5<\sigma<1/2.}
\tag{3}
\]

### 2. Formal sequence-side Prop.5.2 map

Let `Qi=x^rho_i`, `rho1+rho2+rho3=alpha`. The source inequalities become

\[
\boxed{\rho_3>\rho_2+6\alpha-3,}
\]

\[
\boxed{\rho_3<\frac85-3\alpha-\frac35\rho_2,}
\tag{4}
\]

and

\[
\boxed{
\max\left(3\alpha-1-\rho_2-\rho_3,
\rho_2+\rho_3+\frac{13}{2}\alpha-3\right)
<\sigma<2-3\alpha-\rho_2.}
\tag{5}
\]

At `alpha=1/2`, `rho2=0` gives nonempty formal cells again for `sigma` strictly between `2/5` and `1/2`.

### 3. Formal sequence-side Prop.5.3 map

Let `Q1=x^rho`, `Q2=x^(alpha-rho)`. Maynard's source conditions become

\[
12\alpha-5\rho<4,
\qquad
2\alpha-1+\rho<\sigma<1-\rho.
\]

Eliminating `rho` gives exactly

\[
\boxed{22\alpha-5\sigma<9,}
\qquad
\boxed{12\alpha+5\sigma<9.}
\tag{6}
\]

At `alpha=1/2`,

\[
\boxed{2/5<\sigma<3/5.}
\tag{7}
\]

This is a real published-theorem length window.

### 4. Exact selector-free witness beyond beta=3/5

Take

\[
\boxed{\alpha=1/2,\quad\beta=13/20,\quad\sigma=43/100.}
\]

Then `beta-sigma=22/100`, and both canonical factor exponents lie inside `[beta/3,2beta/3]`. If the joint selector were absent and the `sigma` side were genuinely SW, then:

- Prop.5.1 works with `rho=2/25`;
- Prop.5.2 works with
  \[
  (\rho_1,\rho_2,\rho_3)=(21/50,0,2/25);
  \]
- Prop.5.3 works with `rho=21/50`.

Thus the Maynard exponent geometry itself does **not** explain the failure. The witness is deliberately beyond Route138's square-root open limit `beta<3/5`.

It is only a conditional/formal witness, not a bound for the exact canonical coefficient.

---

## Deterministic-selector audit: the exact sequence is not in Maynard form

Let `Xi(d,e)` be the deterministic G356 selector choosing one balanced split of `u=de`. The exact coefficient is

\[
\boxed{\kappa(d)\kappa(e)\Xi(d,e).}
\tag{8}
\]

Suppose `d` is declared the SW variable and group the other physical variables as `t=ef`. The exact would-be coefficient on `t` is

\[
\boxed{
\beta_t^{(d)}
=\sum_{ef=t}\kappa(e)W(e,f)\Xi(d,e).
}
\tag{9}
\]

It depends on `d`. Maynard Props.5.1--5.3 require one sequence `alpha_d` and one sequence `beta_t`; they do not allow the second sequence to vary with the first variable. The `e` orientation has the same defect.

This is the first exact obstruction.

Two tempting repairs fail:

1. **Freeze `d`.** There are `D=N0^(sigma+o(1))` possible values in a dyadic cell. Applying a Maynard `x(log x)^(-J)` theorem separately and restoring this family costs a fixed positive power `N0^sigma`, not a logarithm.
2. **Regroup `de=u`.** The selector disappears, but the exact all-small coefficient is
   \[
   \kappa(u)1_{P^+(u)<A^{1/2}}.
   \]
   Route141 proves Maynard-SW for unrestricted `kappa`, not for this selected all-small coefficient. If the all-small indicator is dropped, one has simply returned to the already-known Route141 orientation; at `alpha=1/2` its Prop.5.3 range is `2/5<beta<3/5`, so the G356 balance has contributed nothing.

A future proof could overcome (9) by establishing a polylog-complexity tensor decomposition of the exact selector together with the required selected-factor SW bounds. G369 does **not** prove such a lemma and therefore does not claim the formal window as a theorem.

---

## Proposition 5.4 no-match

Prop.5.4 has one arbitrary arithmetic coefficient and three actual smooth factors. The G356 split gives two arithmetic factors `kappa(d),kappa(e)` and only one smooth physical factor `f`. Thus its coefficient architecture already does not match.

There is also a clean exponent obstruction. If the original modulus exponent is `alpha`, optimize Prop.5.4's condition

\[
t<\min\left(\rho-4(\alpha-1/2),
\frac{\alpha-\rho}{2}-2(\alpha-1/2)\right)
\]

over its modulus split `R=x^rho`. The best possible arbitrary-factor exponent is

\[
\boxed{t_{\max}(\alpha)=\frac{4-7\alpha}{3}.}
\tag{10}
\]

Every G356 canonical factor has `t>=beta/3`. In H5,

\[
\beta>\alpha\ge1/2
\quad\Longrightarrow\quad
\boxed{\beta/3>\frac{4-7\alpha}{3}.}
\tag{11}
\]

At `alpha=1/2`, the Maynard ceiling is only `1/6`, while every canonical factor has exponent `>1/6`. So neither `d` nor `e` can even be Prop.5.4's single arbitrary factor in the strict H5 exterior.

---

## Alternative orientation: make u=de the Maynard modulus

The balanced factorization might instead be viewed as modulus factorability by reducing the fixed equation modulo `u`:

\[
\boxed{ab\equiv N_0\pmod u.}
\tag{12}
\]

Work only on `(u,N0)=1`. The total Maynard modulus exponent is now `beta>1/2`, and every G356-guaranteed nontrivial factor has exponent in `[beta/3,2beta/3]`.

This orientation has an exact source-inequality no-match.

### Proposition 5.1

Its distinguished factor must satisfy

\[
R\le x^{1/10-3(\beta-1/2)}=x^{8/5-3\beta}.
\]

But a G356 balanced factor has exponent at least `beta/3`, and

\[
\beta>1/2>12/25
\quad\Longrightarrow\quad
\boxed{\beta/3>8/5-3\beta.}
\tag{13}
\]

So no balanced factor can be `R`.

### Proposition 5.2

If its nontrivial `Q3` is one of the balanced factors, the same source upper bound is at most `x^(8/5-3beta)` and (13) contradicts its length. If `Q3=1`, the lower source inequality `Q3>=Q2 x^(6(beta-1/2))` fails for `beta>1/2` unless the nontrivial factorization disappears. Thus the two-factor G356 anatomy gives no Prop.5.2 attachment.

### Proposition 5.3

If `Q1=x^rho` is one balanced factor, then `rho<=2beta/3`. The determinant inequality requires

\[
12\beta-5\rho<4.
\]

Even at the largest possible `rho=2beta/3`, this implies

\[
\frac{26}{3}\beta<4,
\qquad
\boxed{\beta<6/13<1/2,}
\tag{14}
\]

contradicting H5.

### Proposition 5.4

The sequence side of (12) has only the physical variables `a,b`, with the arithmetic `mu(a)` sign. It cannot be represented as one arbitrary sequence times three genuine smooth factors without inserting artificial variables. Quantitatively, taking `mu(a)` as its arbitrary factor gives length exponent `alpha>=1/2`, while the optimized ceiling for total modulus exponent `beta>1/2` is `(4-7beta)/3<1/6`.

Therefore **all four Maynard propositions fail when the G356 balanced factors are used as the modulus factorization**.

---

## Primary-source / coefficient hypotheses

For Props.5.1--5.3, Maynard requires:

- two one-variable complex sequences supported on dyadic lengths whose product is `x`;
- both pointwise bounded by a fixed divisor power;
- one of the two satisfies Definition 1 SW;
- primitive residue classes;
- exact stated factorization/length ranges;
- the averaging variable is the complete family of displayed modulus factors.

Unrestricted `kappa=mu*mu` is divisor-bounded and Route141 proves it satisfies Maynard's exact SW condition; smooth `f` Mellin modes are certified SW by G349. But the exact G356 selected factor is not merely unrestricted `kappa(d)` or `kappa(e)`: the joint selector (9) remains in the arithmetic coefficient. No theorem cited here allows an arbitrary two-dimensional coefficient array.

For Prop.5.4, the source hypothesis is stricter in a different direction: one arbitrary divisor-bounded coefficient and three explicitly smooth factors with controlled derivatives. Two `kappa` factors cannot be substituted for two of those smooth factors.

All family-count statements above preserve the theorem's built-in modulus averaging. No extra polynomial modulus-factor family is restored after a legal Maynard call; the fatal polynomial loss occurs only in the invalid workaround that freezes the canonical selected factor one value at a time.

---

## Reusable statement

### Lemma G369.A — canonical-balanced Maynard interface dichotomy

Let `N0` be fixed even, let a primitive Route125/G356 all-small block have

\[
A=N_0^\alpha,\quad M=N_0^\beta,
\quad\beta>\alpha\ge1/2,
\]

and let the G356 canonical squarefree core split be

\[
u=de,\qquad
\beta/3\le\log_{N_0}d,\log_{N_0}e\le2\beta/3.
\]

Then:

1. keeping `a` as modulus, the selector-free length model for either factor `sigma` satisfies Maynard Prop.5.3 exactly in
   \[
   22\alpha-5\sigma<9,
   \qquad
   12\alpha+5\sigma<9,
   \]
   and there are formal cells beyond `beta=3/5` (for example `(alpha,beta,sigma)=(1/2,13/20,43/100)`);
2. the **exact** canonical coefficient contains a joint selector `Xi(d,e)`, so it is not a single Maynard bilinear coefficient pair. Freezing a selected factor costs a polynomial family and is not repaired by arbitrary logarithmic savings;
3. grouping `d,e` back to unrestricted `kappa(u)` erases the G356 balanced gain, while retaining the exact all-small indicator requires a new SW lemma not supplied here;
4. Prop.5.4 cannot take the canonical factors because each is longer than its optimized arbitrary-factor ceiling and both carry arithmetic coefficients;
5. if instead `u=de` is used as the Maynard modulus, Props.5.1--5.2 would require `beta<12/25` and Prop.5.3 would require `beta<6/13`, hence none applies in `beta>1/2`.

Consequently the G356 canonical balance, by itself and with the currently cited Maynard theorems, yields **no new certified H5 centered-discrepancy sector**.

A sufficient new auxiliary result would be a polylog-cost separated/tensor representation of the exact canonical all-small selector together with a Maynard-Definition-1 SW estimate for the selected factor on the formal window above.

---

## Exact checker

`outputs/G369/maynard_map_check.py` uses exact rational arithmetic. It verifies:

- the selector-free witness `alpha=1/2`, `beta=13/20`, `sigma=43/100` for Props.5.1--5.3;
- the Prop.5.3 eliminated inequalities;
- modulus-orientation thresholds `beta<12/25` and `beta<6/13`;
- the Prop.5.4 optimized ceiling `(4-7alpha)/3` and its H5 contradiction.

Final checker line:

`ALL EXACT RATIONAL CHECKS PASSED`.

These are algebraic theorem-interface checks, not an asymptotic proof.

---

## Goldbach

**OPEN.** G369 supplies a negative mapping certificate plus a precise conditional Maynard target. It does not delete a new complete H5 anatomy, does not estimate a principal term, and does not prove binary Goldbach.
