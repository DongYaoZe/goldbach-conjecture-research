# G489 RESULT — tensor-CRT residue splitting removes the G474 square-root complementary cost on the entropy-legal giant-prime/tiny-residual Type-III sector

Date: 2026-08-30  
Durable child: `goldbach-g489-260830`

## Verdict

**POSITIVE STRUCTURAL/THEOREM-INTERFACE LEMMA + QUALITATIVE POST-`9/16` COMPONENT DELETION; NO EXPLICIT NUMERICAL ENDPOINT FROM THE PRINTED PRIME-FIELD EXPONENT. Goldbach remains OPEN.**

Assume the Route205/G471/Route213 giant-prime complement anatomy

\[
q=pr\asymp N^{1/2},\qquad p\text{ prime},\qquad r\asymp N^\rho,
\]
\[
0\le \rho\le \lambda:=2\beta-1,
\qquad p\asymp N^{1/2-\rho},
\qquad \frac9{16}<\beta<\frac7{12},
\]
and the inherited balanced Type-III block
\[
n=d\ell k\asymp P=N^\beta,
\qquad d,\ell,k\asymp T=P^{1/3}=N^{\beta/3}.
\]

G489 finds a legal hybrid that is strictly better than G474's full multiplicative-character restoration whenever the tiny residual is shorter than the prime-field entropy boundary.

The key observation is that in the Route213 complement one has `r<T` on the whole relevant power range. Instead of Fourier-expanding the complete additive `r`-phase, split **each Type-III variable into residue classes modulo `r`**. The `r`-phase then becomes constant, while the giant-prime `p`-phase becomes a three-inverse sum on three translated intervals of length `T/r`. Applying a prime-field multilinear theorem on every residue triple and then summing the *actual block volumes* gives exactly the original Type-III volume. There is therefore

\[
\boxed{\text{no }r^{1/2}\text{ complementary restoration cost}.}
\]

For Bourgain--Garaev Theorem 13 the exact source-entropy condition becomes
\[
\boxed{
\beta-3\rho>
\left(\frac12+\varepsilon_{BG}\right)
\left(\frac12-\rho\right),
}
\tag{1}
\]
with fixed positive margin. At the formal zero-margin boundary,
\[
\boxed{
\rho<\rho_{\rm ent}(\beta):=\frac{4\beta-1}{10}.
}
\tag{2}
\]
This lies strictly below the full Route213 residual ceiling after the wall:
\[
\boxed{
\lambda-\rho_{\rm ent}
=\frac{16\beta-9}{10}>0.
}
\tag{3}
\]
At the hostile top `beta=7/12`,
\[
\lambda=\frac16,
\qquad
\rho_{\rm ent}=\frac{2}{15}.
\]
Thus the full residue splitting is source-legal on most, but not all, of the residual exponent interval.

If the prime-field theorem gives the quantitative bound
\[
\boxed{
|\mathcal B_p|\ll p^{-\eta}T^3N^{o(1)}
}
\tag{4}
\]
after the residue splitting, then the direct Route200 packet is deleted whenever
\[
\boxed{
\eta\left(\frac12-\rho\right)
>\Delta_{200}(\beta)
:=\frac{16\beta-9}{24}.
}
\tag{5}
\]
Equivalently the exact tensor-CRT threshold is
\[
\boxed{
\eta>\eta_{\rm tensor}(\beta,\rho)
:=\frac{16\beta-9}{24(1/2-\rho)}.
}
\tag{6}
\]

By contrast, the full G474 character restoration on this same `q=pr` anatomy would require
\[
\boxed{
\eta>\eta_{\rm char}(\beta,\rho)
:=\frac{16\beta-9+12\rho}{24(1/2-\rho)}.
}
\tag{7}
\]
The improvement in the required prime exponent is exactly
\[
\boxed{
\eta_{\rm char}-\eta_{\rm tensor}
=\frac{\rho}{2(1/2-\rho)}.
}
\tag{8}
\]
So the tensor residue splitting removes the *entire* G474 `r^{1/2}` penalty, not merely part of it.

At `beta=7/12` the tensor thresholds are
\[
\eta_{\rm tensor}(0)=\frac1{36},
\qquad
\eta_{\rm tensor}(1/9)=\frac1{28},
\qquad
\eta_{\rm tensor}(2/15)=\frac5{132},
\tag{9}
\]
whereas at the entropy edge the full-character threshold is
\[
\eta_{\rm char}(2/15)=\frac{29}{132}.
\tag{10}
\]

The printed Bourgain--Garaev Theorem 13 gives an existential
\[
\eta=\eta(\varepsilon_{BG},3)>0
\]
but no numerical lower bound. Consequently G489 cannot publish an explicit numerical post-`9/16` endpoint from that theorem alone. However the removal of the `r^{1/2}` term has a real qualitative consequence that G474 did not have at fixed positive residual exponent:

> Fix any `rho_0` with `0<rho_0<1/8`. At `beta=9/16`, condition (1) has a fixed positive margin. Choose one fixed admissible `epsilon_BG`; Theorem 13 supplies some fixed `eta_0>0`. Since the tensor threshold (6) tends to `0` as `beta downarrow 9/16`, there exists a nonempty (non-effective) interval
> \[
> \frac9{16}<\beta<\frac9{16}+c(\rho_0,\varepsilon_{BG})
> \]
> on which the whole dyadic `rho=rho_0` giant-prime/tiny-residual component is power-saving.

This is a **literature-dependent qualitative post-wall component theorem**, conditional on the Route205/G471 complement anatomy. It is not an explicit parent polygon because the printed source does not quantify `eta`.

Goldbach remains **OPEN**.

---

## 1. Exact CRT and residue-class tensorization

For the inherited primitive Type-III support `(n,pr)=1`, CRT gives
\[
\boxed{
e_{pr}(K\overline n)
=e_p(K\overline r\,\overline n)
 e_r(K\overline p\,\overline n).
}
\tag{11}
\]
Write
\[
d=a+rx,\qquad \ell=b+ry,\qquad k=c+rz,
\]
with `a,b,c` reduced residues modulo `r`. The second factor in (11) is constant on the residue triple:
\[
e_r(K\overline p\,\overline{abc}).
\tag{12}
\]

Modulo the giant prime `p`, put
\[
c_a=a\overline r\pmod p,
\qquad c_b=b\overline r,
\qquad c_c=c\overline r.
\]
Then
\[
d\equiv r(x+c_a)\pmod p,
\]
and similarly for `ell,k`. Hence exactly
\[
\boxed{
 e_p(K\overline r\,\overline{d\ell k})
 =e_p\!\left(
 K\overline r^{\,4}
 \overline{(x+c_a)(y+c_b)(z+c_c)}
 \right).
}
\tag{13}
\]
The variables `x,y,z` lie on ordinary integer intervals of length
\[
X\asymp \frac Tr=N^{\beta/3-\rho}.
\tag{14}
\]
A translation modulo `p` can wrap at most once; splitting such a cyclic interval costs only an absolute factor. Since
\[
\beta/3-\rho<1/2-\rho,
\]
all theorem intervals are shorter than `p`. Fixed Route200 unary coefficients remain arbitrary bounded unary coefficients after restriction to a residue class.

Thus every residue triple is a literal prime-field three-inverse Bourgain--Garaev sum.

### No `r^3` restoration loss

There can be `O(r^3)` residue triples, but one must not restore them by `r^3` times a worst-case block bound. Theorem 13 is homogeneous in the product of the three interval lengths. If `I_{d,a}`, `I_{ell,b}`, `I_{k,c}` denote the quotient intervals, then
\[
\sum_a |I_{d,a}|\asymp T,
\qquad
\sum_b |I_{\ell,b}|\asymp T,
\qquad
\sum_c |I_{k,c}|\asymp T.
\]
Therefore
\[
\sum_{a,b,c}|I_{d,a}||I_{\ell,b}||I_{k,c}|
\asymp T^3.
\tag{15}
\]
If each block receives the same relative `p^{-eta}` saving, summing all residue triples gives
\[
\boxed{
\sum_{a,b,c}|\mathcal B_{a,b,c}|
\ll p^{-\eta}T^3N^{o(1)}.
}
\tag{16}
\]
This is the precise tensor mechanism that removes G474's complementary square-root character mass.

---

## 2. Exact Bourgain--Garaev source range

Primary source independently inspected:

J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*, arXiv:1211.4184v1, Theorem 13.

The theorem considers arbitrary intervals `I_1,...,I_n` modulo a prime `p`, arbitrary bounded unary coefficients, and assumes
\[
|I_1|\cdots |I_n|>p^{1/2+\varepsilon}.
\]
It then supplies
\[
p^{-\eta}|I_1|\cdots|I_n|
\]
for some `eta=eta(epsilon,n)>0`.

For G489, `n=3`, each interval has scale `T/r`, and the giant prime is
\[
p=N^{1/2-\rho}.
\]
Thus
\[
(T/r)^3=N^{\beta-3\rho},
\]
which gives exactly (1).

At `epsilon_BG=0` the entropy line is (2). The difference from the Route213 residual ceiling is (3), and
\[
\rho_{\rm ent}-\rho_\times
=\frac{16\beta-9}{15}>0,
\tag{17}
\]
where `rho_x` is the threshold comparison with Route213 below.

---

## 3. Exact comparison with the Route213 deficit profile

Route213's obstructing Irving branch is
\[
E_2=1+\Delta_{213}(\beta,\rho),
\qquad
\boxed{
\Delta_{213}
=\frac{2\beta-1-\rho}{4}
=\frac{\lambda-\rho}{4}.
}
\tag{18}
\]
If a future prime-specific gain could be inserted **inside that Irving branch**, the exact ideal threshold would be
\[
\boxed{
\eta>\eta_{213}(\beta,\rho)
:=\frac{\lambda-\rho}{4(1/2-\rho)}.
}
\tag{19}
\]

G489's tensor-CRT estimate is a second direct bound on the same Type-III packet; it is not legitimate to multiply (16) into Irving's black-box branch. Therefore its actual deletion criterion is (6), not (19).

The two required prime exponents cross exactly where
\[
\Delta_{200}=\Delta_{213},
\]
i.e.
\[
\boxed{
\rho=\rho_\times(\beta)
:=\frac{3-4\beta}{6}.
}
\tag{20}
\]
Moreover
\[
\boxed{
\rho_{\rm ent}-\rho_\times
=\frac{16\beta-9}{15}>0.
}
\tag{21}
\]
Hence the entropy-legal tensor region naturally splits:

- for `rho<rho_x`, the direct tensor-CRT prime theorem needs **less** prime saving than would be required to repair Route213 internally;
- for `rho_x<rho<rho_ent`, the Route213 deficit is the weaker missing theorem target, even though the tensor route is still source-legal;
- for `rho>=rho_ent`, full residual residue splitting no longer satisfies Bourgain--Garaev's three-interval entropy condition.

At `beta=7/12`,
\[
\boxed{
\rho_\times=\frac19,
\qquad
\rho_{\rm ent}=\frac{2}{15},
\qquad
\lambda=\frac16.
}
\tag{22}

This is the requested exact Route213-aware deficit map.

---

## 4. Partial residual splitting + partial character expansion

The full residue split is not the only legal hybrid. Suppose a deterministic factorization
\[
r=st,
\qquad s=N^{\xi+o(1)},
\qquad t=N^{\rho-\xi+o(1)}
\tag{23}
\]
is available on a residual subfamily.

Split all three Type-III variables into residue classes modulo `s`. This shortens the prime-field intervals to `T/s`. The remaining additive phase modulo `t` can then be separated exactly by multiplicative characters as in G474. Only the `t`-character family remains, so the complementary cost is
\[
\boxed{t^{1/2}=N^{(\rho-\xi)/2+o(1)}.}
\tag{24}
\]
The prime-field entropy condition is
\[
\boxed{
\beta-3\xi>
\left(\frac12+\varepsilon_{BG}\right)(1/2-\rho).
}
\tag{25}
\]
The exact direct deletion threshold becomes
\[
\boxed{
\eta(1/2-\rho)
>\Delta_{200}(\beta)+\frac{\rho-\xi}{2}.
}
\tag{26}
\]
This interpolates exactly between:

- `xi=0`: G474's full `r^{1/2}` character cost;
- `xi=rho`: G489's full residue split with zero character cost.

Thus every positive splittable divisor exponent `xi` genuinely improves G474.

**Whole-family guardrail:** an arbitrary squarefree residual need not have a divisor of a prescribed intermediate exponent. A prime residual has only `xi=0` or `xi=rho`. Therefore (23)--(26) are a factorable-residual component theorem, not a uniform completion beyond the full-split entropy line.

---

## 5. Why character-by-character restoration cannot beat `r^(1/2)`

G474's square-root cost is sharp for the theorem interface it uses.

Take a prime residual `r` and primitive `c`. For
\[
F(u)=e_r(c\overline u),
\qquad u\in\mathbb F_r^*,
\]
the multiplicative Fourier coefficient at character `chi` is, after `v=bar u`, a Gauss sum. Thus

- for the principal character, `|hat F(chi_0)|=1`;
- for every nonprincipal character,
  \[
  |\widehat F(\chi)|=\sqrt r.
  \]

Consequently the exact normalized Fourier `L^1` mass is
\[
\boxed{
\frac1{r-1}\sum_{\chi\bmod r}|\widehat F(\chi)|
=rac{1+(r-2)\sqrt r}{r-1}
=r^{1/2}(1+o(1)).
}
\tag{27}
\]
The finite checker verifies this identity for several prime residuals.

Therefore any method that:

1. fully character-expands the residual phase;
2. applies a coefficient-uniform prime-field theorem separately to each character; and
3. restores the characters by triangle inequality,

**must** pay `r^{1/2-o(1)}` on the prime-residual subfamily. No bookkeeping refinement removes it.

### Naive averaged-character Cauchy is also neutral

Let
\[
a_\chi=\widehat F(\chi)/\phi(r),
\qquad
\sum_\chi |a_\chi|^2=1.
\]
For the character-twisted Type-III sums `S_chi`, orthogonality gives only the natural second moment
\[
\left(\sum_\chi |S_\chi|^2\right)^{1/2}
\ll T^3N^{o(1)}
\tag{28}
\]
without using cancellation in the giant-prime phase. If the separate prime-field theorem gives
\[
\|S\|_\infty\ll T^3p^{-\eta},
\]
interpolating between (28) and the `L^infty` estimate and applying Holder to `a_chi` produces only factors of the form
\[
\boxed{
(r^{1/2}p^{-\eta})^\theta,
\qquad 0\le\theta\le1.
}
\tag{29}
\]
Optimizing `theta` gives either the trivial second-moment bound or the original full-character bound; it creates no new power region.

A genuinely useful averaged-character theorem must retain prime-phase cancellation in the character second moment, for example
\[
\boxed{
\left(\sum_\chi |S_\chi|^2\right)^{1/2}
\ll T^3p^{-\eta_2}N^{o(1)}.
}
\tag{30}
\]
Such a theorem would remove the character square-root cost by Cauchy. Its direct packet threshold is exactly
\[
\eta_2>\eta_{\rm tensor}(\beta,\rho),
\]
and if it could be inserted inside Route213's obstructing branch the threshold would be (19).

Equation (30), or a comparable tensor-product theorem, is the sharp missing analytic interface once the entropy-shortening route stops working.

---

## 6. Current explicit prime-field exponents after the tensor improvement

The tensor trick improves the complementary-family ledger, but the explicit older prime-field exponents audited in G474 still do not cross the wall.

### Bourgain--Garaev explicit trilinear bound

Using
\[
|S|\ll (XYZ)^{13/16}p^{5/18+o(1)}
\]
with `X=Y=Z=T/r`, summing the residue blocks, and dividing by the original Type-III volume gives relative exponent
\[
 f_{BG}
 =\frac5{36}-\frac{3\beta}{16}+\frac{41\rho}{144}.
\tag{31}
\]
Paying the Route200 deficit would require
\[
\boxed{69\beta+41\rho<34.}
\tag{32}
\]
Already at `beta=9/16`, the left side exceeds `34` even for `rho=0`. Hence this explicit estimate opens no post-wall cell.

### Petridis--Shparlinski explicit trilinear bound

The equal-length specialization gives relative exponent
\[
 f_{PS}
 =\frac18-\frac{5\beta}{24}+\frac{3\rho}{8}.
\tag{33}
\]
Deletion would require
\[
\boxed{11\beta+9\rho<6.}
\tag{34}
\]
At `beta=9/16`, even `rho=0` gives `99/16>6`. So this explicit source also remains below the needed strength.

Thus G489 improves the **interface** from `r^{1/2}` to `r^0` on (1), but does not manufacture a numerical exponent absent from the source.

---

## 7. Fixed-target / family / exceptional-prime ledger

- **Fixed adversarial target:** `N` is never averaged.
- **Physical sign:** on squarefree `q=pr`, `mu(q)=-mu(r)` is kept through CRT/residue splitting. G489 takes no cancellation credit from this sign.
- **Material frequencies:** the tensor estimate is applied per nonzero Route200 material frequency. The inherited Route125 frequency length and Poisson prefactor are restored exactly as in G474; residue splitting creates no additional frequency family.
- **Zero/principal terms:** G489 is an off-zero balanced Type-III attachment. It does not re-delete `h=0` or alter Route125/135 principal bookkeeping.
- **`p|K` exceptional sector:** for material `K=Nh`, the frequency length is much smaller than the giant prime, so `p|h` is impossible. Thus `p|K` forces `p|N`. A fixed integer `N` has only `O(1)` such giant prime factors. Restoring the residual family absolutely gives at most `RP=N^{\rho+\beta+o(1)}<=N^{3\beta-1+o(1)}<N^{3/4+o(1)}`, hence power-negligible.
- **Coprimality:** `(d ell k,pr)=1` is inherited from the primitive Type-III packet. Nonunit residue classes modulo `r` are absent rather than estimated.
- **Prime powers:** `p` is an actual prime factor of the squarefree Route205 modulus anatomy; no Lambda-to-prime-power replacement is introduced by G489.
- **Smooth weights:** restricting a unary smooth/Type-III coefficient to one residue class keeps it unary and bounded. Quotient intervals and at most one wrap split cost only `N^{o(1)}`/constant factors.
- **Component versus whole:** full residue splitting treats the entire dyadic residual cell satisfying (1), with no factorization assumption on `r`. Partial splitting (23) is only a residual-factorable component. Neither result closes all Route213 residuals.

---

## 8. Exact checker

`outputs/G489/check_g489.py` verifies:

1. exact CRT and the transformed shifted-interval prime phase;
2. the entropy boundary `rho_ent=(4 beta-1)/10` and its distance from `lambda`;
3. the Route213/direct-CRT crossover `rho_x=(3-4 beta)/6`;
4. all hostile-top thresholds in (9)--(10);
5. the explicit BG/PS failure inequalities (32), (34);
6. the exact prime-residual Gauss/Fourier `L^1` mass (27).

The final checker output begins

`G489 EXACT CHECKS PASS`.

This is an algebraic/finite guardrail; the infinite cancellation input is the cited prime-field theorem.

---

## 9. Classification

| Statement | G489 status |
|---|---|
| CRT residue-class tensor identity (11)--(16) | **proved_lemma** |
| elimination of G474 `r^(1/2)` cost under full split | **proved_lemma** |
| entropy window (1)--(3) | **proved_lemma from BG source hypothesis** |
| tensor direct threshold (6) | **proved_lemma** |
| Route213-aware crossover (20)--(22) | **proved_lemma** |
| partial split/partial character formula (23)--(26) | **proved_lemma / component only** |
| sharp character `L1 ~ sqrt(r)` obstruction | **proved_lemma** |
| naive character `L2/Linf` interpolation creates new gain | **refuted within that black-box architecture** |
| BG Theorem 13 | **literature; primary independently checked** |
| explicit numerical post-9/16 endpoint from BG13 | **OPEN / unavailable from printed eta** |
| non-effective post-wall component for fixed `0<rho0<1/8` | **literature-dependent qualitative candidate theorem** |
| explicit BG2009/PS tensor route | **negative quantitative certificate** |
| all Route213 residual cells | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Parent-facing reusable statement

> **G489 tensor-CRT lemma.**  
> On a Route213 giant-prime/tiny-residual Type-III cell
> \[
> q=pr\asymp N^{1/2},\quad p=N^{1/2-\rho+o(1)}\text{ prime},\quad r=N^{\rho+o(1)},
> \]
> \[
> d,\ell,k\asymp T=N^{\beta/3},
> \]
> split each Type-III variable by its residue modulo the full residual `r`. The residual CRT phase becomes constant, and the prime CRT phase becomes a three-inverse sum on translated intervals of length `T/r`. Hence any prime-field estimate
> \[
> \ll p^{-\eta}|I_1||I_2||I_3|
> \]
> restores over all residue triples with **no positive power of `r`**, provided
> \[
> (T/r)^3>p^{1/2+\varepsilon}.
> \]
> Equivalently, with strict margin,
> \[
> \rho<(4\beta-1)/10.
> \]
> The direct Route200 deletion threshold is
> \[
> \eta>\frac{16\beta-9}{24(1/2-\rho)}.
> \]
> Character-by-character restoration cannot improve this interface outside the tensor range because its normalized Fourier `L1` mass is already `r^{1/2+o(1)}` on prime residuals. A future character-averaged/tensor theorem retaining prime-phase cancellation should be measured against the Route213 internal target
> \[
> \eta>\frac{2\beta-1-\rho}{4(1/2-\rho)}.
> \]

**Goldbach remains OPEN.**
