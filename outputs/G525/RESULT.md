# G525 RESULT — MPSSh Theorem 6.1 fully supports the G510 tensor polygon

Date: 2026-08-31  
Durable child: `goldbach-g525-260831`  
Logical session: `s_52b30680812a568b27d6c4b2`

## Executive verdict

**SURVIVES UNCHANGED.** Independent primary-source audit found no hidden hypothesis or restoration loss that shrinks G510's 2020 MPSSh component.

For the G489 full-residual tensor–CRT Route200 component, Macourt–Petridis–Shkredov–Shparlinski (2020), Theorem 6.1, together with the primary arbitrary-position interval multiplicative-energy lemma used below, legally gives

\[
\boxed{68\beta+69\rho<39.}
\tag{1}
\]

The exact strict post-`9/16` polygon, after intersecting with G489's inherited anatomy, can be written economically as

\[
\boxed{
\frac9{16}<\beta<\frac{39}{68},
\qquad
0\le\rho<\frac{39-68\beta}{69}.
}
\tag{2}
\]

No additional ordering condition such as `X>=Y>=Z` belongs to the `S` part of MPSSh Theorem 6.1. The only explicit theorem size condition used here is `Y<=p^{1/2}`, and it is automatic throughout (2). The inverse translated interval energy estimate is also valid for intervals in arbitrary position.

The concrete G510 witness

\[
\boxed{
\beta=\frac{113}{200},\qquad
\rho=\frac1{200}
}
\tag{3}
\]

survives with the same strict exponent surplus

\[
\boxed{
\frac{47}{31200}.
}
\tag{4}
\]

This is only a **component theorem** for the direct Route200 tensor–CRT packet. It neither closes every Route213 residual cell nor proves Goldbach.

---

## 1. What the primary theorem actually says

The independently fetched primary TeX for

S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, SIAM J. Discrete Math. 34 (2020), 2124–2136, arXiv:2003.03493,

defines

\[
S(\mathcal X,\mathcal Y,\mathcal Z;\alpha,\beta,\gamma)
=
\sum_{x\in\mathcal X}
\sum_{y\in\mathcal Y}
\sum_{z\in\mathcal Z}
\alpha_x\beta_y\gamma_z e_p(xyz)
\]

for arbitrary sets in `F_p` and arbitrary **complex unary weights** satisfying

\[
|\alpha_x|,|\beta_y|,|\gamma_z|\le1.
\]

Its Theorem 6.1 states that, for

\[
Y\le p^{1/2},
\]

\[
\boxed{
|S|
\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}
E^\times(\mathcal Z)^{1/8}.
}
\tag{5}
\]

The paper explicitly defines `\lesssim` as a factor `p^{o(1)}`.

### Hostile ordering check

Theorem 6.1 does **not** assume

\[
X\ge Y\ge Z.
\]

That ordering occurs earlier in the paper while discussing older trilinear estimates. It is absent from the new `S` theorem. Thus G510 did not omit an ordering hypothesis.

The proof confirms why the theorem asks only for `Y<=sqrt(p)`: its new `D^\times(Y)` estimate, Theorem 4.3, is stated for sets of cardinality at most `p^{1/2}`.

---

## 2. Exact fit to the G489 tensor block

G489 has

\[
p\asymp N^{1/2-\rho},\qquad
r\asymp N^\rho,\qquad
T=N^{\beta/3+o(1)}.
\]

After splitting each Type-III variable by its residue modulo `r`, write

\[
d=a+rx,\qquad \ell=b+ry,\qquad k=c+rz.
\]

The `r`-phase is constant on a residue triple. The giant-prime phase is

\[
e_p\!\left(
A\,\overline{(x+c_a)(y+c_b)(z+c_c)}
\right),
\tag{6}
\]

where `A` is fixed for the material-frequency block.

The quotient intervals have length

\[
K=\frac Tr=N^{\beta/3-\rho+o(1)}.
\tag{7}
\]

When `A` is nonzero modulo `p`, absorb `A` by multiplying one arbitrary theorem set by `A`, and use the three sets

\[
(I_x+c_a)^{-1},\quad
(I_y+c_b)^{-1},\quad
(I_z+c_c)^{-1}.
\]

Because MPSSh permits arbitrary sets, inverse translated intervals are a completely legal input. Restricting the original Route200 unary coefficient to one residue class and transferring it through the inverse bijection preserves the bound `|weight|<=1`.

There is no use of positivity or averaging over the fixed Goldbach target.

---

## 3. The interval-energy step is source-legal for arbitrary translations

The possible weak point in G510 was

\[
E^\times(I^{-1})\le K^{2+o(1)}.
\]

This survives.

The primary Bourgain–Garaev source records, from Ayyad–Cochrane–Zheng, that for **two intervals in arbitrary position**

\[
I_1,I_2\subseteq\mathbb F_p^*,\qquad |I_1||I_2|<p,
\]

the number of solutions

\[
xy=zt,\qquad (x,z)\in I_1^2,\quad(y,t)\in I_2^2
\]

is at most

\[
(|I_1||I_2|)^{1+o(1)}.
\]

Taking `I1=I2=I`, `|I|=K`, gives

\[
E^\times(I)\le K^{2+o(1)}
\tag{8}
\]

whenever `K^2<p`.

For every nonzero set,

\[
\boxed{E^\times(I^{-1})=E^\times(I)}
\tag{9}
\]

exactly, because

\[
a^{-1}b^{-1}=c^{-1}d^{-1}\iff ab=cd.
\]

Thus neither the translation nor inversion introduces a power loss.

---

## 4. All size restrictions are automatic

Both

\[
K\le p^{1/2}
\]

from MPSSh and

\[
K^2<p
\]

from the interval-energy lemma reduce at exponent level to

\[
\rho\ge\frac{2\beta}{3}-\frac12.
\tag{10}
\]

For every `beta<3/4`, the right side is negative. Since the inherited G489 region has `rho>=0` and `beta<7/12`, both restrictions hold with fixed power room everywhere relevant.

So there is no extra theorem-hypothesis edge hiding inside (1).

---

## 5. Zero, nonunit and fixed-numerator sectors

The inverse sets require units modulo `p`. G489's primitive support already has

\[
(d\ell k,pr)=1,
\]

so all denominators in (6) are units. Nonreduced residue classes modulo `r` are absent rather than estimated.

For nonzero material frequency, a nonzero numerator `A` is harmless because a nonzero dilation of one theorem set preserves cardinality and the unary coefficient interface.

If `p|A`, G489 does **not** apply MPSSh. In its notation the material numerator is `Nh`; the frequency length is shorter than the giant prime, so `p|h` is impossible for nonzero material `h`. Hence `p|A` forces `p|N`. A fixed target has only `O(1)` such giant prime factors. Their inherited absolute restoration costs at most

\[
N^{\beta+\rho+o(1)}
\le N^{3\beta-1+o(1)}.
\]

Inside (2), this is `<N^{49/68+o(1)}`, hence power-negligible.

The zero/principal Poisson component is likewise not hidden inside MPSSh; it remains in the previously audited Route125/135 bookkeeping.

---

## 6. No residue-family restoration loss

For each original Type-III interval of length `asymp T`, residue splitting modulo `r` produces quotient intervals whose lengths differ by at most one and are uniformly `asymp K` in (2).

Using (5), (8), and (9), one residue triple has

\[
|S_{a,b,c}|
\le
p^{1/4+o(1)}K^{30/13}.
\tag{11}
\]

Relative to its natural volume `K^3`, this is

\[
\boxed{
p^{1/4+o(1)}K^{-9/13}.}
\tag{12}
\]

Let the actual quotient-block lengths be `X_a,Y_b,Z_c`. Since they are all comparable to `K`, the same relative factor applies uniformly. Summing actual volumes gives

\[
\sum_{a,b,c}X_aY_bZ_c
=
\left(\sum_aX_a\right)
\left(\sum_bY_b\right)
\left(\sum_cZ_c\right)
\ll T^3.
\]

Therefore the complete residue restoration costs **no positive power of `r`**. In particular there is no hidden `r^3` or `r^{1/2}` penalty.

---

## 7. Exact exponent and deletion line

Substitute

\[
K=N^{\beta/3-\rho},\qquad
p=N^{1/2-\rho}
\]

into (12). The prime-field relative saving in `N` is

\[
\boxed{
g(\beta,\rho)
=
\frac9{13}\left(\frac\beta3-\rho\right)
-rac14\left(\frac12-\rho\right)
=
\frac{3\beta}{13}-\frac18-rac{23\rho}{52}.}
\tag{13}
\]

G489's direct Route200 deficit is

\[
\Delta_{200}=\frac{16\beta-9}{24}.
\tag{14}
\]

Hence

\[
g-\Delta_{200}
=
\frac14-rac{17\beta}{39}-\frac{23\rho}{52}.
\tag{15}
\]

Thus

\[
\boxed{
g>\Delta_{200}\iff68\beta+69\rho<39.}
\tag{16}
\]

The arithmetic was independently checked exactly with rational numbers in `outputs/G525/polygon_check.py`.

---

## 8. Why the inequality must remain strict

The MPSSh notation carries `p^{o(1)}` and the interval-energy estimate carries an analogous subpower loss. Since `p` and `K` are fixed powers of `N` in the polygon, these combine to `N^{o(1)}`.

A fixed positive value of (15) absorbs them for sufficiently large `N`. At equality, however, the sources do not give a negative power after paying the Route200 deficit.

Therefore (1) is correctly **strict**. No claim is made for a sequence of cells approaching the line with an `N`-dependent vanishing margin.

---

## 9. Maximal strict polygon from this exact chain

Intersect (16) with G489's inherited

\[
9/16<\beta<7/12,\qquad0\le\rho\le2\beta-1.
\]

The line itself forces `beta<39/68<7/12`. For `beta>9/16`, its `rho` ceiling is also already smaller than `2beta-1`. Therefore the intersection is exactly (2):

\[
\boxed{
9/16<\beta<39/68,\qquad
0\le\rho<(39-68\beta)/69.}
\]

This is the maximal **strict numerical polygon justified by the audited MPSSh + interval-energy + G489 Route200 comparison**. It is not an impossibility statement outside that polygon: a different theorem or a different signed regrouping could do better.

Useful boundary numbers are

\[
39/68-9/16=3/272,
\]

and at the old wall

\[
\rho<1/92.
\]

---

## 10. Concrete witness survives exactly

For (3),

\[
68\beta+69\rho=7753/200=38.765<39,
\]

\[
K=N^{11/60+o(1)},\qquad
p=N^{99/200+o(1)},
\]

and

\[
g=33/10400,\qquad
\Delta_{200}=1/600.
\]

Therefore

\[
\boxed{g-\Delta_{200}=47/31200>0.}
\]

The source `p^{o(1)}` can consume, say, half this fixed margin for sufficiently large `N`, leaving an honest positive power.

---

## Classification

- MPSSh Theorem 6.1 unary-weight interface: **primary-source verified**.
- `X>=Y>=Z` as a Theorem 6.1 hypothesis: **refuted**.
- `Y<=sqrt(p)`: **verified and automatically satisfied**.
- translated quotient interval as theorem input: **legal**.
- inverse-set energy invariance: **exact proved lemma**.
- arbitrary-position interval energy `K^{2+o(1)}` for `K^2<p`: **primary-source verified**.
- fixed nonzero numerator: **legally absorbed by set dilation**.
- zero/nonunit sectors silently included in MPSSh: **no**; they are excluded or separately inherited.
- actual-volume residue restoration with no positive `r` power: **verified**.
- equality `68 beta+69 rho=39`: **not certified because of `p^{o(1)}`**.
- strict inequality `68 beta+69 rho<39`: **hostile-certified unchanged**.
- polygon (2): **maximal strict numerical component polygon of this exact audited chain**.
- Goldbach conjecture: **open**.

## Primary/source provenance

- MPSSh primary TeX SHA-256: `F8538608572F63747B9A7216638D491F65AB8728119381ABF9BDC70A2FF58FA0`.
- Bourgain–Garaev cached primary source SHA-256: `47E6937D6B75D7ED5A0652929AF65A87D37D9F667B67939A097C58CC95D76B82`.
- G489 RESULT SHA-256: `2C8B9B153B5DE72F4830D9E46F392FB26F821A7162CE1FF6B124890A0490AC84`.
- G510 RESULT audited claim SHA-256: `8F27A8BCB39C52FF52CB5DD37C17F81BF1458AB5BB07A29959FBCD2172CFBC97`.
- exact arithmetic checker: `outputs/G525/polygon_check.py`, output `polygon_check.txt` = `PASS`.

## Bottom line

G510's later-literature correction survives the requested independent primary-source attack. The theorem really accepts the G489 unary weighted inverse-interval tensor block, its sole relevant size condition is automatically satisfied, arbitrary interval translation does not spoil the multiplicative-energy estimate, inversion preserves that energy exactly, and summing residue triples by actual volume introduces no residual power cost.

Therefore the direct tensor–CRT component retains exactly

\[
\boxed{68\beta+69\rho<39,}
\]

with the strict polygon (2) and the witness (3)–(4). Goldbach remains open.
