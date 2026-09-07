# G1051 RESULT — centered shifted-character sampling covariance

Date: 2026-09-03 (+08:00)  
Durable child: `goldbach-g1051-260901`  
Logical session: `s_5085991c4505f69ee861a4cd`

## Verdict

\[
\boxed{\textbf{EXACT GAUSS-TWISTED DETERMINANT-COVARIANCE REDUCTION}}
\]

plus

\[
\boxed{\textbf{A PUBLISHED PRIME-MODULUS QUADRILINEAR THEOREM GIVES A REAL FIXED-SHIFT POWER SAVING,}}
\]

but

\[
\boxed{\textbf{THE ALL-SHIFT COVARIANCE REMAINS FIXED-POWER SUPERCRITICAL; ROUTE429-R IS OPEN.}}
\]

G1051 starts from G995's exact nonprincipal shifted-character matrix and G989's exact nonzero-frame recentering.  On a prime hard level `d=p`, the G995 shift autocorrelation can be factored one step further through the **balanced additive difference spectrum**.  This exposes the precise arithmetic object as a multiplicative character of the determinant

\[
 hp_1'-h'p_1.
\]

This is important because a current published theorem of Fouvry--Shparlinski--Xi (Rev. Mat. Iberoam. 41 (2025), Theorem 2.7) is genuinely shaped for arbitrary-weight quadrilinear sums

\[
\sum_{k,\ell,m,n}\alpha_{\ell,m}\beta_{k,n}\chi(ak\ell+bmn)
\]

modulo a prime.  With the optimal G1051 assignment

\[
(K,L,M,N)=(P,H,H,P),\qquad (a,b)=(1,-1),\qquad r=2,
\]

the theorem is legal throughout

\[
P=d^{\beta+o(1)},\qquad H=d^{2\beta-1+o(1)},\qquad \frac47<\beta<\frac7{12},
\]

and yields, for each fixed nonprincipal shift, a genuine power saving of size

\[
\boxed{H^{-3/4}=d^{-\frac34(2\beta-1)}}.
\]

However this is a **fixed-character** estimate.  G1051 needs covariance over essentially all nonprincipal shifts.  Restoring that shift family by the exact available `L^2` information consumes far more than the fixed-shift gain.  Even under the favorable unit-bounded physical normalization, the resulting bound is still larger than the Route429-R target by

\[
\boxed{d^{\,2\beta-3/4+o(1)}(\log P)^{3/2}},
\]

whose conductor exponent runs from

\[
\boxed{\frac{11}{28}\quad\text{to}\quad\frac5{12}}.
\]

So the Fouvry--Shparlinski--Xi theorem is a real and highly relevant new interface, but it does **not** close the shifted covariance.  The missing theorem must average the determinant character sums over the shift character, or correlate them directly with the physical second-prime character vector, before positivity.

The sharpest clean successor remains a mean-shift balanced determinant theorem, equivalently G989's balanced-energy theorem.  In particular, if `m` is the physical `(h,p_1)` support size and `E` its squared coefficient norm, then

\[
\boxed{
\sum_{k\ne0}|C_d^\circ(k)|^2
\ll E^2m^{1/2}d^{o(1)}
}
\]

would be more than sufficient throughout the M2 strip, with fixed conductor margin.  More generally an exponent `\alpha` in `E^2m^\alpha` is sufficient whenever

\[
\boxed{
\alpha<\frac{1-\beta}{3\beta-1},
}
\]

whose threshold decreases only from `3/5` to `5/9`.  Thus the desired `\alpha=1/2` scale has genuine slack.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting point and chronology

The target remains one fixed adversarial sufficiently large even integer `N`; no target averaging is introduced.

Positive project inputs used here are:

- G995 `RESULT.md`, SHA-256 `9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`;
- G989 `RESULT.md`, SHA-256 `70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9`;
- G933 `RESULT.md`, SHA-256 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- maintained Route429 frontier `synthesis/PARENT_ROUTE_429_M2_two_branch_wave37_frontier.md`, SHA-256 `69d7c4634165c8620565529f8ab1390a1876ef8c7edc9fbd3b81b932caeda9fc`.

The Route429-R packet is already inside the positive sampled second moment created by the earlier physical `p_2` Cauchy step.  G1051 does not attempt to reconstruct or reuse any Möbius, kappa, root-number or Buchstab sign already erased by positivity.

Write

\[
L=\log P,
\qquad
P=d^{\beta+o(1)},
\qquad
H=d^{2\beta-1+o(1)},
\qquad
\frac47<\beta<\frac7{12}.
\]

At power scale

\[
P^2=dH,
\qquad
m\asymp \frac{HP}{L},
\qquad
n\asymp \frac{P}{L},
\qquad
E\asymp \frac{HP}{L}.
\]

The density main is already power-smaller.  The live Route429-R problem is the centered sampling covariance / centered Gram operator.

---

## 2. Exact prime-modulus Gauss-twist factorization

This section works on a prime hard level `d=p`.  Put

\[
r=p-1.
\]

Let the physical frequency vector be

\[
A(x)=\sum_{u\in U}c_u e_p(ux),
\qquad
E=\sum_{u\in U}|c_u|^2,
\]

and define the additive difference correlation

\[
C(k)=\sum_{u-v\equiv k\,(p)}c_u\overline{c_v}.
\]

Following G989, for `k\ne0` subtract the exact nonzero-frame mean

\[
q_0=\frac{|\sum_uc_u|^2-E}{r},
\qquad
C^\circ(k)=C(k)-q_0.
\]

For a multiplicative character `\rho mod p`, define

\[
T(\rho)=\sum_{k\ne0}C^\circ(k)\overline{\rho(k)}.
\tag{1051.1}
\]

For `\rho\ne1`, the constant subtraction disappears by character orthogonality, so

\[
T(\rho)=\sum_{k\ne0}C(k)\overline{\rho(k)}.
\tag{1051.2}
\]

Let

\[
\tau(\rho)=\sum_{x\ne0}\rho(x)e_p(x)
\]

and retain G995's

\[
P_2(\rho)=\sum_{p_2\in\mathcal P_2}\rho(p_2),
\qquad
K(\rho)=\sum_\chi B(\chi)\overline{B(\rho\chi)}.
\]

A direct finite Fourier calculation gives, for every nonprincipal `\rho`,

\[
\boxed{K(\rho)=r\,\tau(\rho)\,T(\rho).}
\tag{1051.3}
\]

The convention for complex conjugates can move bars simultaneously between `\rho`, `\tau` and `T`; the invariant statement is the product identity above after one consistent Fourier convention.  `CHECKER.py` verifies the displayed convention exactly.

Since a nonprincipal Gauss sum modulo a prime has magnitude `\sqrt p`, define

\[
Q(\rho)=\frac{\tau(\rho)}{\sqrt p}P_2(\rho).
\tag{1051.4}
\]

Then G995's exact shifted-character covariance becomes

\[
\boxed{
\mathcal K_p
=\frac{\sqrt p}{r}
\sum_{\rho\ne1}Q(\rho)T(\rho).
}
\tag{1051.5}
\]

Thus the physical second-prime vector is merely rotated by unit Gauss phases.  No density is lost in passing from `P_2` to `Q`.

**Classification:** new proved exact prime-modulus identity.

---

## 3. Exact energies and the covariance angle

Prime-character orthogonality gives

\[
\boxed{
\sum_{\rho\ne1}|Q(\rho)|^2=rn-n^2.
}
\tag{1051.6}
\]

Multiplicative Parseval on `\mathbb F_p^\times` gives

\[
\boxed{
\sum_{\rho\ne1}|T(\rho)|^2
=r\sum_{k\ne0}|C^\circ(k)|^2.
}
\tag{1051.7}
\]

Put

\[
\mathcal E_{bal}:=\sum_{k\ne0}|C^\circ(k)|^2.
\]

Then Cauchy in the **already centered shift variable** gives exactly

\[
\boxed{
|\mathcal K_p|^2
\le
p\left(n-\frac{n^2}{r}\right)\mathcal E_{bal}.
}
\tag{1051.8}
\]

This is the G989 balanced-energy criterion in multiplicative-shift coordinates.

More precisely, let

\[
\operatorname{corr}(Q,T)
=
\frac{|\sum_{\rho\ne1}Q(\rho)T(\rho)|}
{(\sum|Q|^2)^{1/2}(\sum|T|^2)^{1/2}}.
\]

Then

\[
\boxed{
|\mathcal K_p|
=
\operatorname{corr}(Q,T)
\sqrt{p\left(n-\frac{n^2}{r}\right)\mathcal E_{bal}}.
}
\tag{1051.9}
\]

Equation (1051.9) separates two genuinely different possible mechanisms:

1. small balanced determinant energy `\mathcal E_{bal}`;
2. directional anticorrelation between the physical prime vector `Q` and the determinant spectrum `T`.

If one uses only the generic convolution bound `\mathcal E_{bal}\ll mE^2`, then the full Route429-R target

\[
|\mathcal K_p|\ll \frac{pE}{L^2}
\]

would follow from the angular theorem

\[
\boxed{
\operatorname{corr}(Q,T)\ll \frac1{HL}
}
\tag{1051.ANG}
\]

up to fixed legal polylogarithmic factors.  This is another exact successor formulation: it asks for covariance, not a smaller same-character positive moment.

**Classification:** new proved exact energy/angle formulation; angular bound OPEN.

---

## 4. How strong does balanced energy actually need to be?

From (1051.8), a sufficient full-second-log estimate is

\[
\boxed{
\mathcal E_{bal}
\ll
\frac{pE^2}{(n-n^2/r)L^4}.
}
\tag{1051.10}
\]

Since `n=o(p)`, this agrees at power/log scale with G989's

\[
\mathcal E_{bal}\ll \frac{pE^2}{nL^4}.
\]

Suppose instead that one can prove an incidence-style estimate

\[
\mathcal E_{bal}
\ll E^2m^\alpha d^{o(1)}.
\tag{1051.11}
\]

Using

\[
m=d^{3\beta-1+o(1)},\qquad n=d^{\beta+o(1)}
\]

at power scale, (1051.11) implies (1051.10) whenever

\[
\alpha(3\beta-1)+\beta-1<0.
\]

Therefore the exact exponent threshold is

\[
\boxed{
\alpha<\frac{1-\beta}{3\beta-1}.
}
\tag{1051.12}
\]

Across the strict M2 strip this threshold is

\[
\frac35\quad\text{at }\beta=\frac47,
\qquad
\frac59\quad\text{at }\beta=\frac7{12}.
\]

Hence the particularly natural balanced-energy scale

\[
\boxed{
\mathcal E_{bal}\ll E^2m^{1/2}d^{o(1)}
}
\tag{1051.BE1/2}
\]

has fixed power slack everywhere.  After taking the covariance square root, the spare conductor exponent is

\[
\frac{3-5\beta}{4},
\]

namely `1/28` at `4/7` and `1/48` at `7/12`, before logarithms.

This quantifies the target much more sharply than asking vaguely for a fourth or sixth moment: a balanced difference-energy theorem only slightly better than `m^{5/2}` is already enough.

**Classification:** new proved exponent ledger; theorem (1051.BE1/2) OPEN.

---

## 5. Determinant expansion of one shifted character

On the exact injective unit layer,

\[
u=C_hp_1^{-1}\pmod p,
\]

with the harmless fixed unit suppressed.  For distinct physical pairs `(h,p_1)\ne(h',p_1')`,

\[
u-v
\equiv
C\frac{hp_1'-h'p_1}{p_1p_1'}\pmod p.
\]

Because G867 injectivity excludes a zero difference for distinct physical pairs, and because a multiplicative character is extended by zero at zero, the diagonal may be included harmlessly.  Absorbing all factors depending only on `p_1,p_1'` into the prime-pair weight gives

\[
\boxed{
T(\rho)
=
\sum_{h,h'}\sum_{p_1,p_1'}
\alpha_{h,h'}\beta_{p_1',p_1}
\chi(hp_1'-h'p_1),
}
\tag{1051.13}
\]

for a suitable nonprincipal `\chi` equal to `\rho` or `\bar\rho` according to the Fourier convention.  The exact physical coefficients are factorable:

\[
\alpha_{h,h'}=a_h\overline{a_{h'}},
\]

while `\beta` contains `b(p_1)\overline{b(p_1')}` and unit character phases.

Thus one fixed G1051 shift is literally an arbitrary-pair-weight **determinant character sum**.

**Classification:** new proved exact prime-modulus factorization.

---

## 6. Primary-source theorem audit: Fouvry--Shparlinski--Xi

Primary/current source read directly:

Étienne Fouvry, Igor E. Shparlinski, Ping Xi, *Estimates for trilinear and quadrilinear character sums*, Rev. Mat. Iberoam. 41 (2025), no. 5, 1925--1956, DOI `10.4171/RMI/1530`, Theorem 2.7.  EMS Press article page and final open PDF were checked on 2026-09-03.  The paper is listed as published by EMS Press and on the authors' current publication pages.  A targeted correction/corrigendum/erratum search located no correction or withdrawal.

The source defines

\[
Q(\alpha,\beta)
=
\sum_{k\le K}\sum_{\ell\le L}\sum_{m\le M}\sum_{n\le N}
\alpha_{\ell,m}\beta_{k,n}\chi(ak\ell+bmn)
\]

for a nontrivial multiplicative character modulo a **large prime** `p`, with arbitrary complex pair weights.  Theorem 2.7 supplies

\[
|Q(\alpha,\beta)|
\le
\|\alpha\|_\infty\|\beta\|_2
LM(KN)^{1/2}p^{o(1)}\Delta_3,
\tag{1051.14}
\]

for integers `r\ge2`, provided `K,N>4p^{1/r}`, with the explicit `\Delta_3` given in the source.

The arbitrary pair-weight formulation is crucial: prime indicators, dyadic support and the exact factorable masks can be inserted by zeroing weights outside the physical cells.  The source is therefore genuinely compatible with (1051.13) on a prime hard level.

### Optimal G1051 assignment

Do **not** assign one `(h,p)` pair to each source weight.  The better assignment groups equal-scale variables:

\[
\boxed{
K=N=P,\qquad L=M=H,\qquad a=1,\quad b=-1,\qquad r=2.
}
\tag{1051.15}
\]

Then the source pair `\beta_{k,n}` carries the two physical prime variables, so in prime-indicator normalization

\[
\|\beta\|_2
\asymp \sum_{p\asymp P}|b(p)|^2
\asymp \frac P L,
\]

whereas `\|\alpha\|_\infty` is only the squared `h` coefficient sup norm.

The theorem's length condition is legal because

\[
P=d^{\beta+o(1)}>d^{1/2+\varepsilon}
\]

on every compact strict M2 cell.  Also

\[
\mathcal L_2=KL+MN\asymp HP,
\]

and throughout `\beta\le7/12`,

\[
(HP)^2=d^{6\beta-2+o(1)}\le d^{3/2+o(1)}.
\]

Substituting `r=2` into the source's explicit `\Delta_3` gives

\[
\boxed{
\Delta_3\ll H^{-3/4}d^{o(1)}.
}
\tag{1051.16}
\]

Indeed the first and third terms are both `d^{1/4}(HP)^{-1/2}=H^{-3/4}` using `P^2=dH`; the remaining terms are smaller (`d^{1/4}/P`, `H^{-1}`, `d^{-1/2}`).

Consequently, under the favorable unit-bounded `h` normalization,

\[
\boxed{
|T(\rho)|
\ll
\frac{H^{5/4}P^2}{L}d^{o(1)}
}
\tag{1051.FSX}
\]

for each fixed nonprincipal character on a prime hard level.

Compared with the naive physical four-variable count

\[
\asymp \frac{H^2P^2}{L^2},
\]

this is a genuine fixed-power saving, with ratio

\[
L H^{-3/4}.
\]

So the source theorem is not irrelevant or too short-range: it really sees the determinant and really saves a conductor power for every fixed shift.

**Classification:** literature theorem applied positively on the stated prime-modulus slice.

---

## 7. Why the published fixed-shift saving still does not close covariance

The live quantity is not one `T(\rho)`.  It is the full inner product (1051.5).

Using only the exact physical energy (1051.6) and (1051.FSX),

\[
|\mathcal K_p|
\le
\sqrt{pn}\,\max_{\rho\ne1}|T(\rho)|.
\tag{1051.17}
\]

At the favorable physical scale

\[
n\asymp P/L,
\qquad
E\asymp HP/L,
\]

comparison of (1051.17) with the full Route429-R target

\[
\frac{pE}{L^2}
\]

gives the ratio

\[
\boxed{
\frac{\text{FSX-restored bound}}{pE/L^2}
\gg_{m power}
 d^{\,2\beta-3/4+o(1)}L^{3/2}.
}
\tag{1051.18}
\]

The conductor excess is

\[
2\beta-\frac34,
\]

which equals

\[
\boxed{\frac{11}{28}}
\quad\text{at }\beta=\frac47,
\qquad
\boxed{\frac5{12}}
\quad\text{at }\beta=\frac7{12}.
\]

This is a large fixed-power gap, not a missing logarithm.

The structural reason is clear.  Theorem 2.7 is a theorem for **one fixed multiplicative character**.  Route429-R needs a covariance theorem across the whole nonprincipal shift family, weighted by the physical second-prime spectrum.  Paying that family only after the pointwise theorem loses the gain.

In fact, squaring the fixed-shift bound and then summing trivially over all shifts does not even improve the generic balanced-energy estimate at the required scale.  The theorem therefore cannot be promoted into (1051.10) by a black-box Cauchy/maximum argument.

This is the exact shifted-character analogue of the earlier warning that a pointwise reciprocal-prime theorem can be strong locally but fail after the full correlation family is restored.

**Classification:** new proved scale obstruction for black-box pointwise use of FSX Theorem 2.7.

---

## 8. Composite squarefree levels: a second interface obstruction

The actual Route429 hard level is a general rough squarefree `d`, not necessarily prime.  Fouvry--Shparlinski--Xi Theorem 2.7 is stated for a prime modulus.

One cannot simply choose a prime factor `q|d` and absorb the remaining local character factors into `\alpha_{h,h'}` and `\beta_{p',p}`.  If

\[
\rho=\prod_{q|d}\rho_q,
\]

then after isolating one component `\rho_{q_0}(hp'-h'p)`, the residual factor

\[
\prod_{q\ne q_0}\rho_q(hp'-h'p)
\]

still depends jointly on all four variables through the determinant.  It is not, in general, a product of a `(h,h')` weight and a `(p',p)` weight.  Thus the arbitrary **pair** weights in Theorem 2.7 do not automatically legalize CRT descent.

A composite-modulus determinant theorem or a genuinely vector-valued local-to-global argument would still be needed.

This obstruction is secondary for the present verdict, because even on the prime slice the fixed-shift theorem misses the covariance target by the fixed power (1051.18).

**Classification:** theorem-interface obstruction; no claim that a composite analogue is impossible.

---

## 9. Weakest useful successor theorem

G1051 isolates three equivalent or nested ways to attack the actual missing object.

### A. Mean-shift determinant energy

Prove directly

\[
\boxed{
\sum_{\rho\ne1}|T(\rho)|^2
\ll
\frac{r p E^2}{(n-n^2/r)L^4}.
}
\tag{1051.MS}
\]

By (1051.7), this is equivalent up to the exact `r` factor to the balanced energy criterion (1051.10).  Unlike FSX Theorem 2.7, it gains **after averaging over the shift character**.

### B. Incidence-strength balanced energy

A stronger but very clean target is

\[
\boxed{
\mathcal E_{bal}\ll E^2m^{1/2}d^{o(1)}.
}
\]

It has fixed power slack `d^{-1/28}` to `d^{-1/48}` after the covariance square root, before any fixed logarithmic restoration.

### C. Direct prime/determinant angular covariance

Without improving the generic energy, prove

\[
\boxed{
\operatorname{corr}(Q,T)\ll (HL)^{-1}
}
\]

or the same with enough extra negative logarithm to pay the declared fixed Route429 restoration budget.

This formulation is the most literal version of the G1051 objective: the physical prime vector must be nearly orthogonal to the balanced determinant spectrum.

No frozen project theorem and no primary theorem audited here proves A, B or C for every hard rough squarefree level.

---

## 10. Finite and symbolic diagnostics

`outputs/G1051/CHECKER.py` verifies on a prime toy modulus:

- G995 shifted-character covariance;
- the Gauss-twist form (1051.5);
- vanishing of the principal balanced determinant coefficient;
- Parseval (1051.7);
- factorization `K(\rho)=r\tau(\rho)T(\rho)`;
- the Hilbert--Schmidt/balanced-energy identity;
- exact physical `Q` energy;
- the covariance-angle formula (1051.9);
- the exponent threshold (1051.12);
- the `\alpha=1/2` power margin;
- the Fouvry--Shparlinski--Xi `r=2` fixed-shift saving `3(2\beta-1)/4`;
- the restored covariance excess `2\beta-3/4`, equal to `11/28` and `5/12` at the formal endpoints.

The recorded run ends with

```text
G1051_SHIFTED_COVARIANCE_DIAGNOSTICS_PASS
```

Finite computation is diagnostic only.  The promoted identities are proved by finite-group orthogonality and exact exponent algebra; the FSX estimate is literature-dependent on the prime slice.

---

## 11. Claim ledger

| Claim | G1051 status |
|---|---|
| G995 nonprincipal shifted-character matrix | frozen/hash-valid input |
| G989 nonzero-frame balanced recentering | frozen/hash-valid input |
| prime-modulus factorization `K=r tau T` | **NEW PROVED LEMMA** |
| Gauss-rotated physical vector formula (1051.5) | **NEW PROVED LEMMA** |
| exact `Q` and `T` energies | **NEW PROVED LEMMAS** |
| exact covariance-angle formula | **NEW PROVED LEMMA** |
| `E^2m^alpha` sufficiency threshold `alpha<(1-beta)/(3beta-1)` | **NEW PROVED SCALE CRITERION** |
| `alpha=1/2` balanced energy suffices with fixed power slack | **NEW PROVED SUFFICIENT CRITERION** |
| one fixed shift is a determinant character sum | **NEW PROVED FACTORIZATION** |
| FSX Theorem 2.7 legally applies to prime hard levels with `(K,L,M,N)=(P,H,H,P)`, `r=2` | **LITERATURE-DEPENDENT POSITIVE INPUT** |
| FSX gives fixed-shift `H^{-3/4}` saving | **PROVED CONSEQUENCE OF SOURCE THEOREM** |
| black-box fixed-shift FSX closes Route429-R | **NO; REFUTED BY EXPONENT LEDGER** |
| FSX theorem already covers general rough squarefree `d` | **NO** |
| mean-shift determinant theorem (1051.MS) | **OPEN SUCCESSOR** |
| balanced `E^2m^{1/2}` theorem for actual physical set | **OPEN SUCCESSOR** |
| angular covariance `(HL)^{-1}` | **OPEN SUCCESSOR** |
| Route429-R closed | **NO / OPEN** |
| M2 closed | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing conclusion

G1051 sharpens the shifted-character route in two directions.

First, the G995 matrix is not merely an abstract cross-character autocorrelation.  On a prime level it factors exactly into a Gauss phase times the multiplicative transform of G989's **balanced additive difference spectrum**.  Expanded in the physical variables, one shift is the determinant character sum

\[
\chi(hp'-h'p).
\]

Second, there really is a current published quadrilinear theorem adapted to that determinant.  Fouvry--Shparlinski--Xi Theorem 2.7, with the non-obvious assignment `K=N=P`, `L=M=H`, gives a true `H^{-3/4}` fixed-shift power saving throughout the M2 range.

But this does not survive restoration of the full shift family.  The resulting covariance is still supercritical by `d^{11/28}` to `d^{5/12}` before logs.  The missing theorem therefore cannot be another pointwise fixed-character estimate of comparable strength.  It must control the **mean over shifts**, the **balanced determinant energy**, or the **angle with the physical second-prime character vector** before positivity.

The clean quantitative target is now narrow:

\[
\mathcal E_{bal}\ll E^2m^{1/2}d^{o(1)}
\]

would already suffice with fixed power margin, and in general any exponent

\[
\alpha<\frac{1-\beta}{3\beta-1}
\]

works.

\[
\boxed{\textbf{G1051: exact determinant-covariance reduction + genuine fixed-shift literature saving + all-shift fixed-power obstruction.}}
\]

\[
\boxed{\textbf{Route429-R, M2 and binary Goldbach remain OPEN.}}
\]
