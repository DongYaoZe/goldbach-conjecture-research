# G336 RESULT — opening `kappa=mu*mu` gives a real fixed-factor Wright gain, but published technology cannot retain it after the full signed factor family is restored

Date: 2026-08-30  
Durable child: `goldbach-g336-260830`  
Logical session: `s_decf26b519a27646a3891e97`

## Executive verdict

**NEGATIVE CERTIFICATE FOR THE PUBLISHED WRIGHT-ONLY ROUTE, WITH A USEFUL EXACT STRUCTURAL LEMMA AND A SHARP MISSING-THEOREM TARGET.**

The Route136 H5 suggestion to open

\[
\kappa(m)=(\mu*\mu)(m)=\sum_{rs=m}\mu(r)\mu(s)
\]

is mathematically meaningful.  Fixing one factor `s` really does create the partially fixed denominator geometry in Thomas Wright's Theorem 2.1, and the resulting **single fixed-`s` cell is stronger than the corresponding `R=1` Wright cell**.

However, G336 finds that the gain does **not** survive the full varying-`s` restoration using any theorem presently cited in this branch.

There are exactly two legal ways to proceed with the full signs:

1. Apply Wright separately for every exact `s`, then restore the family.  Wright outputs absolute bounds, so the signs `mu(s)` have disappeared.  The `S`-sized family count reverses every fixed-factor `S` gain, exactly in the G299 sense.
2. Preserve all `mu(s)` signs and recombine before applying a theorem.  Then `r,s` collapse to one restricted signed convolution coefficient
   \[
   \kappa_{R,S}(q)=\sum_{rs=q}\mu(r)\mu(s)w_R(r)w_S(s),
   \]
   the phase depends only on `q=rs`, and the fixed denominator factor has disappeared.  The legal published theorem is again the ordinary Bettin--Chandee `R=1` trilinear theorem with an arbitrary divisor-bounded `q`-coefficient.  This is precisely the Route125 interface and gives no extension beyond its hostile-certified wall.

Thus signed restoration **can avoid the literal cardinality triangle only by collapsing the fixed-factor geometry that made Wright stronger**.  Published Wright contains no average over its fixed denominator parameter `R`, so it cannot simultaneously exploit both facts.

A second independent test uses Peiming Deng's direct Möbius reciprocal-sum theorem after reciprocity in the `s` variable.  Even in the favorable primitive-numerator layer, its optimized exponent at

\[
A=N^{1/2},\qquad M=N^{10/19}
\]

is

\[
\boxed{N^{97/95+o(1)}},
\]

so this direct signed one-variable route does not reach the current H5 wall either.

The useful positive output is an exact target for a genuinely new theorem.  At the BC wall, a four-linear **variable-fixed-factor** Wright-type estimate which restores the `s` family at only an `S^{1/2}` cost, while retaining Wright's fixed-`R` gains, would already cross the wall for a factor

\[
\boxed{S=N^\sigma,\qquad \sigma>1/114.}
\]

No checked source supplies such an estimate.

Route125's Poisson zero mode is already hostile-certified and is **not** reopened here.  After the entire `r,s` factorization is restored, the zero mode recombines exactly to the already-certified Route135 zero mode.  The live obstruction remains the nonzero reciprocal family.  Goldbach remains **OPEN**.

---

## 1. Current theorem-facing target

Route135 now certifies the complete transformed Route125 smooth box inside the strict Bettin--Chandee polygon.  Write

\[
A=N^\alpha,\qquad M=N^\beta.
\]

The hostile-certified nonzero-frequency exponents are

\[
E_1(\alpha,\beta)
=\frac7{10}(\alpha+\beta)
 +\frac14\max(\alpha,\beta)+\frac3{20},
\]

\[
E_2(\alpha,\beta)
=\frac78(\alpha+\beta)
 +\frac18\max(\alpha,\beta).
\]

At `alpha=1/2`, the first live large-`M` wall is

\[
\boxed{\beta=10/19.}
\]

The task is therefore not to recover the zero frequency or another generic one-variable Fourier estimate.  It is to exploit the arithmetic structure

\[
\kappa=\mu*\mu
\]

**inside the nonzero incomplete reciprocal family before arbitrary-coefficient compression**.

The withdrawn Dong--Robles--Zeindler v1 theorem is not used anywhere in G336; Route132's guardrail is respected.

---

## 2. Exact opening and a two-stage gcd/sign lemma

Open the lifted coefficient before Poisson:

\[
\mathcal S
=-\sum_{ab+rsf=N}
\mu(a)\mu(r)\mu(s)
\frac{\log b\,\log f}{\log(rsf)}W.
\tag{2.1}
\]

Only terms with `mu(a)mu(r)mu(s) != 0` matter, so `a,r,s` are individually squarefree.  Set

\[
g=(a,r),\qquad a=g a',\qquad r=g r',
\]

and then

\[
c=(a',s),\qquad a'=c a_1,\qquad s=c s_1.
\]

Because `a,r,s` are squarefree,

\[
(g,a')=(g,r')=(a',r')=1,
\qquad
(c,a_1)=(c,s_1)=1,
\qquad
(g,c)=1.
\]

Put

\[
d=gc.
\]

Then, exactly,

\[
\boxed{d=(a,rs).}
\tag{2.2}
\]

Every solution of (2.1) therefore has `d|N`, and after dividing by `d`,

\[
\boxed{
a_1b+r's_1f=N/d,
\qquad (a_1,r's_1)=1.
}
\tag{2.3}
\]

The most useful feature is the exact cancellation of the gcd signs:

\[
\begin{aligned}
\mu(a)\mu(r)\mu(s)
&=\mu(gca_1)\mu(gr')\mu(cs_1)\\
&=\mu(g)^2\mu(c)^2\mu(a_1)\mu(r')\mu(s_1).
\end{aligned}
\]

Hence

\[
\boxed{
\mu(a)\mu(r)\mu(s)=\mu(a_1)\mu(r')\mu(s_1).
}
\tag{2.4}
\]

No multiplicative splitting of `kappa(gm_0)` is being asserted.  Equation (2.4) is a different statement obtained only after opening `kappa` into two Möbius factors and extracting their gcds separately.  It is compatible with G301's guardrail that `kappa(gm_0)` itself need not factor.

The independent checker verifies (2.2)--(2.4), together with (2.3), for 50,653 squarefree triples `(a,r,s)` and several additive choices of `(b,f)`.

---

## 3. Dyadic geometry and the exact fixed-`s_1` Wright map

Take a smooth factor cell

\[
a\asymp A,\qquad rs\asymp M,\qquad s\asymp S,\qquad r\asymp M/S,
\]

with the Route125 additive shares macroscopic up to fixed powers of `log N`.  Write

\[
S=N^\sigma.
\]

For fixed `g,c`, (2.3) has theorem-facing lengths

\[
a_1\asymp \frac{A}{gc},
\qquad
r'\asymp \frac{M}{Sg},
\qquad
s_1\asymp \frac{S}{c},
\qquad
r's_1\asymp \frac{M}{gc}.
\tag{3.1}
\]

Use the `b`-Poisson orientation.  Since the native `b` length is `B\asymp N/A` up to polylogarithmic share factors, the material frequency length is

\[
\boxed{
H_{g,c}\asymp \frac{r's_1}{B}
\asymp \frac{AM}{gcN}.
}
\tag{3.2}
\]

For `h!=0`, the reciprocal phase is

\[
\boxed{
 e\!\left(\frac Ng\frac1c\,h\frac{\overline{a_1}}{r's_1}\right)
 =e\!\left(\frac N{gc}h\frac{\overline{a_1}}{r's_1}\right).
}
\tag{3.3}
\]

Fix one exact integer `s_1`.  Map (3.3) to Wright's notation

\[
\mathcal B(M_W,N_W,A_W;R_W)
=\sum \alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR_W}\right)
\]

by

\[
\boxed{
A_W=H_{g,c},\quad
M_W=A/(gc),\quad
N_W=M/(Sg),\quad
R_W=s_1,\quad
\vartheta=N/(gc).
}
\tag{3.4}
\]

The exact inverse condition is

\[
(a_1,r's_1)=1,
\]

which is exactly Wright's `(m,nR)=1` condition.

### The conductor is the fixed factor itself

A mandatory hostile point is that the conductor is **not** `O(1)` after the factor is fixed.  From (3.1)--(3.4),

\[
\boxed{
\frac{|\vartheta|A_W}{M_WN_W}
\asymp \frac{S}{c}
\asymp s_1.
}
\tag{3.5}
\]

Thus the outer `R_W^{1/4}` in Wright and the theorem's conductor factor contribute together at size `s_1^{1/2}`.

This factor is included in every exponent below.

### Other Wright hypotheses

Wright Theorem 2.1 assumes

\[
M_W\ll N_W^2,
\qquad
R_W\ll M_W^C
\]

for a large fixed `C`.  In the primitive power notation these require, at exponent level,

\[
\alpha\le 2(\beta-\sigma)
\tag{3.6}
\]

and a polynomial relation between `S` and `A`.  The tiny-factor cells used below near the BC wall satisfy both conditions with enormous room.  Cells outside these hypotheses simply cannot be claimed by Wright and do not create a positive result.

The Goldbach target `N` is fixed throughout.  Wright's theorem is uniform in its fixed nonzero phase parameter through the displayed conductor, so `vartheta=N/(gc)` is legal.  No averaging over the Goldbach target is introduced.

---

## 4. Five-term fixed-factor exponent ledger

The `b`-Poisson prefactor is `H_{g,c}^{-1}`.  The three theorem-facing coefficient norms are, up to fixed powers of `log N`,

\[
\|\nu_h\|_2\ll H_{g,c}^{1/2},
\]

\[
\|\mu(a_1)\|_2\le (A/(gc))^{1/2},
\]

\[
\|\mu(r')\|_2\le (M/(Sg))^{1/2}.
\]

Substituting these, (3.5), and all five bracket terms of Wright Theorem 2.1 gives the following complete fixed-`s_1` monomials:

\[
\boxed{
T_1\ll
A M^{7/8}S^{-3/8}
 g^{-15/8}c^{-3/2}N^{o(1)},
}
\tag{4.1}
\]

\[
\boxed{
T_2\ll
A^{3/4}M^{9/8}S^{-1/2}
 g^{-15/8}c^{-11/8}N^{o(1)},
}
\tag{4.2}
\]

\[
\boxed{
T_3\ll
N^{1/20}A^{21/20}M^{4/5}S^{-1/2}
 g^{-19/10}c^{-7/5}N^{o(1)},
}
\tag{4.3}
\]

\[
\boxed{
T_4\ll
N^{3/20}A^{13/20}M S^{-13/20}
 g^{-9/5}c^{-23/20}N^{o(1)},
}
\tag{4.4}
\]

\[
\boxed{
T_5\ll
A^{1/2}M^{11/8}S^{-7/8}
 g^{-15/8}c^{-1}N^{o(1)}.
}
\tag{4.5}
\]

Every `g,c` exponent is negative; the weakest is `c^{-1}` in (4.5), whose divisor aggregation is still only `N^{o(1)}`.  Hence the primitive layer `g=c=1` controls the `N`-power phase diagram.

For

\[
A=N^\alpha,\qquad M=N^\beta,\qquad S=N^\sigma,
\]

the primitive fixed-factor exponents are

\[
\boxed{
F_1=\alpha+\frac78\beta-\frac38\sigma,
}
\tag{4.6}
\]

\[
\boxed{
F_2=\frac34\alpha+\frac98\beta-\frac12\sigma,
}
\tag{4.7}
\]

\[
\boxed{
F_3=\frac1{20}+\frac{21}{20}\alpha+\frac45\beta-\frac12\sigma,
}
\tag{4.8}
\]

\[
\boxed{
F_4=\frac3{20}+\frac{13}{20}\alpha+\beta-\frac{13}{20}\sigma,
}
\tag{4.9}
\]

\[
\boxed{
F_5=\frac12\alpha+\frac{11}{8}\beta-\frac78\sigma.
}
\tag{4.10}
\]

The `sigma` gains

\[
-3/8,-1/2,-1/2,-13/20,-7/8
\]

are exactly the fixed-factor improvement seen abstractly in G299, now rederived in the current Route125 geometry with the correct conductor.

### Exact comparison at the current BC wall

At

\[
\alpha=1/2,\qquad \beta=10/19,\qquad \sigma=0,
\]

(4.6)--(4.10) equal respectively

\[
\boxed{
73/76,\quad147/152,\quad757/760,\quad761/760,\quad37/38.
}
\tag{4.11}
\]

Only `F_4` is above one.  Thus if one exact fixed factor could be handled **without paying any family restoration cost**, the wall would be crossed as soon as

\[
\frac{761}{760}-\frac{13}{20}\sigma<1,
\]

i.e.

\[
\boxed{\sigma>1/494.}
\tag{4.12}
\]

This is a real local gain, not a heuristic.  The Wright length condition (3.6) still holds comfortably at (4.12).

For comparison, at `sigma=0` this Wright orientation alone has first wall

\[
\beta=21/40<10/19,
\]

so ordinary `R=1` Wright is slightly weaker than the hostile-certified Bettin--Chandee Route125 bound.  The only reason the opened cell becomes interesting is the negative power of a genuinely growing fixed factor.

---

## 5. Why separate fixed-`s` Wright applications fail after restoration

For fixed `g,c`, the number of exact integers `s_1` in a dyadic `S/c` interval is `O(S/c)`.  If Wright is applied separately, it has already replaced each signed cell by its magnitude.  Restoring the complete family therefore adds one full power of `S` at exponent level.

The five net `sigma` coefficients become

\[
\boxed{
5/8,\quad1/2,\quad1/2,\quad7/20,\quad1/8.
}
\tag{5.1}
\]

All five are **positive**.

In particular, at the current BC wall the already-failing fourth term becomes

\[
\frac{761}{760}+\frac7{20}\sigma,
\]

which only gets worse as the fixed factor grows.

This is the exact Route125 incarnation of G299's family-count obstruction.  It is not enough to say that every fixed factor has a good estimate.  Wright's theorem fixes `R`; it contains no average over a varying `R` family and therefore gives no mechanism for retaining the `mu(s_1)` signs after theorem application.

A scalar Cauchy inequality applied *after* obtaining separate fixed-`s_1` bounds does not help: with no information on the cross-correlations of the cell values, it reproduces the same full family scale.

---

## 6. Exact signed restoration: the family count disappears, but so does Wright's fixed factor

The task specifically asks not to stop at the blind triangle.  Preserve the signs instead.

For fixed `g,c` and a factor box, after the same smooth separation used in Route125, define the restricted signed product coefficient schematically by

\[
\boxed{
\kappa_{g,c;R,S}(q)
=
\sum_{r's_1=q}
\mu(r')\mu(s_1)\,\omega_{g,c;R,S}(r',s_1),
}
\tag{6.1}
\]

where `omega` contains the dyadic cutoffs and the exact factorization-side coprimality restrictions.  The only remaining inverse restriction involving `a_1` is

\[
(a_1,q)=1.
\]

The Poisson phase is

\[
 e\!\left(\frac N{gc}h\frac{\overline{a_1}}q\right),
\tag{6.2}
\]

which depends on the opened factors **only through their product `q=r's_1`**.

Therefore the full signed factor family recombines exactly into a three-variable reciprocal sum with coefficient (6.1).  Pointwise,

\[
|\kappa_{g,c;R,S}(q)|\le \tau(q),
\tag{6.3}
\]

and consequently

\[
\sum_{q\asymp M/(gc)}|\kappa_{g,c;R,S}(q)|^2
\ll \frac{M}{gc}(\log N)^{O(1)}.
\tag{6.4}
\]

This is fully admissible for Bettin--Chandee Theorem 1, which permits arbitrary complex dyadic coefficient sequences and requires only the displayed inverse coprimality.

But after (6.1) there is **no fixed denominator factor left**.  In Wright notation the only legal specialization is `R=1`.  The theorem-facing object has returned to the original Route125 arbitrary-coefficient reciprocal geometry.

Thus the signed restoration has a precise outcome:

\[
\boxed{
\text{full signs preserved}
\Longrightarrow
\text{restricted }\kappa\text{ coefficient}
\Longrightarrow
R=1\text{ Bettin--Chandee interface}.
}
\tag{6.5}
\]

No fixed positive power of `S` is gained from the currently available generic `L^2` bound (6.4).  A deeper theorem about the arithmetic of the restricted coefficient itself could be a new direction, but it is **not** supplied by Wright's partially fixed denominator theorem.

This resolves the exact question posed by G336: signed averaging does avoid the literal `S`-cardinality triangle, but with published technology it does so only by recombining away the fixed factor.  It therefore does **not** extend the hostile-certified Route125 `10/19` frontier.

---

## 7. Independent signed one-variable reciprocal benchmark: Deng also misses H5

A natural attempt to use the `mu(s)` signs more directly is to apply reciprocity before recombination.

In the primitive `d=1` layer,

\[
 e\!\left(Nh\frac{\bar a}{rs}\right)
=
 e\!\left(-Nh\frac{\overline{rs}}a\right)
 e\!\left(\frac{Nh}{ars}\right).
\tag{7.1}
\]

For fixed `a,r,h`, and `(a,rs)=1`,

\[
\overline{rs}\equiv \bar r\,\bar s\pmod a.
\]

Hence the `s` variable carries an honest Möbius reciprocal phase modulo `a`.  In the favorable primitive-numerator sector `(Nh,a)=1`, Peiming Deng's theorem applies to the dyadic `s` sum.  The extra factor in the second exponential of (7.1) has bounded total smooth variation in the Route125 geometry because

\[
\frac{Nh}{ars}\asymp 1
\]

at material frequencies, so ordinary partial summation preserves the power exponents.

Deng proves, uniformly for `(u,q)=1` and

\[
q\le X/\log^{3/4}X,
\]

\[
\sum_{n\le X,(n,q)=1}
\mu(n)e\!\left(u\frac{\bar n}{q}\right)
\ll
X\tau(q)
\left(
q^{-1/2}\log^{5/2}X
+q^{1/5}X^{-1/5}\log^{13/5}X
\right).
\tag{7.2}
\]

Restoring the `a,r,h` families and the Poisson normalization gives, optimistically in this primitive sector,

\[
\boxed{
D_1\ll M A^{1/2}N^{o(1)},
}
\tag{7.3}
\]

\[
\boxed{
D_2\ll M A^{6/5}S^{-1/5}N^{o(1)}.
}
\tag{7.4}
\]

At `alpha=1/2`, the theorem range requires at power level `sigma>=1/2`.  Optimizing (7.4) over the allowed `sigma<=beta` gives

\[
\frac65\alpha+\frac45\beta.
\]

At the current BC wall,

\[
\frac65\cdot\frac12+rac45\cdot\frac{10}{19}
=\boxed{\frac{97}{95}>1}.
\tag{7.5}
\]

Thus even this direct signed reciprocal theorem does not reach H5.  Balanced factor cells with both factor exponents below `1/2` do not even enter Deng's modulus range in this orientation.  Nonprimitive numerator sectors require additional gcd/coprimality work analogous to the already-known Deng repairs; they cannot make the uncontrolled primitive layer disappear.

G336 therefore does not obtain a hidden signed one-variable escape from the family-count obstruction.

---

## 8. Gcd, endpoint, mode, and family restoration ledger

### Gcd layers

The fixed-factor Wright monomials (4.1)--(4.5) carry negative powers of `g,c`.  Since `d=gc|N` and `(g,c)=1`, the complete gcd restoration is at worst `N^{o(1)}`; the `N`-power worst layer is `g=c=1`.

### Symmetry of the two opened factors

The convolution `mu*mu` is symmetric.  Fixing `r` instead of `s` gives the same analysis after replacing `sigma` by `beta-sigma`.  No asymmetric choice avoids the full factor-family problem.

### Subpower and endpoint factors

If the chosen fixed factor is only `N^{o(1)}`, all `S` gains are exponent-inert and cannot cross a fixed-power BC wall.  The exact endpoints `r=1` or `s=1` are included in the opened identity; they are only `O(1)`-family cells and do not represent the full `kappa` coefficient.

### Dyadic/smooth separation

The `r,s` factor opening costs only `O((\log N)^2)` dyadic factor boxes.  The existing Route125 Mellin/Fourier separation of `1/log(rsf)` and the smooth quotient weights contributes only fixed logarithmic/subpower losses.  These are absorbed in the `N^{o(1)}` factors in Sections 4--7.

### Nonzero/large frequencies

All positive claims in G336 concern the material `h!=0` family.  The smooth large-frequency tail is already arbitrary-power small by the Route125 Poisson analysis.

### Zero mode

G336 does **not** require a fixed-`s` zero-mode theorem.  Summing all `r,s` factor cells restores

\[
\sum_{rs=m}\mu(r)\mu(s)=\kappa(m)
\]

exactly, so the complete `h=0` contribution returns to the Route135 zero mode, which is hostile-certified as arbitrary-log small.  No new zero-mode obstruction is introduced.

### Fixed target

Every step keeps the same fixed even `N`.  Bettin--Chandee and Wright are used with fixed phase parameters depending on `N` and gcd layers; Deng is uniform in its coprime numerator.  There is no averaging over `N` anywhere in G336.

---

## 9. The precise missing theorem suggested by G336

The attractive fixed-factor gain is genuine.  What is absent is a theorem which can retain that gain while averaging the fixed factor **inside the same reciprocal estimate**.

A natural theorem-facing model is

\[
\boxed{
\mathcal W
=
\sum_{h\asymp H}
\sum_{a\asymp X}
\sum_{r\asymp R}
\sum_{s\asymp S\atop(a,rs)=1}
\eta_h\alpha_a\rho_r\sigma_s
 e\!\left(\Theta h\frac{\bar a}{rs}\right),
}
\tag{9.1}
\]

with arbitrary/divisor-bounded `a,r,h` coefficients, a genuinely signed `s` sequence such as `mu(s)`, and fixed nonzero `Theta` coming from one Goldbach target.  The required theorem must average the varying denominator factor `s`; treating it as a fixed parameter one value at a time is not enough.

The exact wall ledger says how strong such a theorem needs to be.

Suppose, relative to the fixed-`s` Wright bounds, the full `S` family could be restored at only an `S^{1/2}` cost, as one would expect from a genuinely joint `L^2`-sensitive variable-factor theorem.  At

\[
\alpha=1/2,\qquad \beta=10/19,
\]

all fixed-`s` terms except `T_4` already save a power.  The fourth term would become

\[
N^{761/760}S^{-13/20+1/2}
=N^{761/760}S^{-3/20}.
\]

It is power-saving as soon as

\[
\boxed{\sigma>1/114.}
\tag{9.2}
\]

The other four Wright terms still have positive margins at this threshold, and Wright's individual length hypotheses also remain valid.

For comparison:

- **zero family cost:** threshold `sigma>1/494`;
- **hypothetical square-root family cost `S^{1/2}`:** threshold `sigma>1/114`;
- **actual separate-Wright triangle cost `S^1`:** the fourth term becomes worse, so no positive `sigma` helps.

Therefore a reusable missing theorem can be stated sharply:

> **Variable-factor Wright target.** Prove a fixed-target four-linear Kloosterman-fraction estimate of the form (9.1) which retains the partially-fixed-denominator gains of Wright while charging at most square-root size for the full signed `s` family, with uniformity for the Route125 lengths and gcd layers.  Such a theorem would cross the current `A=N^{1/2}, M=N^{10/19}` wall on factor cells with `S>N^{1/114+epsilon}`.

No checked Bettin--Chandee, Wright, or Deng theorem provides this interface.

---

## 10. Independent exact checker

G336 created

- `outputs/G336/check.py`
- `outputs/G336/check.txt`

without importing a predecessor checker.

Final output:

```text
G336 exact gcd/sign decomposition: PASS (50653 squarefree triples)
Wright conductor identity theta*H/(X*Rr)=s1: PASS
Wright five-term fixed-s ledger: PASS
Full fixed-s family restoration adds sigma coefficients: [Fraction(5, 8), Fraction(1, 2), Fraction(1, 2), Fraction(7, 20), Fraction(1, 8)]
At alpha=1/2, fixed-s Wright R=1 wall = 21/40 < BC wall 10/19: PASS
At BC wall, free fixed-s repair threshold sigma=1/494; hypothetical L2-family threshold sigma=1/114: PASS
Optimistic direct Deng signed-s exponent at BC wall = 97/95 > 1: PASS
Restricted signed convolution recombination: PASS (1500 cells)
```

The checker verifies the algebraic gcd/sign identities, the exact Wright conductor, all five rational monomials, the family restoration exponents, the wall fractions, and finite restricted-convolution recombination.  Finite checks corroborate the symbolic derivation; they are not substitutes for the cited analytic theorems.

---

## 11. Primary-source audit

### Bettin--Chandee — current Route125 theorem

S. Bettin and V. Chandee, **“Trilinear forms with Kloosterman fractions,”** arXiv:1502.00769 / *Advances in Mathematics* 328 (2018), 1234--1262.

Primary source inspected directly from the cached TeX archive `literature/bettin_chandee_1502.00769_source`, SHA-256

`2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.

Exact input: **Theorem 1, source label `thm:boundTri`, equation (1.2), introduction pp. 2--3**.  It treats arbitrary complex dyadic coefficient sequences and

\[
\sum_{a,m,n\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right),
\]

uniformly for every fixed `vartheta != 0`, with dependence through

\[
(1+|\vartheta|A/(MN))^{1/2}.
\]

There is no target average and no primitive-residue hypothesis beyond the displayed inverse coprimality.

### Wright — fixed denominator factor theorem

Thomas Wright, **“Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions,”** arXiv:2604.25177.

Primary source inspected directly from `literature/wright_2604.25177_source`, SHA-256

`DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.

Exact input: **Theorem 2.1 / source label `BCimprovement`, p. 4**.  For fixed integer `R`, it bounds

\[
\mathcal B(M,N,A;R)
=\sum_{a,m,n\atop(m,nR)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]

under `M << N^2` and `R << M^C`, by

\[
M^\epsilon\|\alpha\|\|\beta\|\|\nu\|
(AMN)^{1/2}R^{1/4}
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/4}
\]

times

\[
N^{-1/8}
+R^{1/8}N^{1/8}M^{-1/4}
+\frac{M^{1/10}}{R^{3/20}A^{1/20}N^{3/20}}
+\frac{N^{3/20}}{A^{3/20}M^{1/5}}
+\frac{N^{3/8}}{M^{1/2}}.
\]

The coefficient sequences are arbitrary dyadic complex sequences measured by `L^2` norms.  `R` is a **fixed theorem parameter**, not an averaged variable.  The theorem has no Goldbach target variable; G336 uses it pointwise with `vartheta=N/(gc)`.

### Deng — direct Möbius reciprocal benchmark

Peiming Deng, **“On Kloosterman Sums with Oscillating Coefficients,”** *Canadian Mathematical Bulletin* 42 (1999), 285--290, DOI `10.4153/CMB-1999-034-8`.

The primary Cambridge paper was independently inspected; the theorem is printed on p. 285.  A cached copy at `outputs/G185/sources/deng_1999.pdf` has SHA-256

`190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

Exact input is (7.2): arbitrary positive modulus `q` and numerator coprime to `q`, uniform through `q<=X/log^{3/4}X`.  It is a pointwise fixed-modulus theorem, not a target-average result.

---

## 12. Project-source fingerprints

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
B7D17CAB61AADBEF4BDA1C17D7F9994FBB836D7A17ED7E4DE99D9F989E0480AF  tasks/G336.md
353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085  Route125
024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153  Route135
0579F15EA07F8C6AF1BA8FA8795E763C97BAA0D95D02F37F04F6FFFAF19A501C  Route136
500F1C78AFE7E50B626CF43364F5996CAC2C0DA1D51BDCA1CAB81542D2D91842  Route138
C1A08A7865ADE239E7B3B8B8F1183B03B52867EC652E43E958BBED54A69303E0  tasks/G299.md
5C32F27AFC23626BF4967BF447927353F77FCFFB1B0796C5F771578F2735D6F7  outputs/G299/RESULT.md
897298A54D727CE3DE4B2448AC4F90A8EF05B98FFF77950B67088A05452B6626  outputs/G299/TRACE.md
6E47C34A14127C43A3F0D023108880EB133B7A29092229742CA9F9821A011E61  outputs/G273/RESULT.md
9D20F4E3550A07E80935E69CA3E9297D5682AF11F75D412013BAA5F0BE1210AF  outputs/G301/RESULT.md
```

No sibling was marked as an independent duplicate in `tasks/G336.md`, so reading G299/G273/G301 did not violate an independence embargo.

---

## 13. Final classification

- Exact opening `kappa=mu*mu`: **IDENTITY**.
- Two-stage gcd decomposition `d=gc=(a,rs)`: **PROVED LEMMA**.
- Exact gcd-sign cancellation (2.4): **PROVED LEMMA**.
- Fixed-`s` map to Wright, including conductor `~s_1`: **SOURCE-FAITHFUL / PROVED THEOREM ATTACHMENT**.
- Five fixed-factor monomials (4.1)--(4.5): **PROVED FROM WRIGHT WITH COMPLETE NORMALIZATION**.
- A single growing fixed factor can improve its own cell: **YES**.
- Restoring exact `s` values after separate Wright bounds preserves Möbius signs: **NO**; theorem has already taken magnitude.
- Blind family restoration improves H5: **NO; every `sigma` coefficient becomes positive**.
- Exact full signed restoration is possible: **YES**, by restricted convolution recombination.
- That signed recombination retains Wright's nontrivial fixed `R`: **NO**; it returns to `R=1` BC geometry.
- Published BC/Wright therefore extend Route125 beyond `beta=10/19` by this opening alone: **NO**.
- Direct Deng signed-`s` reciprocal averaging reaches the H5 wall: **NO**, already `97/95` in the favorable primitive benchmark.
- A new variable-`R` theorem with square-root family cost would be sufficient on some cells: **YES; at the BC wall `sigma>1/114` suffices**.
- Route125 zero mode becomes open again after the opening: **NO; it recombines to the hostile-certified Route135 zero mode**.
- Goldbach conjecture: **OPEN**.

## Bottom line

Opening `kappa` reveals exactly the kind of arithmetic structure Route136 hoped for, and it gives a surprisingly small quantitative target for a future theorem.  But **Wright's current theorem is fixed-factor technology, not varying-factor technology**.  The full Möbius signs can be preserved only by recombining the factors, and that recombination erases the fixed denominator parameter and returns to the already-known Bettin--Chandee wall.

So G336 does not delete any new H5 fixed-power cell.  It does sharpen the obstruction from a vague “family-count loss” into a precise theorem request: a fixed-target four-linear reciprocal-fraction estimate that averages the denominator factor itself and retains at least square-root-strength signed family control.  Such a result would be genuinely new and, at the present wall, would need to exploit only a factor as small as `N^(1/114+epsilon)`.

Goldbach remains **OPEN**.
