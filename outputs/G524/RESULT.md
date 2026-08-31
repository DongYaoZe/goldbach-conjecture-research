# G524 RESULT — blind hostile duplicate of the G510 MPSSh tensor polygon

Date: 2026-08-31  
Durable child: `goldbach-g524-260831`  
Logical session: `s_40bfc32f5bea902ac86d3f9a`

## Executive verdict

**HOSTILE PASS, after one blind-provisional repair.**

G524 independently reconstructs the Macourt–Petridis–Shkredov–Shparlinski 2020 attachment to the G489 three-split tensor block and confirms the G510 component polygon

\[
\boxed{68\beta+69\rho<39}
\]

with the strict witness

\[
\boxed{
(\beta,\rho)=\left(\frac{113}{200},\frac1{200}\right).
}
\]

At that witness the explicit fixed `N`-exponent surplus after paying the certified Route200 direct deficit is

\[
\boxed{\frac{47}{31200}>0.}
\]

Thus the component has a genuine factor

\[
N^{-47/31200+o(1)},
\]

and, for sufficiently large fixed adversarial `N`, any smaller fixed power such as `N^{-47/62400}` may be reserved.

The blind provisional initially **rejected** this witness because it used only the weaker generic shifted-reciprocal energy estimate recorded later in the MPSSh paper. That rejection is itself refuted after a primary-source check of Bourgain–Garaev Lemma 12: the actual G489 theorem set is an **inverse of one translated interval**, not a general externally shifted reciprocal set. For such a set,

\[
E^\times(I^{-1})=E^\times(I),
\]

and if `|I|=K` with `K^2<p`, Lemma 12 gives

\[
\boxed{E^\times(I^{-1})\le K^{2+o(1)}.}
\]

The condition `K^2<p` holds with a fixed positive power margin throughout the inherited G489 physical strip. This removes the spurious extra branch in the provisional and restores exactly the G510 exponent.

Therefore the G510 MPSSh statement should be promoted from a one-child candidate to a **hostile-duplicated component theorem**, subject to the same component-versus-whole restrictions. It does **not** delete the whole grouped Vaughan-B/U1 packet and does not prove Goldbach.

Goldbach remains **OPEN**.

---

## 1. Blindness and comparison status

The G524 task explicitly forbade reading G510 RESULT/TRACE, Route222/227, or G510-derived synthesis before freezing an independent provisional.

That fence was obeyed. Before unblinding, G524 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G524.md`;
- certified `outputs/G489/RESULT.md` and `TRACE.md`;
- certified `outputs/G505/RESULT.md` and `TRACE.md`;
- `PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`;
- the primary MPSSh 2020 TeX source.

The blind derivation was frozen read-only as

`outputs/G524/PROVISIONAL.md`

with SHA-256

`4a4929c166b0a7dcec5b07e543241e9ca77408532e451f5d751f36f2db60a10f`.

Only after that freeze were G510 and Route222/227 opened.

The provisional made one substantive mistake: it used the MPSSh paper's weaker generic energy estimate for sets of the form `I^{-1}+a`, which has two terms, instead of proving the stronger energy bound available for the special G489 set `I^{-1}`. The final result repairs that mistake from a primary Bourgain–Garaev source, independently of G510's prose.

---

## 2. Certified starting geometry

Use the G489/G505 hostile-certified full three-variable tensor split on the nonzero balanced Type-III component:

\[
q=pr\asymp N^{1/2},
\qquad
p=N^{1/2-\rho+o(1)}\text{ prime},
\qquad
r=N^{\rho+o(1)},
\]

\[
\frac9{16}<\beta<\frac7{12},
\qquad
0\le\rho\le\lambda:=2\beta-1,
\]

and

\[
d,\ell,k\asymp T=N^{\beta/3}.
\]

The primitive squarefree reciprocal block has schematic phase

\[
 e_{pr}\!\left(K_0\overline{d\ell k}\right)
\]

with the inherited signed/unary Type-III coefficients. The target `N` is fixed throughout.

Split all three variables modulo the full residual `r`:

\[
d=a_1+rm_1,
\qquad
\ell=a_2+rm_2,
\qquad
k=a_3+rm_3.
\]

For one reduced residue triple, the residual `r`-phase is constant. Modulo the giant prime `p`, after putting

\[
y_i=m_i+a_i r^{-1}\pmod p,
\]

the phase is exactly

\[
 e_p\!\left(A\overline{y_1}\overline{y_2}\overline{y_3}\right)
\tag{2.1}
\]

for a nonzero unit `A` on the ordinary material-frequency sector.

Every quotient interval has length

\[
\boxed{
K:=T/r=N^{\beta/3-\rho+o(1)}.
}
\tag{2.2}
\]

The G489/G505 range guarantees `K=N^{c+o(1)}` with fixed `c>0`; at the hostile top `beta=7/12,rho=1/6`, one still has `c=1/36`.

---

## 3. Exact map to MPSSh Theorem 6.1

The primary source is:

S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, SIAM J. Discrete Math. 34 (2020), 2124–2136, arXiv:2003.03493.

Its Theorem 6.1 first part states, for arbitrary finite sets `X,Y,Z` in `F_p`, arbitrary bounded **unary** weights, and `Y<=p^(1/2)`,

\[
|S(\mathcal X,\mathcal Y,\mathcal Z)|
\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}
E^\times(\mathcal Z)^{1/8},
\tag{3.1}
\]

where

\[
S=\sum_{x\in\mathcal X}\sum_{y\in\mathcal Y}\sum_{z\in\mathcal Z}
\alpha_x\beta_y\gamma_z e_p(xyz).
\]

For a fixed G489 residue triple define

\[
\mathcal I_i=\{y_i\},
\qquad
\mathcal Z_i=\mathcal I_i^{-1}.
\]

Up to at most a constant number of wrap/zero splits, each `I_i` is a translated interval of length `K` in `F_p^*`. Equation (2.1) is mapped to (3.1) by taking two sets as inverse intervals and multiplying the third set by the fixed unit `A`. Cardinalities stay `K`; the multiplicative-energy set can be chosen to be an unscaled inverse interval.

### Unary coefficient audit

The theorem's coefficient interface is literal:

- `mu(d)` restricted to one residue class is unary and bounded;
- `Lambda(ell)` becomes bounded after division by `log(2T)`, costing only a logarithm;
- the third Type-III coefficient and separate smooth cutoffs remain unary and divisor/log bounded, hence normalizable at `N^{o(1)}` cost;
- the residual CRT phase is constant on a full three-split residue triple;
- unit masks are unary restrictions.

No Möbius/`kappa` sign is discarded or used for unproved cancellation. The theorem is applied after legal absolute-value localization.

The MPSSh size hypothesis is automatic:

\[
K<p^{1/2}
\]

because

\[
\frac\beta3-\rho
<
\frac14-\frac\rho2
\]

throughout `beta<7/12,rho>=0`, with fixed power margin.

---

## 4. The decisive multiplicative-energy lemma

This is the point on which the blind provisional went wrong.

For one translated interval `I` in `F_p^*`, inversion is a bijection and

\[
\begin{aligned}
E^\times(I^{-1})
&=\#\{x_1^{-1}x_2^{-1}=x_3^{-1}x_4^{-1}:x_i\in I\}\\
&=\#\{x_1x_2=x_3x_4:x_i\in I\}\\
&=E^\times(I).
\end{aligned}
\tag{4.1}
\]

The primary/local Bourgain–Garaev source, Lemma 12, states:

> if `I_1,I_2` are intervals in `F_p^*` and `|I_1||I_2|<p`, then the number of solutions of `xy=zt`, with `(x,z) in I_1^2` and `(y,t) in I_2^2`, is at most `(|I_1||I_2|)^(1+o(1))`.

Taking `I_1=I_2=I`, `|I|=K`, gives

\[
\boxed{
K^2<p
\quad\Longrightarrow\quad
E^\times(I^{-1})=E^\times(I)\le K^{2+o(1)}.
}
\tag{4.2}
\]

The needed condition is uniformly safe:

\[
2\left(\frac\beta3-\rho\right)
<\frac12-\rho
\iff
\frac{2\beta}{3}-\rho<\frac12.
\tag{4.3}
\]

At the worst `beta=7/12,rho=0`, the exponent gap in (4.3) is `1/9`, so this is not an endpoint equality.

### Why the provisional extra term is irrelevant

The MPSSh paper later records a more general bound

\[
E^\times(\{z^{-1}+a:z\in I\})
\le
K^{7/2}p^{-1/2+o(1)}+K^{2+o(1)}.
\]

G524 provisionally used that bound with both terms. But the G489 set has no **external** `+a` after inversion: it is exactly the inverse of the already translated quotient interval. Equation (4.1) therefore reduces it to the ordinary interval energy, and Lemma 12 gives (4.2). The extra `K^{7/2}p^{-1/2}` branch is a needless weakening for this special geometry.

This is the source-level repair that converts the blind provisional from FAIL to PASS.

---

## 5. Prime-field bound on one residue block

Set

\[
X=Y=Z=K
\]

in (3.1), use (4.2), and absorb fixed logarithms/subpower factors. Then

\[
\begin{aligned}
|S_{\mathbf a}|
&\lesssim
p^{1/4}
K^{3/4}
K^{21/26}
K^{1/2}
K^{1/4}\\
&=p^{1/4+o(1)}K^{30/13}.
\end{aligned}
\tag{5.1}
\]

Relative to the trivial residue-block volume `K^3`, the factor is

\[
\boxed{
p^{1/4+o(1)}K^{-9/13}.
}
\tag{5.2}
\]

Equivalently the prime-field saving in the `N` exponent is

\[
\boxed{
 g_{2020}(\beta,\rho)
 =\frac9{13}\left(\frac\beta3-\rho\right)
 -\frac14\left(\frac12-\rho\right)
 =\frac{3\beta}{13}-\frac18-\frac{23\rho}{52}.
}
\tag{5.3}
\]

---

## 6. Residue-block restoration

There are at most `r^3` residue triples. Their quotient-interval lengths are `K+O(1)`, and `K` is a fixed positive power of `N`. Hence (5.1) restores as

\[
\sum_{a_1,a_2,a_3}|S_{a_1,a_2,a_3}|
\lesssim
r^3 p^{1/4}K^{30/13}.
\]

Since

\[
T^3=(rK)^3,
\]

this is exactly

\[
\boxed{
T^3\,p^{1/4+o(1)}K^{-9/13}.
}
\tag{6.1}
\]

Thus the residue restoration introduces **no additional positive power of `r`** beyond the dependence already present in `K=T/r`. This agrees with the hostile-certified G489/G505 tensor ledger.

No `r^(1/2)` character restoration is used.

---

## 7. Restore the Route200 families

The certified direct Route200 balanced Type-III deficit is

\[
\boxed{
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
}
\tag{7.1}
\]

G489 certifies that a direct relative prime-field saving is compared against exactly this deficit after all inherited material-frequency/modulus-family normalizations are restored. Therefore the MPSSh tensor block is power-small precisely when

\[
 g_{2020}(\beta,\rho)>\Delta_{200}(\beta)
\tag{7.2}
\]

with fixed positive margin.

Subtracting (7.1) from (5.3),

\[
\begin{aligned}
 g_{2020}-\Delta_{200}
 &=\frac14-\frac{17\beta}{39}-\frac{23\rho}{52}\\
 &=\frac{39-68\beta-69\rho}{156}.
\end{aligned}
\tag{7.3}
\]

Hence the exact strict deletion polygon is

\[
\boxed{
68\beta+69\rho<39,
\qquad
\frac9{16}<\beta<\frac7{12},
\qquad
0\le\rho\le2\beta-1.
}
\tag{7.4}
\]

This is exactly the G510 condition.

Useful boundary values are

\[
\rho=0:\qquad \beta<\frac{39}{68},
\]

and

\[
\beta\downarrow\frac9{16}:\qquad \rho<\frac1{92}.
\]

The post-wall width at `rho=0` is

\[
\frac{39}{68}-\frac9{16}=\frac3{272}>0.
\tag{7.5}
\]

---

## 8. Exact witness audit

Take

\[
\beta=\frac{113}{200},
\qquad
\rho=\frac1{200}.
\]

Then

\[
\frac{113}{200}>\frac9{16},
\qquad
\rho<2\beta-1=\frac{13}{100},
\]

so the structural cell is legal.

The quotient-interval and giant-prime exponents are

\[
K=N^{\beta/3-\rho}=N^{11/60},
\]

\[
p=N^{1/2-\rho}=N^{99/200}.
\]

Thus

\[
K^2=N^{11/30}<N^{99/200}=p,
\]

and all MPSSh/energy hypotheses have fixed margin.

The polygon value is

\[
68\beta+69\rho
=\frac{7753}{200}
=38.765<39.
\]

The explicit theorem saving is

\[
g_{2020}=\frac{33}{10400},
\]

while

\[
\Delta_{200}=\frac1{600}.
\]

Therefore

\[
\boxed{
 g_{2020}-\Delta_{200}
 =\frac{47}{31200}>0.
}
\tag{8.1}
\]

The exact checker `outputs/G524/check_g524.py` independently verifies all these rational identities and prints

`G524 EXACT CHECKS PASS`.

So the G510 witness is **correct**.

---

## 9. Zero/principal, exceptional, sign, and scope ledger

### Fixed target

`N` is fixed adversarially throughout. No target average is used by MPSSh or the interval-energy input.

### Zero/principal component

The MPSSh theorem is attached only to the inherited nonzero material-frequency balanced Type-III packet. It does not delete `h=0` or alter the Route125/135 principal bookkeeping.

### Exceptional `p|K_0`

As certified in G489/G505, material frequencies satisfy `|h|<p` with fixed power margin. For nonzero `h`, if `p|Nh` and `p` does not divide the fixed target `N`, then `p|h`, impossible. Hence only the `O(1)` giant prime factors `p|N` remain exceptional, and their restored family is power-negligible by the existing certified ledger.

### Physical signs

The squarefree physical `mu(q)` / residual sign is preserved. MPSSh supplies an absolute trilinear estimate with arbitrary unary weights; no unproved cancellation in the sign is claimed.

### Prime powers

The giant modulus factor `p` is an actual prime in the certified structural anatomy. `Lambda` prime powers inside one unary coefficient are retained and normalized by `log T`; no illegal prime-only replacement is needed.

### Component versus whole

The result deletes the **direct Route200 balanced three-split Type-III tensor component** in (7.4). It does not by itself:

- delete every Route213 residual cell;
- prove the entire grouped Vaughan-B packet small;
- remove Route216 factorization equality/transition collars;
- close U1/H5 globally;
- prove binary Goldbach.

This distinction is unchanged from G510.

---

## 10. Blind-provisional comparison

The blind provisional derived two branches by inserting the generic MPSSh shifted-reciprocal energy estimate:

\[
K^{7/2}p^{-1/2}+K^2.
\]

It therefore produced the spurious extra condition

\[
622\beta+396\rho<351
\]

and falsely rejected the task witness.

Post-freeze primary-source checking identified the exact error: our theorem set is `I^{-1}`, and interval inversion preserves multiplicative energy. Bourgain–Garaev Lemma 12 supplies `E^times(I)<=K^{2+o(1)}` directly under `K^2<p`; one must not replace this stronger special estimate by the weaker generic `I^{-1}+a` estimate.

Thus:

- the provisional arithmetic was internally correct **for the weaker input it chose**;
- its choice of energy input was non-optimal and inappropriate for the exact special structure;
- the final G524 verdict reverses the provisional and agrees with G510.

This is exactly the kind of correction the blind duplicate was intended to expose.

---

## 11. Comparison with G510 / Route222 / Route227

After unblinding:

- G510's MPSSh mapping: **PASS**;
- G510's use of `E^times(I^{-1})=E^times(I)`: **PASS**;
- G510's interval-energy condition `K^2<p`: **PASS with fixed power margin**;
- G510's residue-block restoration: **PASS**;
- G510's Route200 exponent subtraction: **PASS**;
- polygon `68 beta+69 rho<39`: **PASS**;
- witness `(113/200,1/200)`: **PASS**;
- surplus `47/31200`: **PASS**;
- component-versus-whole warning: **PASS**.

Route222 and Route227 deliberately kept G510 as an unpromoted one-child candidate pending a blind/source duplicate. G524 supplies that duplicate for the **balanced Type-III component theorem**. Parent integration may therefore promote this specific MPSSh polygon from candidate to hostile-certified component status, while keeping all whole-U1 caveats.

---

## 12. Classification

| Claim | G524 verdict |
|---|---|
| G489 full three-split tensor geometry | inherited **hostile-certified** |
| MPSSh Theorem 6.1 unary-weight interface | **literature / primary checked** |
| map to three inverse translated intervals | **proved_lemma** |
| `E^times(I^{-1})=E^times(I)` | **proved_lemma** |
| interval energy `E^times(I)<=K^(2+o(1))` for `K^2<p` | **literature; primary BG Lemma 12 checked** |
| MPSSh block bound `p^(1/4)K^(30/13+o(1))` | **proved from cited inputs** |
| no extra positive `r` residue-block restoration | **proved / inherited tensor ledger** |
| exact restored polygon `68 beta+69 rho<39` | **proved_lemma** |
| witness `(113/200,1/200)` | **finite_verified exact rational audit / PASS** |
| surplus `47/31200` | **finite_verified exact rational audit / PASS** |
| blind provisional rejection | **refuted after stronger primary energy input** |
| whole Route213/U1 closure | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The G510 later-literature attachment is real. On the G489 three-split tensor component, MPSSh 2020 Theorem 6.1 plus the correct interval multiplicative-energy lemma yields

\[
\boxed{68\beta+69\rho<39}
\]

with no hidden residual restoration loss. The explicit point

\[
\boxed{(113/200,1/200)}
\]

is source-legal and retains the exact fixed exponent margin

\[
\boxed{47/31200}.
\]

G524 therefore hostile-certifies the G510 **component** result. Goldbach remains OPEN.
