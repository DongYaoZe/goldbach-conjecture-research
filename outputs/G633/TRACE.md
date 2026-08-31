# G633 TRACE — Direct I30 shifted-level two-Kuznetsov / split relative-trace audit

Date: 2026-08-31
Durable child: `goldbach-g633-260831`
Logical session: `s_f6c24928435a96138aad88a4`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Scope and discipline

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G633.md` before writing. The child is restricted to `outputs/G633`. No Lean/lake. No push. Fixed adversarial even target; no target averaging. The Route252 object is already positive, so no Möbius/kappa sign is reused after that point.

Task objective: directly attempt a two-level Kuznetsov / delta-plus-Kuznetsov / relative-trace-formula construction for the trimmed I30 kernel

\[
S(A\bar d,k;b)S(A\bar d,k;b+d),
\]

retaining the balanced factors, far `d,k`, material-gcd trims, and sparse selector.

## 1. Files and sources read

Project sources read independently for the relevant claims:

- `synthesis/PARENT_ROUTE_252_hostile_certified_I30_close_product_double_Kloosterman.md`
- `synthesis/PARENT_ROUTE_269_parent_checked_I30_common_reciprocal_shifted_levels.md`
- `synthesis/PARENT_ROUTE_283_candidate_I30_trimmed_shifted_level_two_Kuznetsov_core.md`
- `outputs/G616/RESULT.md` and targeted `TRACE.md`
- `outputs/G569/RESULT.md` for the original balanced coefficient packet.

Primary sources directly inspected:

1. Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*, local primary TeX `outputs/G616/sources/assing_blomer_li_2005.13915.tex`.
   - inspected DFI delta lemma `lem4`;
   - inspected Kuznetsov/spectral-large-sieve theorem `thm-dr`;
   - inspected its coefficient and smoothness interface.
2. Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, local primary TeX `outputs/G616/sources/blomer_pascadi_2607.24311_main.tex`.
   - inspected fixed-modulus bilinear theorem;
   - inspected the `SL_2(Z/cZ)` trace/discriminant `Tr(g)^2-4` mechanism and quadratic-character reduction.

Additional external literature was searched as possible interfaces, but not used for any positive estimate:

- Charles Li / Andrew Knightly, arXiv:1202.0189, adelic Kuznetsov as a relative trace formula on `GL_2/Q`;
- Hieu T. Ngo, arXiv:2107.13301 / BLMS 56 (2024), positive-discriminant roots of irreducible quadratic congruences;
- Bruggeman--Miatello--Pacharoni, Kloosterman spectral sums for real quadratic fields;
- Shao--Shparlinski--Wijaya, 2026, Kloosterman sums over square-free/smooth integers;
- half-integral / theta / quadratic-root searches.

No theorem from these external searches is claimed as a positive input. Local inspected-source hashes are in `SOURCE_MANIFEST.txt`.

## 2. Recheck of the inherited hard packet

Route252 gives balanced Type-II products

\[
a=l_1m_1,\qquad b=l_2m_2,
\qquad l_i,m_i\asymp P^{1/2},
\]

with `a,b\asymp P`. The exact product diagonal is `P^(2+o(1))`. The close-product sector

\[
0<|a-b|\le P^{3/4-\eta}
\]

is bounded by `P^(11/4-eta+o(1))`; hence the hard core can impose

\[
|d|=|a-b|>P^{3/4-\eta}.
\]

Route252 also gives the exact primitive CRT transform on `(a,b)=1`.

G616 independently deletes the sparse `k` sector, so the hard core can also impose

\[
|k|>P^{3/4-\eta}.
\]

Its material-gcd deletions leave

\[
(A,a)(A,b)\le P^{1/4+o(1)},\qquad (A,k)\le P^{1/4+o(1)}.
\]

The original balanced coefficient must be retained:

\[
\alpha_{l_1}\beta_{m_1}\overline{\alpha_{l_2}\beta_{m_2}}.
\]

The natural normalized family is `P^(3+o(1))`; target `P^(11/4-delta+o(1))`. Required gain: `P^(1/4+delta)`.

Energy version: raw four-Kloosterman energy `P^(6+o(1))`; sufficient target `P^(11/2-2delta+o(1))`; same-`b` diagonal `P^(5+o(1))`. Thus diagonal has room for every fixed `delta<1/4`.

## 3. Independent exact algebra checks

Set `a=b+d`. On `(a,b)=1`,

\[
(d,b)=(a-b,b)=(a,b)=1,
\]

and similarly `(d,a)=1`; hence `(d,ab)=1`.

The Route269 common-reciprocal identity is

\[
S(A\bar d,k;b)S(A\bar d,k;b+d)=S(Ad,k;b(b+d)).
\tag{3.1}
\]

Created `outputs/G633/checker.py` to test this exactly (to floating numerical tolerance after direct finite exponential-sum evaluation). It also tests the selector identities below. Result:

- 15043 common-reciprocal/CRT instances checked;
- all passed.

Finite checks are only algebra diagnostics.

## 4. New split-selector observation

Set

\[
c=b(b+d),\qquad x=2b+d.
\]

Then

\[
x^2=(2b+d)^2=d^2+4b(b+d)=d^2+4c.
\tag{4.1}
\]

So, for fixed `d`, the sparse quadratic level can equivalently be described by the square condition

\[
d^2+4c=\square
\]

plus parity/range constraints. Conversely if `x^2=d^2+4c` and `x\equiv d (mod 2)`, then

\[
b=(x-d)/2,\qquad b+d=(x+d)/2,
\]

and `c=b(b+d)`.

More importantly, the pair `(b,b+d)` belongs to the split quadratic algebra `Q x Q`. Its trace and norm are

\[
T=2b+d=x,\qquad N=b(b+d)=c,
\]

and

\[
T^2-4N=d^2.
\tag{4.2}
\]

Thus the quadratic discriminant is a square. This is split-torus geometry, not a nonsplit real quadratic field.

This gives a clean no-go for a tempting “real quadratic norm” reinterpretation. The real-quadratic Hilbert Kloosterman trace formula literature parametrizes a genuine quadratic field/nonsplit torus. Here the quadratic algebra is already `Q x Q`; replacing it by a real quadratic field changes the orbit problem.

The same point defeats the direct use of quadratic-root Weyl-sum theorems. Ngo's 2024 paper explicitly studies an **irreducible** quadratic polynomial of positive discriminant. The split selector corresponds to square discriminant/reducible polynomial data. Therefore that theorem is the wrong hypothesis, even before coefficient and Kloosterman-modulus issues are considered.

For fixed legal `d`, `b -> b(b+d)` is injective because for `b_2>b_1`,

\[
b_2(b_2+d)-b_1(b_1+d)
=(b_2-b_1)(b_1+b_2+d),
\]

and `b_1+b_2+d\asymp P>0` on the positive dyadic packet. Hence there are only `P^(1+o(1))` selected `c` values in a `c\asymp P^2` interval. This makes the “full modulus interval” enlargement particularly dangerous.

## 5. Theta encoding considered and rejected as a black box

Equation (4.1) allows a formal square-indicator representation using the coefficient sequence of a unary theta series: selected `c` satisfy that `d^2+4c` is a square.

However this does not linearize the full I30 packet:

- the Kloosterman modulus becomes `(x^2-d^2)/4`;
- the two balanced factors are `(x-d)/2` and `(x+d)/2`;
- the coefficient is not a generic theta coefficient but carries the original independent arrays on factorizations of both factors;
- `d,k` remain material and far.

No located half-integral-weight Kuznetsov/shifted-convolution theorem accepts this packet. Therefore theta is a useful geometric label, not a closure theorem.

## 6. Delta separation: exact conductor and resulting block

To keep the balanced factors write

\[
a=s_1c_1,\qquad b=s_2c_2,
\qquad s_i,c_i\asymp P^{1/2}.
\]

The shift is

\[
n:=s_1c_1-s_2c_2-d=0.
\tag{6.1}
\]

The ABL primary source quotes the DFI delta symbol:

\[
\delta_{n=0}
=
\sum_{q\ll T^{1/2}}\frac1q
\sum_{r\bmod q}^{*}e_q(rn)\Delta_q(n),
\tag{6.2}
\]

for `|n|\ll T`, with

\[
\Delta_q^{(j)}(n)\ll_j T^{-1/2}|n|^{-j}.
\]

In the present product-shift geometry `T\asymp P`, so

\[
q\ll P^{1/2+o(1)}.
\tag{6.3}
\]

The additive character factors exactly as

\[
e_q(r(s_1c_1-s_2c_2-d))
=e_q(-rd)e_q(rs_1c_1)e_q(-rs_2c_2).
\tag{6.4}
\]

The smooth delta factor can, in principle, be Fourier-separated in the product variables. After doing so (with standard negligible tails if the inherited smooth localizers are used), each side is forced into a block of the form

\[
\mathcal K^{\pm}_{q,r}(d,k;\xi)
=
\sum_{s,c\asymp P^{1/2}}
\alpha_s^{\pm}\beta_c^{\pm}
V^{\pm}(s,c)
 e_q(\pm rsc)
 e(\pm \xi sc/P)
 S(A\bar d,k;sc).
\tag{6.5}
\]

This is the decisive interface discovered/isolated by G633.

Important: (6.5) is not asserted to have a new bound. It is the geometric block a delta-plus-two-Kuznetsov construction must transform.

## 7. Hostile check against Assing--Blomer--Li

ABL `thm-dr` assumptions were read directly. It sums a single Kloosterman-fraction family with:

- variables `c,d,n,r,s`;
- arithmetic progressions `c\equiv c0`, `d\equiv d0 (mod q)`;
- arbitrary coefficient `b_{n,r,s}`;
- a smooth `g(c,d,n,r,s)` with explicit derivative bounds;
- outside factor `q^(3/2)` in the printed estimate.

Two failures occur for a direct G633 black-box attachment.

### 7.1 Balanced modulus cofactor is not a smooth weight

In (6.5) both `alpha_s` and `beta_c` are inherited divisor-bounded Type-II arrays. ABL permits arbitrariness in its `b_{n,r,s}` indices but not an arbitrary unit-scale sequence on its modulus cofactor `c`; that coordinate is part of the smooth test function. Absorbing `beta_c` into `g` violates the derivative interface.

This sharpens G616's “one Kuznetsov is one-sided” obstruction: even a single factorized modulus `sc` does not drop into `thm-dr` with **both** balanced coefficient arrays preserved.

### 7.2 Delta twist is arithmetic at the modulus-product scale

The factor `e_q(rsc)` is not a smooth deformation of `g` when `q` ranges up to `P^(1/2)`. One may expand it by residue classes. For fixed invertible `s (mod q)`, it is an additive phase across `c (mod q)`. But using a progression theorem separately for residue classes immediately exposes the printed `q^(3/2)` penalty (and an additional residue-class aggregation cost if triangle/Cauchy is used).

At the top DFI range `q\asymp P^(1/2)`, the displayed outside progression factor is already `P^(3/4)` before the rest of the `K`-factor is evaluated. Thus the printed theorem does not, by literal residue splitting and separate norm bounds, furnish a uniform `P^(1/4+)` gain. A successful argument would have to recover this through new joint orthogonality across the two sides. This is not a theorem that no clever joint treatment can work; it is a rigorous interface failure for the current black-box attachment.

### 7.3 Separate transforms lose the desired correlation

Even if each side of (6.5) were transformed independently, bounding the two spectral outputs separately and multiplying norms erases the common `q,r,d,k` correlation. That correlation is exactly where a new saving would have to occur. A successful theorem must therefore be joint from the start or prove a genuinely bilinear spectral large sieve across the two outputs.

## 8. Hostile check against Blomer--Pascadi 2026

Primary source inspected. Its fixed-modulus reduction turns a Kloosterman matrix into a nonabelian character of `SL_2(Z/cZ)`, and for odd square-free parts expresses that character through a Jacobi symbol built from

\[
\operatorname{Tr}(g)^2-4.
\]

This is an **internal matrix-word discriminant at fixed modulus `c`**. It is not the external selector relation

\[
d^2+4c=x^2
\]

with moving `c=b(b+d)`.

Therefore it cannot be used to assert that the square selector is already controlled by the quadratic-character theorem. Its general bilinear theorem also has fixed modulus and argument boxes, not an average over the sparse moving modulus set with balanced factorization weights.

## 9. Relative trace formula geometry

Knightly--Li confirms at the conceptual level that Kuznetsov itself can be realized as a relative trace formula on one `GL_2`. This does not close G633: the present selector is split and carries two moving level/modulus factors tied by an additive equation.

The correct ambient heuristic is therefore a product/split object, morally `GL_2 x GL_2`, with a diagonal/additive period enforcing (6.1). On the spectral side one expects a correlation of two moving Kuznetsov spectra, not a single spectrum with a modified local test function.

This explains why real-quadratic Hilbert modular formulae are not merely quantitatively weak; they attach to the wrong algebra. The split algebra `Q x Q` is already the product group situation.

## 10. Exact off-diagonal energy

Define

\[
\mathcal C_{d,k}
=
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
K_{d,k}(b+d)K_{d,k}(b),
\]

where

\[
K_{d,k}(c)=S(A\bar d,k;c).
\]

Then

\[
\sum_{d,k}|\mathcal C_{d,k}|^2
=\mathfrak E_{\rm diag}+\mathfrak E_{\rm off},
\]

with

\[
\mathfrak E_{\rm off}
=
\sum_{d,k}\sum_{b_1\ne b_2}
\Gamma_{b_1+d,b_1}\overline{\Gamma_{b_2+d,b_2}}
W_1\overline{W_2}
K_{d,k}(b_1+d)K_{d,k}(b_1)
\overline{K_{d,k}(b_2+d)K_{d,k}(b_2)}.
\tag{10.1}
\]

The diagonal is `P^(5+o(1))`. Therefore a theorem proving

\[
\mathfrak E_{\rm off}
\ll P^{11/2-2\delta+o(1)}
\tag{10.2}
\]

closes the G616 energy target for any fixed `delta>0` in the intended small range.

This is the shortest honest missing estimate. Any relative-trace formula is useful only insofar as its spectral side proves (10.2).

## 11. Spectral shape forced by the delta block

Applying two hypothetical Kuznetsov transforms to (6.5) would produce two spectra with:

- common DFI modulus/character pair `(q,r)`;
- common material `(d,k)`;
- cusp/level data depending on the internal modulus factor `s_i` and the reciprocal parameter `d`;
- spectral coefficients inheriting `alpha_{s_i}`, `beta_{c_i}` rather than arbitrary compressed `Gamma`.

The missing estimate is therefore a two-spectrum shifted-convolution / large-sieve inequality over these common parameters. It is not the usual one-spectrum Deshouillers--Iwaniec large sieve, nor a fixed-level spectral reciprocity statement.

A source-legal future theorem should explicitly accept the pretrace blocks (6.5), or present an equivalent product-`GL_2` relative trace formula, and prove that the off-diagonal spectral contribution satisfies (10.2).

## 12. Other literature checks

### Ngo 2024

Useful only as a no-go comparator. The theorem concerns roots of an irreducible quadratic polynomial with positive discriminant. G633's selector has square discriminant / split algebra. Hypothesis mismatch is structural.

### Real quadratic Kloosterman spectral sums

Bruggeman--Miatello--Pacharoni-type results average Kloosterman sums over ideals/elements in a genuine real quadratic field and use a Hilbert modular spectral formula. G633's quadratic algebra is split. No direct identification.

### Recent square-free/smooth Kloosterman sums

Shao--Shparlinski--Wijaya 2026 treats Kloosterman/trace-function sums with special argument/integer sets (not the present variable-modulus split selector with two balanced product coefficients). No direct theorem target match was found.

### Unary theta

Square selector can be encoded, but the modulus and balanced weights then become quadratic/shifted in the theta index. No located half-integral theorem keeps all variables at required strength.

## 13. What was NOT proved

- No power saving on the full primitive far I30 core was proved.
- No product-`GL_2` relative trace formula with the required local test functions was constructed rigorously to the spectral side.
- No theorem proving (10.2) was found.
- No target averaging was introduced.
- No coefficient sign after the positive second moment was spent.
- No full-modulus positivity enlargement was used.

## 14. Main new contribution of G633

The main advance is conceptual but exact:

1. the sparse selector `b(b+d)` is a **split quadratic norm** with square discriminant `d^2`;
2. this identifies real-quadratic/nonsplit trace formulae as the wrong geometry;
3. DFI separation exposes the exact joint one-level block (6.5), including the bilinear additive twist `e_q(rsc)` and conductor `q<=P^(1/2+o(1))`;
4. the current ABL interface fails both on the arbitrary balanced modulus cofactor and on the delta twist;
5. the required new theorem is a product/split two-spectrum correlation whose shortest sufficient consequence is (10.2).

That is a stricter and more actionable statement than the previous generic “two-Kuznetsov needed” label.

## 15. Final classification

**Candidate direction:** construct a genuinely split `GL_2 x GL_2` relative trace formula / joint Kuznetsov transform for (6.5), not a real-quadratic Hilbert substitution.

**Open analytic estimate:** (10.2).

**I30:** OPEN.

**Goldbach:** OPEN.

## 2A. Independent recheck of the G616 trims actually used here

These are rederived here rather than merely inherited.

### Sparse `k`

For fixed `k`, write `D=(A,k)`. Weil gives

\[
|S(A\bar d,k;a)S(A\bar d,k;b)|
\ll P^{1+o(1)}(D,a)^{1/2}(D,b)^{1/2}.
\]

Using

\[
(D,n)^{1/2}\le \sum_{h\mid D,\ h\mid n}h^{1/2}
\]

and divisor-subpower size of the divisor set of the fixed polynomial-size `A,k`, one gets

\[
\sum_{n\asymp P}(D,n)^{1/2}\ll P^{1+o(1)}.
\]

Thus the balanced `(a,b)` family for one fixed `k` costs `P^(3+o(1))` before the completion factor and `P^(2+o(1))` after `P/(ab)=P^(-1+o(1))`. Any `k` set of cardinality `K` therefore costs

\[
P^{2+o(1)}K.
\]

Taking `K=P^(3/4-eta)` gives `P^(11/4-eta+o(1))`. Hence the deletion `|k|<=P^(3/4-eta)` is independently recovered.

### Numerator gcd layer in `a,b`

For exact `h_a=(A,a)`, `h_b=(A,b)`, put `H=h_ah_b`. Divisibility by `h_a,h_b` leaves at most

\[
P^{2+o(1)}/H
\]

balanced product-value pairs. The mean gcd factor in `k` is divisor-subpower after summing `k\ll P`; Weil gives product scale `P^(1+o(1))`; the completion factor is `P^(-1+o(1))`. Hence

\[
\mathcal M(H)\ll P^{3+o(1)}/H.
\]

Therefore `H>=P^(1/4+eta)` is below `P^(11/4-eta+o(1))`, recovering the stated survivor

\[
(A,a)(A,b)<=P^{1/4+o(1)}.
\]

### Large `(A,k)`

If `(A,k)>=T`, then some divisor `t|A`, `t>=T`, divides `k`. For `|k|\ll P`, the union bound over `t|A` gives at most

\[
P^{1+o(1)}/T
\]

such frequencies. With the already rechecked per-frequency cost `P^(2+o(1))`, choosing `T=P^(1/4+eta)` gives

\[
P^{11/4-eta+o(1)}.
\]

Thus `(A,k)<=P^(1/4+o(1))` is independently recovered.

### Sparse `d`

For one fixed `d`, there are `P^(1+o(1))` legal product pairs and `P^(1+o(1))` material `k`; product Weil scale is `P^(1+o(1))`, followed by the `P^-1` completion normalization. Hence one `d` costs `P^(2+o(1))`, so any `d` set of cardinality `P^(3/4-eta)` is likewise negligible at `P^(11/4-eta+o(1))`.

These rechecks use only Weil, divisor counting, and the Route252 normalization. No coefficient sign is used.


## 16. Completion record

- `RESULT.md` frozen read-only.
- `RESULT.md` SHA-256: `5664463E0CFD3CFB3974DED90FA65C85B8E71FC92897AC4F6273F17BECE745FF`.
- Hash file: `RESULT.sha256`.
- Finite checker: 15043 CRT/common-reciprocal cases PASS; split-selector identity PASS.
- Secret scan: PASS, zero findings.
- Markdown/whitespace sanity: PASS.
- `git diff --check -- outputs/G633`: no diagnostics (G633 tree is untracked).
- Scope: this child wrote only `outputs/G633`; unrelated output trees appearing concurrently were not modified.
- No Lean/lake. No push.

### Durable child closure

`python -m lws child-complete goldbach-g633-260831 --completion-ref sha256:5664463E0CFD3CFB3974DED90FA65C85B8E71FC92897AC4F6273F17BECE745FF --json` succeeded:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- protocol revision: `1`;
- generation: `0`.

A preceding diagnostic `lws inspect` hit a transient LSM session-state version mismatch (`version 2`, CLI expected `1`), but the narrow durable `child-complete` path itself succeeded without rewriting/downgrading that state. No mathematical artifact was changed in response to the orchestration mismatch.
