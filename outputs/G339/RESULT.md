# G339 RESULT — asymmetric log-lift switching exists, but cannot cross the Route125 wall

Date: 2026-08-30
Durable child: `goldbach-g339-260830`
Status: **negative certificate with an exact switching polygon**
Goldbach: **OPEN**

## Verdict

After accepting the now hostile-certified Route125 zero-mode deletion, there is a genuine asymmetric switching phenomenon in the **nonzero** geometry, but it does **not** yield a legal extension beyond the Route125 `10/19` wall.

At

\[
A=N^{1/2},\qquad M=N^{10/19},\qquad F=N^{9/19},
\]

the standard Route125 orientation, with `kappa=mu*mu` on the `M` factor, has material frequency length

\[
H_M=N^{1/38+o(1)}
\]

and Bettin–Chandee’s first term is exactly critical:

\[
E_1(1/2,10/19)=1.
\]

If one reflects the divisor factorization and places `kappa` on the complementary factor `F`, then the companion orientation has

\[
\boxed{H_F=N^{-1/38+o(1)},}
\]

so its nonzero Poisson modes are already rapidly negligible.

However this does **not** permit a local switch that replaces the hard term by the easy one. The exact coefficient identity contains both ordered coefficient placements for every unordered divisor pair:

\[
\boxed{
-\mu(y)\log y
=\sum_{uv=y\atop u<v}
\big(\kappa(u)\log v+\kappa(v)\log u\big)
+1_{y=\square}\kappa(\sqrt y)\log\sqrt y,
\qquad \kappa=\mu*\mu.
}
\tag{1}
\]

Thus the reflected short-frequency term is the **companion** of the standard hard term, not a replacement for it. Choosing the favorable placement separately on each dyadic factor pair would change the arithmetic identity by duplicating the easy term and dropping the hard one.

The square diagonal in (1) is power-negligible, so this is a genuine off-diagonal obstruction rather than a diagonal artifact.

Therefore:

\[
\boxed{\text{asymmetric ordinary Poisson does not extend Route125 beyond }10/19.}
\]

The new content of G339 is the exact switching/failure polygon below.

---

## 1. Exact four-orientation ledger

Take one oriented lifted term

\[
ab+cs=N,
\]

where `c` carries the arithmetic coefficient `kappa(c)` and `s` is its smooth logarithmic partner. Let

\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad s\asymp S,
\]

and define the additive-share scales

\[
X=AB,\qquad Y=CS.
\]

In the central/macroscopic Route125 geometry,

\[
X,Y=N^{1+o(1)}.
\]

Extract

\[
g=(a,c),\qquad a=ga_0,\quad c=gc_0,\quad N=gN_0,\quad(a_0,c_0)=1.
\]

The exact coefficient must remain `kappa(gc_0)`; it is not multiplicatively split across `g`.

The reduced equation is

\[
a_0b+c_0s=N_0.
\tag{2}
\]

There are two ordinary Poisson choices.

### Poisson in `s`

\[
s\equiv N_0\bar c_0\pmod{a_0},
\]

hence

\[
\boxed{H_s\asymp\frac{a_0}{S}\asymp\frac{AC}{gY},}
\tag{3}
\]

with reciprocal phase

\[
\boxed{e\!\left(N_0h\frac{\bar c_0}{a_0}\right).}
\tag{4}
\]

### Poisson in `b`

\[
b\equiv N_0\bar a_0\pmod{c_0},
\]

so

\[
\boxed{H_b\asymp\frac{c_0}{B}\asymp\frac{AC}{gX},}
\tag{5}
\]

with phase

\[
\boxed{e\!\left(N_0h\frac{\bar a_0}{c_0}\right).}
\tag{6}
\]

Thus

\[
\boxed{H_b/H_s\asymp Y/X.}
\tag{7}
\]

The fixed-target conductor is equally explicit. In the `s`-Poisson mapping Bettin--Chandee sees `(h,c_0,a_0)` and

\[
\frac{(N/g)H_s}{(C/g)(A/g)}\asymp\frac NY,
\]

while in the `b`-Poisson mapping it sees the exchanged reciprocal sides and

\[
\frac{(N/g)H_b}{(A/g)(C/g)}\asymp\frac NX.
\]

Both are `N^{o(1)}` (indeed polylogarithmic) in the central/macroscopic geometry, so no target average is hidden.

Since `X/Y=N^{o(1)}` there, Poisson in the physically longer smooth interval does **not** change the dual power exponent.

Moreover

\[
\frac{\bar c_0}{a_0}+\frac{\bar a_0}{c_0}
\equiv\frac1{a_0c_0}\pmod1,
\tag{8}
\]

so after `h -> -h`, (4) and (6) differ only by the controlled smooth reciprocity perturbation

\[
e\!\left(\frac{N_0h}{a_0c_0}\right).
\]

This is exactly within Bettin–Chandee Remark `ptrmk`.

Now reflect the divisor placement, so `kappa` lies on the factor of scale `S` and `C` becomes the factor-smooth variable. With

\[
g'=(a,s),
\]

the remaining two ordinary Poisson choices are

\[
\boxed{H_C^{\rm ref}\asymp\frac{AS}{g'Y},
\qquad
 e\!\left(\frac N{g'}h\frac{\bar s_1}{a_1}\right),}
\tag{9}
\]

and

\[
\boxed{H_b^{\rm ref}\asymp\frac{AS}{g'X},
\qquad
 e\!\left(\frac N{g'}h\frac{\bar a_1}{s_1}\right).}
\tag{10}
\]

Equations (3), (5), (9), (10) are the complete ordinary-Poisson frequency ledger. There is no further independent frequency family from transforming the other smooth coordinate afterward, because (2) is a rank-one lattice.

---

## 2. Exact switching surfaces

Write

\[
A=N^\alpha,\qquad C=N^c,
\]

in a central share. Then either ordinary Poisson direction for the `kappa(C)` term has

\[
\boxed{H_C=N^{\alpha+c-1+o(1)}.}
\tag{11}
\]

The reflected companion has coefficient scale `S=N^{1-c+o(1)}` and

\[
\boxed{H_S=N^{\alpha-c+o(1)}.}
\tag{12}
\]

Hence the two material-frequency surfaces are

\[
c=1-\alpha
\]

for the standard placement and

\[
c=\alpha
\]

for the reflected placement.

The surface on which the two **physical smooth lengths** exchange order is also `c=alpha`, but this does not alter (11): the larger physical interval carries the proportionally larger lattice step/modulus, exactly compensating the length gain.

At the Route125 square-root collar `alpha=1/2`, the two material-frequency surfaces meet at `c=1/2`. For every `c>1/2`, the reflected companion has no material nonzero frequency, while the standard term does.

In particular at the BC wall

\[
c=10/19,
\]

\[
H_C=N^{1/38+o(1)},
\qquad
H_S=N^{-1/38+o(1)}.
\]

So the switching phenomenon requested in G339 is **real**, but it acts on the wrong member of the exact pair (1).

---

## 3. Bettin–Chandee polygon for one oriented term

Bettin–Chandee Theorem 1 was independently checked in the cached primary source `literature/bettin_chandee_1502.00769_source`, SHA-256

`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

It allows arbitrary complex dyadic coefficients, assumes only reciprocal coprimality `(m,n)=1`, is uniform for every nonzero real phase parameter `vartheta`, and does not average the Goldbach target. Thus `vartheta=±N/g` is legal pointwise for fixed adversarial `N`.

After restoring the Poisson prefactor and coefficient norms, one oriented Route125 term has the hostile-certified exponents

\[
\boxed{
E_1(\alpha,c)
=\frac7{10}(\alpha+c)
 +\frac14\max(\alpha,c)+\frac3{20},}
\tag{13}
\]

\[
\boxed{
E_2(\alpha,c)
=\frac78(\alpha+c)
 +\frac18\max(\alpha,c).}
\tag{14}
\]

If

\[
\alpha+c<1
\]

by fixed margin, all nonzero frequencies are rapidly negligible. Otherwise Bettin–Chandee gives a power saving exactly inside

\[
E_1<1,\qquad E_2<1.
\tag{15}
\]

For `alpha>=1/2`, the relevant first-term boundaries are

\[
\boxed{14\alpha+19c<17\qquad(c\ge\alpha),}
\tag{16}
\]

\[
\boxed{19\alpha+14c<17\qquad(c\le\alpha),}
\tag{17}
\]

with second-term inequalities

\[
7\alpha+8c<8,\qquad 8\alpha+7c<8,
\]

respectively. Near the H5 wall, (16)–(17) are binding.

At `alpha=1/2`, (16) is precisely

\[
c<10/19.
\]

At `c=10/19`,

\[
E_1=1,\qquad E_2=293/304.
\]

---

## 4. Exact pairwise asymmetric polygon

For an unordered central divisor pair write

\[
C=N^\beta,\qquad S=N^{1-\beta}.
\]

Because both placements occur in (1), ordinary Poisson + Bettin–Chandee controls the **whole pair** only if both coefficient exponents `beta` and `1-beta` lie in the individual rapid/BC good region.

In the Route111/H5 range `alpha>=1/2`, the exact nonempty pairwise region is

\[
\boxed{1-\tau(\alpha)<\beta<\tau(\alpha),}
\tag{18}
\]

where

\[
\boxed{
\tau(\alpha)=
\begin{cases}
\dfrac{17-14\alpha}{19},
&\dfrac12\le\alpha\le\dfrac{17}{33},\\[6pt]
\dfrac{17-19\alpha}{14},
&\dfrac{17}{33}\le\alpha<\dfrac{10}{19}.
\end{cases}}
\tag{19}
\]

Equivalently,

\[
\boxed{
\frac{2+14\alpha}{19}<\beta<\frac{17-14\alpha}{19}
\quad
\left(\frac12\le\alpha\le\frac{17}{33}\right),}
\tag{20}
\]

and

\[
\boxed{
\frac{19\alpha-3}{14}<\beta<\frac{17-19\alpha}{14}
\quad
\left(\frac{17}{33}\le\alpha<\frac{10}{19}\right).}
\tag{21}
\]

Important exact slices are

\[
\boxed{
\alpha=\frac12:\qquad
\frac9{19}<\beta<\frac{10}{19},}
\tag{22}
\]

\[
\boxed{
\alpha=\frac{17}{33}:\qquad
\frac{16}{33}<\beta<\frac{17}{33}.}
\tag{23}
\]

At

\[
\alpha=10/19
\]

the wedge collapses at `beta=1/2`, with no fixed power margin. For `alpha>=10/19`, there is no central unordered divisor pair for which both ordered coefficient placements are covered by the current rapid-decay/Bettin–Chandee mechanism.

This is the requested exact exponent polygon.

It is a **no-go polygon**, not a new deletion beyond Route125: once `beta>=10/19` at `alpha=1/2`, the reflected orientation is easy but the standard `kappa(N^beta)` companion remains outside the strict BC region.

---

## 5. Zero mode, gcds, fixed target, and outer families

Route128/135 already hostile-certify

\[
Z^{(0)}(N)\ll_J N(\log N)^{-J}
\]

throughout the central/macroscopic lifted geometry. G339 finds no contradiction and does not re-open it. Reflecting the names of the two divisor factors gives the same zero-mode theorem.

The remaining bookkeeping causes no hidden positive-power loss:

- `g|N` and `g'|N` aggregate with divisor cost `N^{o(1)}`;
- `kappa(gc_0)` and `kappa(g's_1)` stay intact across their gcds;
- `|kappa(n)|<=tau(n)` gives the required `L^2` norm with only polylogarithmic/divisor losses;
- dyadic factor/additive-share decompositions, frequency signs, and frequency dyadic blocks cost `log(N)^{O(1)}`;
- the square `u=v` diagonal in (1) is `N^{1/2+o(1)}` up to logs and hence negligible;
- high Fourier frequencies are arbitrary-power small by smooth integration by parts;
- fixed `N` is never averaged; it appears only through `±N/g` in the theorem-facing phase.

No Cauchy-first, positive BDH, or termwise absolute-value replacement of the signed master coefficient is used.

---

## 6. Reusable no-go lemma

> **Asymmetric Route125 switching lemma.** Let a central/macroscopic Route125 log-lift be written with `kappa=mu*mu`. For one oriented divisor term with arithmetic coefficient scale `C` and complementary smooth scale `S`, after exact gcd extraction the two ordinary Poisson choices have dual lengths `AC/(gY)` and `AC/(gX)` and reciprocal phases related by elementary inverse reciprocity. Thus in central additive shares they have the same power exponent `alpha+c-1`, regardless of which physical smooth interval is longer. The reflected coefficient placement has exponent `alpha-c`, so at `alpha=1/2,c=10/19` its nonzero family vanishes with margin `N^{-1/38}`. Nevertheless the exact unordered divisor identity contains both `kappa(C)log S` and `kappa(S)log C`. Therefore a local orientation switch cannot replace the hard term. The whole unordered pair lies in the current rapid/BC region exactly in (18)–(21), which at `alpha=1/2` is `9/19<beta<10/19` and collapses at `alpha=10/19`.

A genuine continuation past this no-go must exploit the **paired arithmetic coefficient**

\[
\kappa(u)\log v+\kappa(v)\log u
\]

jointly before arbitrary-coefficient `L^2` compression, open the internal `mu*mu` structure without paying back its family size, or use a different pre-Poisson/distribution theorem. Merely choosing the longer smooth variable or reflecting the divisor lift does not suffice.

Route138’s pre-Poisson Maynard candidate is a separate possible mechanism for a factorable modulus subsector; it is not an asymmetric-Poisson exception to this lemma.

---

## 7. Exact checker and classification

`outputs/G339/asymmetric_orientation_check.py` verifies the convolution identity using formal prime-log vectors, the unordered-pair decomposition, the exact `10/19` / `9/19` switch, and representative rational slices of the polygon (18)–(21).

Checker output:

`G339 asymmetric orientation exact checks: PASS`

`alpha=1/2 pairwise BC/rapid band: 9/19 < beta < 10/19`

`switch: beta=10/19 => reflected exponent 1-beta=9/19 and H_ref=N^(-1/38)`

`pairwise wedge collapses at alpha=10/19, beta=1/2`

Final classification:

- Route125 zero mode: **HOSTILE-CERTIFIED / accepted**.
- All four ordinary Poisson frequency lengths and phases: **derived exactly**.
- “Poisson the physically longer variable gives a shorter central dual power”: **refuted**.
- Reflected factor placement becomes frequency-free at the `10/19` wall: **proved exact**.
- Local per-dyadic favorable-placement replacement: **illegal by exact convolution pairing**.
- Exact pairwise asymmetric rapid/BC polygon: **proved / finite-exact checked**.
- Extension of Route125 past `10/19` from asymmetric ordinary Poisson alone: **NO**.
- Goldbach conjecture: **OPEN**.
