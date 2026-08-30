# G303 RESULT — swapping the Route125 Poisson direction does not cross the beta=10/19 barrier

Date: 2026-08-30  
Durable child: `goldbach-g303-260830`  
Logical session: `s_beec0b7b2a22652bb5162dfb`

## Verdict

**Negative certificate / invariant exponent barrier for the tested Route125 architecture.**

Start from the Route125 logarithmic lift of a smooth dyadic fixed-target block,

\[
\mathcal C(N)
=-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f),
\qquad \kappa=\mu*\mu,
\tag{G303.1}
\]

with

\[
a\asymp A,\quad b\asymp B,\quad m\asymp M,\quad f\asymp F,
\qquad AB\asymp N,\quad MF\asymp N
\tag{G303.2}
\]

up to fixed powers of `log N` in the central region. Put

\[
g=(a,m),\qquad a=ga_0,\quad m=gm_0,\quad N=gN_0,
\qquad (a_0,m_0)=1.
\tag{G303.3}
\]

The exact reduced equation is

\[
a_0b+m_0f=N_0.
\tag{G303.4}
\]

The first obstruction is geometric and exact: the solutions of (G303.4) form **one rank-one lattice**,

\[
\boxed{
b=b_*+m_0t,\qquad f=f_*-a_0t,\qquad t\in\mathbb Z.}
\tag{G303.5}
\]

Consequently the two apparently different Poisson choices have the same physical lattice length and the same dual length:

\[
T_b\asymp \frac B{m_0}\asymp\frac{gN}{AM},
\qquad
T_f\asymp \frac F{a_0}\asymp\frac{gN}{AM},
\tag{G303.6}
\]

and hence

\[
\boxed{
H_b\asymp\frac{m_0}{B}
\asymp H_f\asymp\frac{a_0}{F}
\asymp\frac{AM}{gN}.}
\tag{G303.7}
\]

Poisson in `f` gives Route125's phase

\[
e\!\left(N_0h\frac{\overline{m_0}}{a_0}\right),
\tag{G303.8}
\]

whereas Poisson in `b` gives

\[
e\!\left(N_0h\frac{\overline{a_0}}{m_0}\right).
\tag{G303.9}
\]

For coprime `a_0,m_0`, elementary reciprocity gives

\[
\frac{\overline{m_0}}{a_0}
+\frac{\overline{a_0}}{m_0}
\equiv \frac1{a_0m_0}\pmod 1,
\tag{G303.10}
\]

so after changing `h` to `-h`, (G303.8) and (G303.9) differ only by

\[
e\!\left(\frac{N_0h}{a_0m_0}\right),
\tag{G303.11}
\]

a smooth reciprocity perturbation of exactly the kind already allowed in Bettin--Chandee Remark 1. Thus swapping `b` and `f` does not create a new reciprocal family; it is the same one-dimensional Fourier transform in different coordinates.

After the same finite smooth/logarithmic separation used in Route125, applying Bettin--Chandee Theorem 1 to the `b`-Poisson form simply exchanges the two reciprocal side lengths `A/g` and `M/g`. The theorem itself is symmetric in those lengths. The complete nonzero-frequency exponents therefore remain

\[
\boxed{
E_1(\alpha,\beta)
=\frac7{10}(\alpha+\beta)
+\frac14\max(\alpha,\beta)+\frac3{20},}
\tag{G303.12}
\]

\[
\boxed{
E_2(\alpha,\beta)
=\frac78(\alpha+\beta)
+\frac18\max(\alpha,\beta),}
\tag{G303.13}
\]

where `A=N^alpha`, `M=N^beta` up to logarithms. At `alpha=1/2`, `beta>=1/2`,

\[
E_1=\frac12+\frac{19}{20}\beta,
\qquad
E_2=\frac7{16}+\beta.
\tag{G303.14}
\]

Hence

\[
\boxed{E_1<1\iff \beta<\frac{10}{19}.}
\tag{G303.15}
\]

At `beta=10/19`, `E_1=1` exactly while `E_2<1`. **Poisson in `b` therefore gives no extension whatsoever past the Route125 boundary.**

I also tested two plausible asymmetric repairs. Wright's 2026 Theorem 2.1 with `R=1`, used in the swapped orientation, is slightly weaker: its five terms give the thresholds

\[
\frac47,\quad\frac59,\quad\frac{17}{32},\quad
\boxed{\frac{21}{40}},\quad\frac6{11},
\tag{G303.16}
\]

so it binds at `beta<21/40=0.525`, below `10/19=0.526315...`. Expanding `kappa(m)=sum_{rs=m}mu(r)mu(s)` and trying to use one factor `r=N^rho` as Wright's fixed denominator factor also fails after the mandatory outer `r`-family is restored: relative to `rho=0`, the five power exponents increase by

\[
\boxed{
\frac58\rho,\quad\frac12\rho,\quad\frac12\rho,
\quad\frac7{20}\rho,\quad\frac18\rho.}
\tag{G303.17}
\]

Every slope is positive. Thus the best member of this entire fixed-factor family is `rho=0`, namely the already-tested `R=1` case.

Finally, a second ordinary Poisson transform in the other smooth variable cannot create another independent dual average: (G303.5) has only one free lattice coordinate. Once one Fourier-transforms that coordinate, transforming the other affine coordinate is Fourier inversion/reciprocity repackaging of the same `h` family. There is also no automorphic coefficient on `b` or `f` to which a separate Voronoi formula would attach a genuinely new dual family.

This does **not** prove that no future theorem can cross `10/19`. It proves that the proposed coordinate swaps, ordinary one- or two-stage Poisson/reciprocity, final Bettin--Chandee, and Wright's currently published fixed-factor theorem do not cross it while preserving all family counts. A successful continuation needs a genuinely stronger incomplete reciprocal-fraction theorem, extra arithmetic cancellation in `kappa` before positive norms, or a different transformation that increases the dimension of the theorem-facing averaging family.

Goldbach remains **OPEN**.

---

## Averaging source

The target `N` is fixed throughout. No average over Goldbach targets is used.

After the gcd split (G303.3), Poisson creates the frequency variable `h`. The Bettin--Chandee theorem-facing family is

\[
(h,a_0,m_0),
\tag{G303.18}
\]

with either reciprocal orientation:

- `f`-Poisson: inverse variable `m_0`, denominator `a_0`;
- `b`-Poisson: inverse variable `a_0`, denominator `m_0`.

The common frequency length is (G303.7). This is the only new long averaging family generated by ordinary Poisson because the underlying solution set has rank one.

For the attempted Wright fixed-factor refinement, one further writes

\[
m=rs,\qquad r\asymp N^\rho,\quad s\asymp N^{\beta-\rho},
\tag{G303.19}
\]

and **freezes `r` only inside one theorem call**. The full original sum still contains all such `r`; restoring that outer family costs `N^{rho+o(1)}` under the theorem's positive norm/absolute aggregation. That cost is included in (G303.17). No cancellation over `r` is claimed.

---

## Fixed-N audit

Fix an arbitrary sufficiently large even integer `N`. The reduced target is `N_0=N/g`, where necessarily `g|N`.

In both Poisson directions `N` appears only in the phase parameter

\[
\vartheta=\pm N/g
\tag{G303.20}
\]

and in smooth scale ratios. Bettin--Chandee Theorem 1 is uniform for every nonzero real `vartheta`; it does not average `vartheta`. Wright Theorem 2.1 likewise retains an explicit conductor factor depending on `vartheta` and does not require target averaging. Therefore the applications below are genuinely pointwise in fixed `N`.

For Bettin--Chandee, using (G303.7),

\[
\frac{|\vartheta|H}{(A/g)(M/g)}
\asymp 1,
\tag{G303.21}
\]

so the conductor is harmless in either orientation.

For the attempted Wright fixed-factor split `m=rs`, the residual denominator length is

\[
S=N^{\beta-\rho},
\tag{G303.22}
\]

while `r` becomes the fixed denominator factor `R=N^rho`. The conductor now satisfies

\[
1+\frac{|\vartheta|H}{A S}
\asymp 1+R\asymp R
\tag{G303.23}
\]

at power scale. This is one reason the fixed-factor trick cannot be treated as a free gain: shrinking the residual denominator makes the fixed target more expensive in the theorem's conductor.

The divisor aggregation over `g|N` costs only `N^{o(1)}`. The power exponent is worst at `g=1`; no hidden average over `g` is invoked.

---

## 1. Exact rank-one lattice and the Poisson-direction invariant

For fixed coprime `a_0,m_0`, choose one solution `(b_*,f_*)` of (G303.4). The difference of two solutions satisfies

\[
a_0\Delta b+m_0\Delta f=0.
\]

Coprimality forces

\[
\Delta b=m_0t,\qquad \Delta f=-a_0t,
\]

which proves (G303.5).

The `b` support gives

\[
|t|\ll B/m_0,
\]

while the `f` support gives

\[
|t|\ll F/a_0.
\]

Using `B\asymp N/A`, `F\asymp N/M`, `a_0\asymp A/g`, `m_0\asymp M/g`, both are

\[
\asymp gN/(AM).
\]

Thus there is no large-M/short-f advantage hidden in the fact that `b` is longer than `f`: when `M` grows, the modulus in the `b` progression grows by exactly the compensating factor.

Concretely at `A=N^{1/2}` and `M=N^beta`,

\[
B\asymp N^{1/2},\qquad F\asymp N^{1-\beta},
\]

but

\[
\frac{M}{B}\asymp\frac{A}{F}\asymp N^{\beta-1/2}.
\tag{G303.24}
\]

This is the invariant dual frequency exponent. The shortness of `f` and the largeness of the `b` modulus are the same phenomenon in the one-dimensional solution lattice.

---

## 2. Exact reciprocal relation between the two phases

From (G303.4), Poisson in `f` uses

\[
f\equiv N_0\overline{m_0}\pmod{a_0},
\]

while Poisson in `b` uses

\[
b\equiv N_0\overline{a_0}\pmod{m_0}.
\]

The standard modular-inverse reciprocity identity is (G303.10). Therefore

\[
e\!\left(N_0h\frac{\overline{m_0}}{a_0}\right)
=
e\!\left(-N_0h\frac{\overline{a_0}}{m_0}
ight)
 e\!\left(\frac{N_0h}{a_0m_0}\right).
\tag{G303.25}
\]

The last phase varies smoothly on a dyadic `(a_0,m_0,h)` box, and Bettin--Chandee Remark 1 is expressly designed to allow such a controlled perturbation. Thus even at the phase level the two choices are theorem-equivalent, not merely similar in length.

The task-local checker `exponent_reciprocity_check.py` verifies (G303.10) exactly for representative coprime pairs and verifies the rank-one difference law on finite examples.

---

## 3. Coefficient norms and complete Bettin--Chandee ledger

Route125's exact log lift gives

\[
\kappa=\mu*\mu,
\qquad |\kappa(n)|\le\tau(n).
\]

For fixed `g`, the arithmetic coefficient norms obey

\[
\|\mu(ga_0)\|_2\ll (A/g)^{1/2},
\tag{G303.26}
\]

\[
\|\kappa(gm_0)\|_2
\ll \tau(g)(M/g)^{1/2}L^{3/2},
\tag{G303.27}
\]

and a dyadic frequency block has

\[
\|c_h\|_2\ll H^{1/2}L^{O(1)}.
\tag{G303.28}
\]

The `b`-Poisson prefactor is

\[
\frac B{m_0}\asymp\frac{gN}{AM},
\tag{G303.29}
\]

identical at power scale to Route125's `f`-Poisson prefactor `F/a_0`.

The remaining smooth dependence of the Fourier transform can be separated on dyadic boxes by the same finite smooth/Mellin partition used in Route125. For the negative conclusion here, one may even grant this theorem-facing separation with no power loss: after it, the reciprocal side lengths are merely exchanged. Bettin--Chandee's final bound is symmetric through `(M+N)^{1/4}` and `(AN+AM)^{1/8}`, so the result is exactly (G303.12)--(G303.13).

At `alpha=1/2`, the ledger is

| beta | E1 | E2 | status |
|---|---:|---:|---|
| `1/2` | `39/40` | `15/16` | power saving |
| `10/19` | `1` | `293/304` | first term critical |
| `>10/19` | `>1` | may remain `<1` initially | no BC power saving |

No positive Cauchy/BDH step outside the cited theorem is used. The only sign loss is the `L^2` norm built into Bettin--Chandee itself, which is legal because its hypotheses allow arbitrary complex coefficient sequences.

---

## 4. Wright 2026 with R=1: swapped orientation is still worse

Wright's Theorem 2.1 (`BCimprovement`) is asymmetric before one takes the final Bettin--Chandee symmetrization. This makes it a natural candidate for the short-`f` task.

For `b`-Poisson, use Wright's notation as follows:

\[
M_W=A=N^\alpha,\qquad
N_W=M=N^\beta,\qquad
A_W=H=N^{\alpha+\beta-1},\qquad R=1.
\tag{G303.30}
\]

After multiplying the Poisson prefactor, the three coefficient norms, and Wright's theorem factor, the five bracket terms have exponents

\[
W_1=\alpha+\frac78\beta,
\tag{G303.31}
\]
\[
W_2=\frac34\alpha+\frac98\beta,
\tag{G303.32}
\]
\[
W_3=\frac{21\alpha+16\beta+1}{20},
\tag{G303.33}
\]
\[
W_4=\beta+\frac{13\alpha+3}{20},
\tag{G303.34}
\]
\[
W_5=\frac12\alpha+\frac{11}{8}\beta.
\tag{G303.35}
\]

At `alpha=1/2`, requiring each `<1` gives respectively

\[
\beta<\frac47,\quad
\beta<\frac59,\quad
\beta<\frac{17}{32},\quad
\beta<\frac{21}{40},\quad
\beta<\frac6{11}.
\]

The binding inequality is therefore

\[
\boxed{\beta<21/40.}
\tag{G303.36}
\]

This is slightly **inside** Route125's `10/19` region. For comparison, the original `f`-Poisson Wright orientation binds at `beta<11/21`, also inside the BC region. The task-local checker verifies both exact rational thresholds.

---

## 5. Exposing a kappa divisor as Wright's fixed factor does not help

The most tempting use of Wright's new feature is to open

\[
\kappa(m)=\sum_{rs=m}\mu(r)\mu(s)
\tag{G303.37}
\]

and, on a dyadic `r` block `r\asymp R=N^rho`, write the denominator as `m=rs`, treating `r` as Wright's fixed factor.

Let

\[
S=N^{\beta-\rho}.
\]

For one frozen `r`, the theorem-facing parameters are

\[
M_W=A,\qquad N_W=S,\qquad A_W=H,\qquad R_W=r.
\tag{G303.38}
\]

Wright requires `M_W\ll N_W^2`; where this fails the theorem is unavailable, not stronger. In the legal range the conductor is (G303.23).

The theorem is for one fixed `R`. The original convolution contains all `r` in its dyadic block. Restoring them without an additional signed theorem costs `R=N^{rho+o(1)}`. After including that family count, the five exponents are

\[
W_{1,R}=W_1+\frac58\rho,
\tag{G303.39}
\]
\[
W_{2,R}=W_2+\frac12\rho,
\tag{G303.40}
\]
\[
W_{3,R}=W_3+\frac12\rho,
\tag{G303.41}
\]
\[
W_{4,R}=W_4+\frac7{20}\rho,
\tag{G303.42}
\]
\[
W_{5,R}=W_5+\frac18\rho.
\tag{G303.43}
\]

All five `rho` coefficients are strictly positive. Therefore

\[
\boxed{
\text{within Wright Theorem 2.1 plus honest outer-family restoration,}
\quad R=1\text{ is optimal}.}
\tag{G303.44}
\]

This is the sharp first obstruction to the idea “use the convolution factor of `kappa` as Wright's fixed denominator factor.” The theorem's explicit fixed-factor gain is more than consumed by the fixed-target conductor and by restoring the family of possible fixed factors.

One could hope for cancellation in the signed outer `mu(r)` sum. That is a different theorem: Wright 2.1 does not average the fixed factor `R`, and ordinary positive Cauchy over `r` supplies no such signed gain. G303 therefore does not take that step.

---

## 6. Why two-stage Poisson/reciprocity is not a new averaging source

Equation (G303.5) is decisive. Once `(a_0,m_0)` is fixed, `b` and `f` are two affine coordinates on **one** integer parameter `t`.

A first Poisson transform diagonalizes this one lattice coordinate. Performing ordinary Poisson in the other affine coordinate afterward cannot produce an independent pair `(h_1,h_2)`: it is Fourier inversion after a linear change of coordinate, with the reciprocity factor (G303.11) bookkeeping the change of origin.

Likewise, neither `b` nor `f` carries Fourier coefficients of an automorphic form. Their post-lift weights are smooth/logarithmic. Thus there is no standard GL(2) Voronoi transformation here that would create a genuinely new dual arithmetic sequence. Calling the second Fourier change “Voronoi” does not alter the rank-one geometry.

A genuinely new two-stage mechanism would have to introduce another arithmetic summation variable before the first positive norm, not merely re-transform one of the two dependent smooth coordinates.

---

## 7. Route126 atom audit

G303 does **not** isolate ordinary `q` or slope `b` cells and then claim a uniform localized theorem. The entire calculation occurs inside one Route125 smooth dyadic block and addresses only its nonzero Poisson component.

This matters because Route126 records the exact no-free-lunch guardrail: ordinary `q` localization can isolate the selector `q=1` atom, and ordinary slope localization can isolate `b=2`, returning a fixed-target two-Möbius correlation.

The present negative result is compatible with that guardrail. In particular:

- no positive BDH or external Cauchy is used to replace the signed master core;
- no theorem uniform under arbitrary `b` localization is asserted;
- the Route125 zero mode remains untouched;
- the extreme `f=O(1)` region remains a fixed-target arithmetic correlation, not something made easy by swapping to the longer `b` coordinate.

---

## 8. Quantitative ledger

At `A=N^alpha`, `M=N^beta` in a central block:

| quantity | length / norm |
|---|---|
| `a` | `A=N^alpha` |
| `m` | `M=N^beta` |
| `b` | `B~N/A=N^(1-alpha)` |
| `f` | `F~N/M=N^(1-beta)` |
| gcd | `g|N`; total divisor cost `N^{o(1)}` |
| reduced reciprocal sides | `A/g`, `M/g` |
| rank-one physical length | `T~gN/(AM)` |
| either Poisson dual length | `H~AM/(gN)` |
| either Poisson prefactor | `~gN/(AM)` |
| `mu` L2 norm | `(A/g)^(1/2)` |
| `kappa` L2 norm | `tau(g)(M/g)^(1/2)L^(3/2)` |
| frequency L2 norm | `H^(1/2)L^{O(1)}` |
| target scale required | `o(N/L)` |

At `alpha=1/2`, the tested theorem boundaries are:

| method | off-zero beta range at fixed margin |
|---|---|
| Bettin--Chandee, Poisson in `f` | `beta<10/19` |
| Bettin--Chandee, Poisson in `b` | **same `beta<10/19`** |
| Wright 2.1, original `R=1` orientation | `beta<11/21` |
| Wright 2.1, swapped `R=1` orientation | `beta<21/40` |
| Wright with `r=N^rho` fixed-factor split and restored `r` family | never better than `rho=0` |
| second ordinary Poisson | no new independent dual dimension |

No family count with a positive power of `N` is omitted.

---

## 9. Primary-source ledger

### Bettin--Chandee — theorem actually used in the invariant comparison

**Sandro Bettin and Vorrapan Chandee**, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769.

Local primary TeX independently inspected from `literature/bettin_chandee_1502.00769_source`.

- exact result: **Theorem 1**, source label `thm:boundTri`, printed pp. 2--3;
- object:
  \[
  \sum_{a\sim A,m\sim M,n\sim N,(m,n)=1}
  \alpha_m\beta_n\nu_a e(\vartheta a\bar m/n);
  \]
- coefficients: arbitrary complex dyadic sequences, controlled by their `L^2` norms;
- coprimality: only `(m,n)=1` for the inverse;
- residue/primitivity: not an AP theorem; no primitive-character hypothesis;
- phase parameter: any `vartheta!=0`, with explicit conductor `(1+|vartheta|A/(MN))^{1/2}`;
- ranges: arbitrary positive dyadic side lengths; no balancing assumption in the theorem statement;
- averaging variable: the theorem averages the three displayed variables, not the Goldbach target;
- fixed-N legality: `vartheta=±N/g` is allowed pointwise;
- Remark 1: permits a controlled smooth perturbation. For the reciprocity correction `f_{h,vartheta}(x,y)=vartheta*h/(xy)`, its derivative condition holds with `X=|vartheta|H`; by (G303.21), `X/((A/g)(M/g))` is constant at power scale, so this costs no power of `N`;
- symmetry: the final bound contains `(M+N)^{1/4}` and `(AN+AM)^{1/8}`, and the source proof explicitly uses elementary reciprocity to obtain the opposite `M,N` orientation.

### Wright 2026 — theorem tested for an asymmetric/fixed-factor improvement

**Thomas Wright**, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177 (2026).

Local primary source independently inspected from `literature/wright_2604.25177_source`.

- exact result: **Theorem 2.1**, source label `BCimprovement`, in Section 2 `New Ideas`;
- object:
  \[
  \mathcal B(M,N,A;R)
  =\sum_{a,m,n,(m,nR)=1}
  \alpha_m\beta_n\nu_a
  e(\vartheta a\bar m/(nR));
  \]
- coefficients: arbitrary complex coefficient sequences in the theorem-facing variables, controlled by `L^2` norms;
- inverse condition: `(m,nR)=1`;
- fixed factor: `R` is fixed during a theorem call;
- hypotheses: `M\ll N^2` and `R\ll M^C` for a fixed large polynomial exponent `C`;
- target dependence: explicit conductor `(1+|vartheta|A/(MN))^{1/4}`; no target average is required;
- averaging variable: `a,m,n`; **not** the external fixed-factor family `R`;
- `R=1`: source explicitly says this recovers Bettin--Chandee equation (7.2);
- G303 audit: (G303.31)--(G303.44) restores both conductor and the external `r` family.

### Dong--Robles--Zeindler 2026 — current near-miss, not used

**Anji Dong, Nicolas Robles, Dirk Zeindler**, *Bilinear forms with Kloosterman fractions and applications*, arXiv:2601.00292.

This was checked because its abstract advertises a stronger arbitrary-coefficient reciprocal-fraction bound that would be directly relevant. Current arXiv/ADS metadata, checked 2026-08-30, carries the authors' correction that a missed `L^2` factor changes `L^5` to `L^7`; the comment states that the argument therefore “does not lead to an improved bound as claimed.” Consequently the advertised improvement is **not** imported into G303.

No theorem from this preprint is used as a premise of the result above.

---

## 10. Reusable statement

> **G303 Poisson-direction invariant / fixed-factor no-go.** Consider a central smooth dyadic Route125 log-lift block (G303.1), and assume only the finite smooth separation already required to put its nonzero Poisson frequencies into an arbitrary-coefficient reciprocal-fraction theorem. After `g=(a,m)`, the equation `a_0b+m_0f=N/g` has one rank-one lattice coordinate. Poisson in either smooth coordinate has physical length `gN/(AM)`, dual length `AM/(gN)`, and phases related by elementary reciprocal inversion. Hence Bettin--Chandee Theorem 1 gives exactly the same exponents in both directions. At `A=N^{1/2}`, its first term is critical exactly at `M=N^{10/19}`. Wright Theorem 2.1 gives no extension: `R=1` is already weaker in both orientations, and if a divisor `r=N^rho` of `kappa=mu*mu` is exposed as Wright's fixed denominator factor, restoring the full external `r` family raises each of the five power exponents by a strictly positive multiple of `rho`. A second ordinary Poisson transform of `b` or `f` cannot create another independent dual family because both are affine coordinates on the same rank-one lattice.

This statement is an **invariant barrier for the specified theorem architecture**, not an impossibility theorem for all future methods. It leaves open a theorem that simultaneously exploits signed cancellation in the `kappa` factorization, a stronger incomplete reciprocal-fraction estimate, or a transformation that introduces a genuinely new arithmetic averaging dimension.

---

## Classification

| Claim | G303 verdict |
|---|---|
| Poisson in `b` has a shorter dual range than Poisson in `f` for large `M` | **refuted exactly** |
| physical lattice lengths in the two coordinates differ at power scale | **refuted; both are `gN/(AM)`** |
| dual frequency length changes under the swap | **refuted; both are `AM/(gN)`** |
| two reciprocal phases are genuinely different theorem interfaces | **refuted; reciprocity relates them up to a smooth perturbation** |
| Bettin--Chandee final exponents change after swapping | **refuted** |
| swapped BC crosses `beta=10/19` at `alpha=1/2` | **no; critical exponent remains exactly `10/19`** |
| Wright `R=1` improves the swapped orientation | **no; binds at `21/40`** |
| opening `kappa` and using a fixed divisor as Wright's `R` gives a free gain | **refuted after full family/conductor restoration** |
| a second ordinary Poisson creates an independent second frequency family | **refuted by rank-one lattice geometry** |
| current Dong--Robles--Zeindler advertised improvement may be imported | **no; current author correction retracts the improved bound** |
| Route125 zero mode is solved here | **no** |
| some genuinely stronger signed/incomplete reciprocal theorem could cross the barrier | **open** |
| Goldbach conjecture | **OPEN** |

## Goldbach

**OPEN.** G303 supplies a negative theorem-interface certificate, not a Goldbach proof.
