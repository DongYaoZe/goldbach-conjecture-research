# G499 RESULT - joint outer-average attack on the H4 growing-coefficient two-Mobius bulk

Status: **POSITIVE CRITICAL COMPRESSION / NO NEW DELETION COLLAR. Goldbach OPEN.**

## Verdict

Exploiting the full outer `(u,k)` family does produce a real improvement over treating each affine slope pair separately, but it does **not** currently delete a beyond-joint-root H4 collar.

The key exact observation is that the normalized bulk

\[
\mathcal S=
\sum_{k\asymp K}(\log k)
\sum_{u\asymp X}\mu(u)
\sum_{\substack{E\asymp Q,\ n\asymp Y\\kE+Bun=C}}
\mu(E)\mu(n)W,
\qquad BXY\asymp C,
\qquad K\asymp \frac{C}{Q},
\tag{1}
\]

should not first be split into fixed `(u,k)` correlations. After legal smooth tensor separation it has the exact product regrouping

\[
\boxed{
\mathcal S
=\sum_{Br+m=C}A_X(r)G_{K,Q}(m),
}
\tag{2}
\]

where

\[
A_X(r)=
\sum_{\substack{un=r\\u\asymp X,\ n\asymp Y}}
\mu(u)\mu(n)w_1(u)w_2(n),
\tag{3}
\]

and

\[
G_{K,Q}(m)=
\sum_{\substack{kE=m\\k\asymp K,\ E\asymp Q}}
\mu(E)(\log k)w_3(k)w_4(E).
\tag{4}
\]

Thus the apparent two-dimensional slope family has already been compressed into one fixed-target additive convolution. Since `r` has length `XY` and the reflected product is forced into

\[
\boxed{m\equiv C\pmod B},
\tag{5}
\]

ordinary divisor bounds give the whole bulk, uniformly across the beyond-root region,

\[
\boxed{
\mathcal S\ll XY\,N^{o(1)}.
}
\tag{6}
\]

This is a genuine **critical compression**: the large fixed-slope family loss is not intrinsic once the complete outer family is restored. But the normalized H4 deletion target is `XY L^{-A}` after choosing `A` to dominate the inherited outer ledger. Estimate (6) has no logarithmic saving, so it is not a deletion theorem.

No audited standard large sieve, averaged Chowla/Elliott theorem, current Kloosterman theorem, or Titchmarsh theorem supplies the missing cancellation while retaining the fixed adversarial target `C` and both Möbius structures.

---

## 1. Exact H4 scales and the growing-slope family

From Route212/G479,

\[
Ek+Bun=C,
\qquad
BXY=C\quad\text{at scale level},
\tag{7}
\]

with

\[
E\asymp Q,\qquad
u\asymp X,\qquad
n\asymp Y,\qquad
k\asymp K:=\frac{C}{Q}\asymp\frac{BXY}{Q}.
\tag{8}
\]

The literal H4 ancestry from Route208/G480 has

\[
\boxed{X=N^{o(1)},\qquad B=N^{o(1)}}.
\tag{9}
\]

The hard bulk excludes the already-negligible small-k edge and lies beyond

\[
Q>\sqrt{XY}
\tag{10}
\]

with fixed margin or a logarithmic/subpower collar, depending on the cell.

For fixed `(u,k)`, let

\[
d=(Bu,k),\qquad
a=\frac{Bu}{d},\qquad b=\frac{k}{d},\qquad\Delta=\frac Cd.
\tag{11}
\]

Every solution is

\[
E=E_0-at,\qquad n=n_0+bt,
\tag{12}
\]

and the generic correlation length is

\[
T\asymp\frac{Qd}{BX}.
\tag{13}
\]

The exact scale ledger is

\[
\boxed{aT\asymp Q,\qquad bT\asymp Y.}
\tag{14}
\]

Moreover `d|C` on every populated fiber and

\[
d\le Bu\ll BX=N^{o(1)}.
\tag{15}
\]

For one `d`-family the number of admissible slope pairs is at most

\[
\ll X\frac Kd\,N^{o(1)}.
\]

Multiplying by the correlation length gives

\[
\boxed{
\#\{(u,k)\}_d\,T
\ll
\frac{XK}{d}\frac{Qd}{BX}N^{o(1)}
=\frac{KQ}{B}N^{o(1)}
=XYN^{o(1)}.
}
\tag{16}
\]

Thus the outer slope family contains **no new polynomial entropy**. Its family count and its shorter individual correlation lengths are exact reciprocals at N-power scale. The fixed determinant is still `C/d`; `d` ranges only through divisors of the fixed adversarial target.

This already warns that a separate second-moment/large-sieve treatment of the slope family will have a diagonal of critical size.

---

## 2. Exact outer-product regrouping

A stronger formulation avoids `d` completely.

For one separated smooth tensor, group

\[
r=un,\qquad m=kE.
\]

Then (1) becomes exactly (2). No averaging in `C` has occurred, and no Möbius sign has been discarded.

The coefficient bounds are simply

\[
|A_X(r)|\le \tau(r),
\qquad
|G_{K,Q}(m)|\le (\log N)\tau(m).
\tag{17}
\]

There are `O(XY)` possible `r` on a dyadic product box. Since `m=C-Br` is then uniquely fixed,

\[
|\mathcal S|
\le
(\log N)
\sum_{r\asymp XY}\tau(r)\tau(|C-Br|).
\tag{18}
\]

The uniform divisor bound `tau(n)=N^{o(1)}` gives

\[
\boxed{|\mathcal S|\ll XY N^{o(1)}.}
\tag{19}
\]

Equivalently, Cauchy yields

\[
\sum|A_X(r)|^2\ll XY(\log N)^{O(1)},
\tag{20}
\]

while on the fixed residue progression (5)

\[
\sum_r|G_{K,Q}(C-Br)|^2\ll XYN^{o(1)},
\tag{21}
\]

and again (19) follows.

The important feature is that **Q has disappeared from the power bound**. The same compression remains valid beyond the joint root. The root in Route212 is therefore a barrier of the fixed-slope/character-energy architecture, not a polynomial-size explosion of the complete physical outer family.

This is the main positive finding of G499.

---

## 3. The k-average is not independent randomness

If the dyadic restrictions in `(k,E)` are removed, then exactly

\[
\boxed{
\sum_{kE=m}\mu(E)\log k
=(\mu*\log)(m)=\Lambda(m).
}
\tag{22}
\]

Likewise, without the `(u,n)` dyadic split,

\[
\sum_{un=r}\mu(u)\mu(n)=(\mu*\mu)(r).
\tag{23}
\]

So the globally reassembled object is morally the fixed-target additive correlation

\[
\sum_{Br+m=C}(\mu*\mu)(r)\Lambda(m),
\tag{24}
\]

with localized factorization restrictions in the actual H4 packet.

This has two consequences.

1. The outer `k` family is a localized decomposition of a prime weight, not a free random shift/modulus average.
2. Principal/prime components are genuinely present. One cannot infer cancellation merely from the number of `(u,k)` parameter pairs.

This also explains why the critical estimate (19) is easy but a logarithmic saving is a parity/correlation problem rather than a counting problem.

---

## 4. Ordinary large sieve / Cauchy: exact no gain beyond the compression

A circle-method representation of the fixed target writes

\[
\mathcal S=\int_0^1 F_B(\alpha)G(\alpha)e(-C\alpha)\,d\alpha,
\tag{25}
\]

where

\[
F_B(\alpha)=
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)e(Bun\alpha),
\tag{26}
\]

and

\[
G(\alpha)=
\sum_{k\asymp K}(\log k)
\sum_{E\asymp Q}\mu(E)e(kE\alpha).
\tag{27}
\]

Parseval/Cauchy replaces the Möbius phases by positive multiplicative energies. The fixed-residue constraint (5) is enough to recover the apparent `B` family factor, giving the same critical scale as (19), but there is no mechanism in the ordinary `L^2` estimate that produces `L^{-A}`.

The same obstruction appears in the fixed-d slope formulation: (16) is exactly the diagonal mass of a separate slope-family second moment. Thus **large-sieve entropy alone is neutral at the required logarithmic scale**.

This is an audited norm-placement no-go, not an impossibility theorem for every possible joint method.

---

## 5. Averaged Chowla/Elliott does not match the averaging variable

Matomäki-Radziwiłł-Tao's quantitative averaged Elliott theorem allows affine forms with coefficients bounded by `A` and pays an explicit `A^2` factor, but its averaging variables are **additive translations** `h_j`:

\[
\sum_{h_j\le H}
\left|\sum_{t\le T}\prod_j g_j(a_jt+b_j+h_j)\right|.
\tag{28}
\]

The H4 outer family instead varies

\[
(a,b)=\left(\frac{Bu}{d},\frac{k}{d}\right)
\tag{29}
\]

while the determinant `C/d` remains fixed. There is no additive-shift box in (29).

When `b` has fixed-power size, taking `A>=b` additionally incurs a fatal `A^2` factor. In the far high-Q region where `K` and hence `b` may become subpower, that numerical loss can disappear, but the quantifier mismatch remains: the theorem still does not average over the slopes themselves.

The Frantzikinakis-Host long-range averaged Elliott variant cited by MRT and Lichtman's averaged shifted-prime theorem likewise average additive shift/intercept parameters. They do not supply a fixed-determinant variable-slope theorem.

Therefore the existing averaged Chowla/Elliott technology does not turn the `(u,k)` family into a deletion collar.

---

## 6. Uniform Titchmarsh technology: close algebraically, wrong coefficient class

Equation (22) makes Assing-Blomer-Li's uniform Titchmarsh technology look especially relevant. Their main unconditional theorem controls

\[
\sum\Lambda(n)\tau(\sigma n+f)
\]

with arbitrary logarithmic error uniformly in the shift, and their variants replace `tau` by certain fixed small-conductor character convolutions.

But the other H4 coefficient in (24) is the localized two-Möbius convolution `A_X`, not `tau` and not a fixed Dirichlet-character convolution. The paper's `PrimeAp`/Type-II theorem does allow divisor-bounded internal coefficient sequences during the proof of prime distribution, but it does not state a black-box fixed-target theorem retaining an arbitrary quotient weight `A_X(r)` in (24).

Opening `A_X` simply returns

\[
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)\Lambda(C-Bun),
\tag{30}
\]

a Möbius-prime affine correlation. Even the one-Möbius shifted-prime analogue at a fixed shift is a known hard problem; existing strong results average the additive shift, which (30) does not.

So the Titchmarsh analogy identifies the right missing phenomenon but does not provide a legal theorem attachment.

---

## 7. Current Kloosterman bilinear theorems do not attach before losing a sign

Blomer-Pascadi 2026 prove fixed-power savings for literal bilinear forms

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\tag{31}
\]

with arbitrary coefficient sequences and arbitrary modulus `c`; at square-root lengths their stated saving is `c^{-1/32}`.

The exact H4 outer object (2) is not of the form (31). It is a product-difference/additive-convolution constraint with both Möbius structures still live. A Kloosterman phase appears only after an additional Cauchy/Poisson/dispersion transformation. In the audited standard placements, that transformation first squares or majorizes one Möbius-bearing family, and its sign becomes positive diagonal energy. The modern Kloosterman theorem can then improve the resulting off-diagonal piece, but it no longer proves cancellation of the original whole signed correlation at the needed logarithmic scale.

A January 2026 arXiv submission by Dong-Robles-Zeindler advertises a `1/12` balanced saving for arbitrary-coefficient Kloosterman fractions, but its arXiv record is currently marked **Withdrawn** and it is not used here. Even its advertised theorem starts from a reciprocal phase that is absent from (2) before the same sign-spending transformation.

Hence no checked current Kloosterman interface yields a beyond-root H4 collar from the outer coefficient average alone.

---

## 8. Fixed determinant and d-family bookkeeping

For every fixed-slope fiber,

\[
d=(Bu,k)\mid C.
\tag{32}
\]

Thus summing over `d` is a divisor decomposition of the **fixed adversarial target**. It is not an average over determinants. Because `d<=BX=N^{o(1)}`, it contributes at most a subpower family factor, but it also cannot provide polynomial entropy.

The product regrouping (2) is preferable precisely because it automatically sums all such gcd sectors without a `tau(C)` loss.

No zero mode, principal character, or target-average component has been silently removed anywhere in the G499 critical compression.

---

## 9. Sharp theorem target after G499

Route212 phrases the missing input in fixed-slope and joint-bulk forms. G499 sharpens the whole-bulk target to the exact additive convolution (2).

A robust sufficient theorem is:

> **H4 joint outer-product cancellation theorem.** For every populated exact H4 bulk tensor with fixed adversarial `C`, `X,B=N^{o(1)}`, `KQ\asymp BXY`, including `Q>sqrt(XY)` and all inherited structural selectors,
> \[
> \boxed{
> \sum_{Br+m=C}A_X(r)G_{K,Q}(m)
> \ll_A XY(\log N)^{-A}
> }
> \tag{33}
> \]
> for every fixed `A>0` (or at least for one `A` exceeding the known outer-ledger loss).

Any genuine subpower saving, e.g.

\[
XY\exp(-c(\log N)^\eta),
\]

would be more than sufficient. A fixed-power saving is much stronger than necessary.

Crucially, theorem (33) is **weaker and cleaner** than asking for uniform cancellation in every individual growing-coefficient binary Möbius correlation: it exploits the exact whole outer family and asks only for cancellation beyond the already-proved critical energy/combinatorial bound (19).

Equivalently, one may seek a theorem proving cancellation in the localized fixed-target correlation

\[
(\mu*\mu)_{X,Y}\quad\text{against}\quad(\mu*\log)_{K,Q}
\]

along `m+Br=C`, uniformly for subpower `B` and fixed `C`.

---

## 10. Classification

| Claim | G499 status |
|---|---|
| Fixed `(u,k)` correlation has slopes `a=Bu/d`, `b=k/d`, determinant `C/d` | **proved_lemma** |
| Full slope-family count supplies a new positive N-power of entropy | **refuted** by (16) |
| Full `(u,k)` family can be regrouped exactly before gcd extraction | **proved_lemma** |
| Whole beyond-root bulk has fixed-power bound `XY N^{o(1)}` | **proved_lemma** |
| `k,E` unrestricted reassembly equals `Lambda` | **proved_lemma / exact convolution identity** |
| Ordinary L2/large sieve gives the required arbitrary log saving | **refuted for audited norm placements** |
| MRT/FH/Lichtman additive-shift averages directly control the variable-slope fixed-determinant family | **theorem-hypothesis mismatch** |
| ABL uniform Titchmarsh theorem directly accepts localized `(mu*mu)` as the second coefficient | **theorem-hypothesis mismatch** |
| Blomer-Pascadi Kloosterman bilinear theorem directly controls (2) without a sign-spending transform | **theorem-hypothesis mismatch** |
| A genuine beyond-root H4 deletion collar follows from currently audited tools | **open / no** |
| G499 improves the theorem-facing obstruction | **yes: exact critical whole-outer convolution target (33)** |
| Goldbach | **OPEN** |

## Final conclusion

The full outer `(u,k)` average is **not useless**. It removes the artificial polynomial loss created by summing hard fixed-slope fibers one at a time and shows that the complete H4 bulk remains only critical, even beyond the Route195 joint root:

\[
\boxed{\mathcal S\ll XYN^{o(1)}.}
\]

But the same reorganization reveals why “more slopes” alone is not enough. Their total length is exactly the original `XY` mass, the determinant never moves away from the fixed adversarial `C`, and full `k,E` recombination recreates a prime weight. Existing averaged Elliott theorems average translations, while present Kloosterman theorems require a reciprocal/Kloosterman phase obtained only after a Cauchy/Poisson step that spends a Möbius sign.

Thus G499 finds **no certified logarithmic/subpower beyond-root collar**, but it replaces the fixed-slope obstruction by a sharper whole-family one:

\[
\boxed{
\text{beat }XYN^{o(1)}\text{ by logarithmic cancellation in the exact fixed-target convolution (2).}
}
\]

That is the weakest natural next theorem interface exposed by the full outer average. Goldbach remains open.

