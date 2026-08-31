# G642 TRACE — blind hostile duplicate of G633 I30 split-selector geometry

Date: 2026-08-31
Logical session: `s_2733311c339c27c7faf0e748`
Durable child: `goldbach-g642-260831`

## 0. Blindness fence and protocol

G642 is STRICT BLIND until `PROVISIONAL.md` is frozen read-only.

Before the provisional freeze I did **not** read:

- `outputs/G633/**`;
- `synthesis/PARENT_ROUTE_297*`;
- `synthesis/PARENT_ROUTE_298*`;
- any synthesis known to be derived from G633/Routes297--298.

Allowed starting inputs read before the freeze:

- `tasks/G642.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_252_hostile_certified_I30_close_product_double_Kloosterman.md`, SHA-256 `23d96f0be0da030c8d405161c8dcd06b6cb3d691158612594ddeccaa208fa6ca`;
- `synthesis/PARENT_ROUTE_269_parent_checked_I30_common_reciprocal_shifted_levels.md`, SHA-256 `96f8945c3ec4584ee0c01737b0a66cd43b2cee8932c69f2e70f87801ed510687`;
- `synthesis/PARENT_ROUTE_290_hostile_certified_I30_trimmed_shifted_level_core.md`, SHA-256 `51097e840397c40c4f50649c5c87acd0b969a647a5521c716c8c52544ce12ca3`.

No Lean/lake. No push. Fixed adversarial even `N`; no target averaging. No Möbius/kappa cancellation is credited after the already-positive I30 second moment.

## 1. Hostile-certified starting kernel

On the primitive far I30 core,

\[
a=l_1m_1,\qquad b=l_2m_2,\qquad d=a-b,\qquad (a,b)=1,
\]

with balanced product coefficients retained. Hence

\[
(d,a)=(d,b)=1.
\]

Route269 gives the exact common-reciprocal identity

\[
S(-A,k\bar b;a)S(A,k\bar a;b)
=S(A\bar d,k;a)S(A\bar d,k;b),
\]

and CRT gives

\[
\boxed{S(Ad,k;ab)=S(A\bar d,k;a)S(A\bar d,k;b).}
\tag{1}
\]

The Route290 normalized kernel is

\[
\boxed{
\frac{P}{ab}S(A\bar d,k;b)S(A\bar d,k;b+d),
}
\tag{2}
\]

with the trimmed dense core permitting

\[
|d|,|k|>P^{3/4-\eta},
\]

and the certified small numerator/frequency gcd restrictions.

The natural normalized family is `P^{3+o(1)}`; sufficient bound is `P^{11/4-delta+o(1)}`. The corresponding inherited sufficient energy target is

\[
\boxed{\mathcal E\ll P^{11/2-2\delta+o(1)}}
\tag{3}
\]

for a fixed small `delta>0` (and in particular one may take `delta<1/4` for the diagonal comparison below).

## 2. Independent split-selector algebra

Set

\[
c:=ab=b(b+d).
\]

For fixed `d`, `b` is a root of

\[
X^2+dX-c=0.
\]

The discriminant is

\[
\Delta=d^2+4c.
\]

On the physical selector,

\[
\boxed{
\Delta=d^2+4b(b+d)=(2b+d)^2=(a+b)^2.
}
\tag{4}
\]

Put

\[
t:=2b+d=a+b.
\]

Then the exact orbit identities are

\[
\boxed{t^2-d^2=4c,}
\qquad
\boxed{4c=(t-d)(t+d),}
\tag{5}
\]

and conversely

\[
\boxed{
b=\frac{t-d}{2},\qquad a=\frac{t+d}{2}.}
\tag{6}
\]

The parity condition is `t == d (mod 2)`. On the primitive cross-gcd face `(a,b)=1`,

\[
\boxed{(t-d,t+d)=2.}
\tag{7}
\]

The quadratic polynomial factors exactly as

\[
\boxed{X^2+dX-c=(X-b)(X+a).}
\tag{8}
\]

Therefore the quadratic algebra

\[
\mathbb Q[X]/(X^2+dX-c)
\]

is **split**, not irreducible, on every physical selector point (away from the irrelevant degenerate `t=0` case, impossible in the positive balanced sector): it is isomorphic to `Q x Q` with roots `b` and `-a`.

Thus the sparse modulus selector may be written exactly as

\[
1_{c=b(b+d)}
=1_{d^2+4c=t^2,\ t\equiv d\pmod2,\ b=(t-d)/2}
\]

on the positive orbit. The apparent quadratic geometry is a square-discriminant **split hyperbola**, not a new irreducible quadratic orbit.

### Finite diagnostics

A Python exact-integer check on 151,831 coprime positive `(a,b)` tuples verified (4)--(8), parity reconstruction, and `(t-d,t+d)=2`.

A separate direct Kloosterman enumeration checked (1) on 5,194 coprime tuples with maximum floating discrepancy below `5e-13`. These checks are diagnostic only; the identities themselves are exact algebraic consequences of CRT and elementary arithmetic.

## 3. Product-level reformulation and the selector cost

Using (1), for fixed `d,k` the two-level kernel can be compressed to

\[
S(Ad,k;c),\qquad c=ab.
\]

This produces a superficially standard fixed-numerator Kloosterman sum in the modulus `c~P^2`, but the modulus weight is sparse:

\[
\Sigma_d(c)
:=1_{d^2+4c=\square}\,1_{\sqrt{d^2+4c}\equiv d\ (2)}
\]

with the balanced coefficient still evaluated at

\[
\Gamma_{(t+d)/2,(t-d)/2}.
\]

For fixed `d` the positive map `b -> c=b(b+d)` is injective, so no multiplicity is lost at this stage. If one sums over `d` and treats the coefficient as a `c`-only array, however, one has absorbed a divisor/factor-pair family and has no right to forget the two balanced product coefficients.

## 4. Literal DFI-delta test: product-level version

A literal delta-symbol detection of the sparse selector introduces

\[
F(t,d,c):=t^2-d^2-4c=0.
\]

Since `t,d~P` and `c~P^2`, the natural delta conductor is of order `P`.

Schematic DFI expansion gives additive factors of the form

\[
e_q(r(t^2-d^2-4c))
\]

with a smooth delta weight. For odd `q`, the complete `t`-sum is a quadratic Gauss sum after completing the square, so there is genuine local square-root cancellation in that auxiliary complete sum. But this is **not yet a theorem for the physical family**:

1. the `c`-sum now contains the Kloosterman sum `S(Ad,k;c)` multiplied by an additive twist in the modulus `e_q(-4rc)`;
2. classical one-level Kuznetsov attaches to a smooth sum over moduli with fixed integer Kloosterman arguments, not directly to this moving delta-modulus twist without a further level/residue-class decomposition;
3. the delta modulus itself ranges to the natural size `q~P`, so treating residue classes modulo `q` as fixed levels is not a harmless bounded-level modification;
4. keeping the physical coefficient requires keeping `t,d` and hence `a=(t+d)/2`, `b=(t-d)/2`; collapsing to an arbitrary `c` coefficient erases precisely the balanced factorization structure the task requires us to retain.

Most importantly, because (5) is already split,

\[
(t-d)(t+d)=4c,
\]

factorizing the delta orbit to obtain two modulus variables simply returns `2b` and `2a`. Thus this product-level delta route either remains a **one-Kuznetsov problem with a sparse square-discriminant modulus selector**, or it factors back to the original two shifted levels. There is no independent irreducible quadratic orbit that provides a third source of cancellation.

No positive DFI+Kuznetsov theorem is claimed here; this is a theorem-shape audit.

## 5. Literal DFI-delta test: two-level version

Alternatively keep `a,b` independent and detect

\[
a-b-d=0
\]

by a delta symbol. Then, for fixed `d,k` and one delta frequency, the two level sums contain

\[
S(A\bar d,k;a),\qquad S(A\bar d,k;b),
\]

plus opposite additive delta twists in `a` and `b`.

The obstruction to **two literal independent Kuznetsov formulas** is exact. In the standard Kloosterman notation,

\[
S(A\bar d,k;a)=S(A,k\bar d;a),
\tag{9}
\]

but `\bar d` is the inverse of the fixed integer `d` **modulo the varying modulus `a`**. Hence neither argument pair is a pair of fixed integers as `a` varies. The same is true for `b`.

Using the shifted relation does not solve this. Since `d=a-b`,

\[
\bar d\equiv-\bar b\pmod a,
\qquad
\bar d\equiv\bar a\pmod b,
\]

which recovers exactly the original opposite-modulus coupling

\[
S(-A,k\bar b;a)S(A,k\bar a;b).
\]

Thus the common reciprocal coordinate and the opposite-modulus coordinate are two exact presentations of the same coupling. The delta symbol decouples the **additive equation** `a-b=d`, but does not make the Kloosterman numerators modulus-independent. Freezing the opposite modulus long enough to make one Kuznetsov legal discards the simultaneous `P`-scale average needed for the missing quarter-power.

Conclusion of this literal pipeline test:

\[
\boxed{
\text{DFI delta + two ordinary independent Kuznetsov formulas does not attach literally.}
}
\tag{10}
\]

This is a shape obstruction to that specific decomposition, not a theorem that every spectral/delta refinement must fail.

## 6. Energy target and same-b diagonal

The hostile-certified Route290 energy target is (3):

\[
\boxed{\mathcal E\ll P^{11/2-2\delta+o(1)}.}
\]

Opening the energy in the `b` variable, the same-`b` diagonal has certified size

\[
\boxed{\mathcal E_{b=b'}\ll P^{5+o(1)}.}
\tag{11}
\]

This exponent is also consistent with the direct raw ledger: `d,k,b` provide `P^{3+o(1)}` tuples and the square of a two-Kloosterman product is of `P^{2+o(1)}` on the gcd-trimmed central scale.

For any fixed

\[
0<\delta<1/4,
\]

we have

\[
5<\frac{11}{2}-2\delta.
\]

Hence

\[
\boxed{\text{the same-b diagonal does NOT obstruct the sufficient energy target.}}
\tag{12}
\]

The missing `P^{1/4+delta}` in the original normalized family is genuinely an **off-diagonal** problem. Any proposed delta/Kuznetsov route that spends its main effort removing the same-`b` diagonal is attacking a sector already below the target.

## 7. Blind provisional verdict

Classification before unblinding:

- split discriminant/orbit algebra (4)--(8): **proved_lemma**;
- exact CRT/common-reciprocal identity: hostile-certified input, independently finite-checked;
- product-level DFI delta produces a sparse square-discriminant modulus problem and factors back to the original levels: **proved structural observation / theorem-shape no-go for the literal pipeline**;
- two-level delta does not make both Kloosterman argument pairs fixed across their varying moduli, so two ordinary independent Kuznetsov formulas do not literally attach: **proved interface obstruction**;
- energy target `P^(11/2-2delta)` and same-b diagonal `P^(5+o(1))`: **hostile-certified Route290 ledger, independently consistency-checked**;
- same-b diagonal as the missing obstruction: **NO**;
- whole I30 closure: **OPEN**;
- Goldbach conjecture: **OPEN**.

The plausible next theorem is not a generic quadratic-orbit delta estimate. It must control the **off-diagonal shifted two-level Kloosterman covariance with a shared reciprocal parameter**, or a genuinely new sparse-modulus Kuznetsov formula that accepts the square-discriminant selector while retaining the two balanced factor coefficients.

## 8. Blind provisional freeze

`PROVISIONAL.md` was frozen read-only before any forbidden comparison.

- SHA-256: `eb1c2d3ffa6f17567410580bce730300fcc4bbdc5208933392543f333eebd010`.
- Post-freeze digest recheck: PASS.
- Only after this freeze were G633 and Routes297/298 opened.

## 9. Post-unblind comparison with G633 / Route297

G633 independently states the same central geometry:

- `c=b(b+d)` satisfies `x^2=d^2+4c` with `x=2b+d`;
- the correct algebra is split `Q x Q`, not a real-quadratic field;
- the common-reciprocal product is `S(Ad,k;c)`;
- the same-`b` energy diagonal is `P^(5+o(1))`, below the sufficient `P^(11/2-2delta+o(1))` target;
- the missing theorem is an off-diagonal two-spectrum / split relative-trace estimate preserving both balanced factorizations.

Thus the central structural claim of G633 is independently reproduced.

### 9.1 One repair to the blind route, not to G633

The blind provisional also considered a product-level delta encoding

\[
t^2-d^2-4c=0.
\]

Since this equation has natural size `P^2`, that auxiliary encoding has a natural delta parameter of order `P`. It is algebraically valid but is **not** the best theorem-facing DFI route when the task requires both balanced factorizations to remain explicit.

G633 instead keeps

\[
a=s_1c_1,\qquad b=s_2c_2,
\qquad s_i,c_i\asymp P^{1/2},
\]

and detects the product-shift equation

\[
\boxed{s_1c_1-s_2c_2-d=0.}
\tag{13}
\]

This quantity has size `T\asymp P`. The Assing--Blomer--Li primary source quotes the Duke--Friedlander--Iwaniec delta lemma in the exact form

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*}e_q(rn)\Delta_q(n),
\]

with the stated derivative bounds on `Delta_q`. Hence the coefficient-preserving theorem-facing delta conductor is

\[
\boxed{q\ll P^{1/2+o(1)}.}
\tag{14}
\]

The blind product-level `q~P` observation is therefore retained only as an alternate sparse-`c` encoding, not as the main two-Kuznetsov pipeline.

### 9.2 Exact paired DFI blocks

Applying the delta lemma to (13) and Fourier-separating the smooth delta weight forces paired one-side blocks of the form

\[
\boxed{
\mathcal K^{\pm}_{q,r}(d,k;\xi)
=
\sum_{s,c\asymp P^{1/2}}
\alpha_s^{\pm}\beta_c^{\pm}
V^{\pm}_{d,k,q,\xi}(s,c)
 e_q(\pm rsc)
 S(A\bar d,k;sc).
}
\tag{15}
\]

All common variables `q,r,d,k` must remain correlated across the two signs/sides. This is the sharper theorem interface absent from the blind provisional.

## 10. Primary-source audit of the closest Kuznetsov black box

Directly inspected:

Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, local primary TeX
`outputs/G616/sources/assing_blomer_li_2005.13915.tex`, SHA-256
`d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.

Two source interfaces matter.

### 10.1 DFI delta lemma

Their Lemma `lem4` states that for `|n|\ll T`, the delta symbol has auxiliary modulus `q\ll T^{1/2}` and the expected smooth derivative bounds. This confirms (14).

### 10.2 ABL theorem `thm-dr`

The printed theorem sums a Kloosterman-fraction family over variables `(c,d,n,r,s)` with:

- arbitrary coefficient `b_{n,r,s}`;
- a **smooth** compactly supported weight `g(c,d,n,r,s)` with derivative bounds in the modulus cofactors `c,d`;
- progression conditions modulo `q`;
- an explicit outside factor `q^{3/2}` in the bound.

This does not accept (15) as a literal black box while preserving both balanced arrays:

1. one balanced array can be placed in the arbitrary `b_{n,r,s}` coordinates, but the independent coefficient on the other modulus cofactor would have to sit in the smooth `c`-weight, violating the printed derivative interface;
2. the arithmetic product twist `e_q(rsc)` is not a smooth perturbation in the modulus cofactor; residue-class expansion exposes the theorem's progression modulus and its `q^{3/2}` cost;
3. applying the theorem separately to the `+` and `-` blocks and multiplying positive norms destroys the common `(q,r,d,k)` correlation where any new saving must live.

Therefore G633's black-box ABL no-attachment verdict is **PASS**. This is a theorem-interface statement, not a proof that a new joint Kuznetsov/relative-trace theorem cannot work.

### 10.3 Refinement of the blind fixed-argument objection

The blind provisional observed that ordinary fixed-`m,n` Kuznetsov does not literally accept `S(A\bar d,k;sc)` because `\bar d` is modulus-dependent. That observation is correct for the elementary one-cusp fixed-argument presentation, but it is not the sharp universal obstruction: generalized cusp/Kloosterman-fraction formulae can absorb more arithmetic data than that presentation suggests.

The source-level obstruction that survives hostile audit is the stronger one above: **both independent balanced modulus-factor arrays plus the DFI product twist and the required two-spectrum correlation are not simultaneously accepted by the existing black box.**

## 11. Two discriminants: no ambiguity

There are two equivalent square-discriminant descriptions, both useful.

1. Selector polynomial in `b`:
   \[
   X^2+dX-c=(X-b)(X+a),
   \]
   with discriminant
   \[
   \Delta_{\rm sel}=d^2+4c=(a+b)^2.
   \]
2. Split-algebra element `(b,a)\in Q\times Q` has trace `t=a+b`, norm `c=ab`, and algebra/orbit discriminant
   \[
   \boxed{t^2-4c=(a-b)^2=d^2.}
   \tag{16}
   \]

Thus G633's wording "split quadratic norm with discriminant `d^2`" and the blind polynomial discriminant `d^2+4c=t^2` are consistent descriptions of the same split orbit, not contradictory claims.

## 12. Final hostile verdict before artifact freeze

G633 / Route297 receives **PASS** on the central structural theorem interface.

The independently reproduced statements are:

- sparse selector is split, not irreducible;
- exact square-discriminant/orbit identities hold;
- no real-quadratic/nonsplit substitution is legitimate;
- coefficient-preserving DFI separation has conductor `P^{1/2+o(1)}` and produces paired blocks (15);
- current one-spectrum black boxes do not preserve both balanced arrays and the coupled delta twist;
- same-`b` diagonal is subcritical;
- the shortest sufficient missing estimate is the off-diagonal energy bound
  \[
  \boxed{\mathfrak E_{\rm off}\ll P^{11/2-2\delta+o(1)}}
  \]
  for some fixed `delta>0`, equivalently a gain `P^{1/2+2delta}` over raw `P^{6+o(1)}` energy.

No complete I30 estimate is proved. Goldbach remains OPEN.

## 13. Final artifact integrity

- Blind PROVISIONAL SHA-256: `eb1c2d3ffa6f17567410580bce730300fcc4bbdc5208933392543f333eebd010`
- RESULT SHA-256: `86c231c559c5db249a98c0cac8e719c33200d375ee14f19d6f45ab9bd0599e1f`
- RESULT.sha256 written: PASS.
- RESULT frozen read-only after hashing.
- Pre-freeze git diff --check: PASS.
- Secret scan: PASS, no findings.
- Durable child bound as `goldbach-g642-260831`.
