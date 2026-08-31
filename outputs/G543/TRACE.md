# G543 TRACE — independent primary-source audit of the two-split MPSSh attachment

Date: 2026-08-31
Local Shell logical session: `s_d686c60ff26c3b5c5a124aea`
Goal plan: `17a0ee1499ef489d88dda0d8fbfc2634`

## 0. Protocol / infrastructure note

- Read `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Read `tasks/G543.md`, SHA-256 `5faf8c6a17c8d3a42c936294913817cfbd5174d9101cee8b4d8806194a30eff8`.
- Task requires fixed adversarial even `N`, source-first hostile audit, no target averaging, component-vs-whole discipline, writes only under `outputs/G543`, no Lean/lake, no push, and while infrastructure is under repair: **no Git, no Python, no Python LWS CLI**.
- Before the task packet was successfully read, I followed the previous-batch convention and made one attempted Python LWS bind call for `goldbach-g543-260831`. It returned `unknown child dispatch` and did not bind/register the child. After reading G543's explicit prohibition, no further Python/Python-LWS/Git command was invoked. Registry completion is therefore deferred as the packet instructs.
- All mathematical checks after task read used Local Shell file tools, PowerShell, `pdftotext`/`pdftoppm`, and visual source inspection only.

## 1. Blindness fence

G543 requires that before a provisional **source memo** is frozen, the following remain unread:

- `outputs/G526/*`;
- Route229;
- Route234.

This fence was obeyed.

Before source freeze I independently inspected:

1. MPSSh 2020 primary TeX (`arXiv:2003.03493`), from a cached primary copy only;
2. MPSSh's own discussion of translated reciprocal interval energy and its citation to Cilleruelo--Garaev;
3. the primary Cilleruelo--Garaev arXiv record/source interface;
4. the already public inherited Route200/G489 geometry only to identify the physical Type-III variables, without G526/Route229/234.

I wrote `SOURCE_PROVISIONAL.md` and froze it read-only before opening any blinded file.

Frozen source memo SHA-256:

`d98330c5127367df1621e8c7b9ea8223937125b452baec1347fb6fe3efe5ea51`.

Sidecar: `SOURCE_PROVISIONAL.sha256`.

## 2. Primary MPSSh theorem — exact interface

Child-owned snapshot:

`outputs/G543/sources/mpssh_2003.03493.tex`

SHA-256:

`f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`.

Paper:

S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski,
*Bounds of Trilinear and Trinomial Exponential Sums* (2020), Theorem 6.1 (`thm:STsums`).

Primary definitions, lines 313--350 of the TeX:

- arbitrary sets `X,Y,Z subset F_p`;
- unary weights `alpha_x,beta_y,gamma_z`, each bounded by one in sup norm;
- the unary sum is `sum alpha_x beta_y gamma_z e_p(x y z)`;
- the paper separately defines a more general pair-weight `T` sum.

Primary Theorem 6.1, lines 812--829:

For the unary sum, under the displayed condition

`Y <= p^(1/2)`,

it gives

`S <=~ p^(1/4) X^(3/4) Y^(21/26) Z^(1/2) E^x(Z)^(1/8)`.

There is **no** theorem condition `X>=Y>=Z`; this ordering belongs to older-context discussion, not to this theorem.

The energy-bearing role is **Z**. The only displayed cardinality restriction on the unary theorem is on **Y**.

The source defines `<=~` at TeX lines 424--425 as `<= p^(o(1))`.

Therefore any claimed fixed-power deletion must be strictly inside its final exponent line.

## 3. Source-memo correction discovered after unblinding

The frozen source memo first followed an authentic MPSSh example for sets

`{z^{-1}+a : z in I}`

and its use of Cilleruelo--Garaev. That source path is valid for **shifted reciprocals**, and MPSSh derives

`E^x <= Z^(7/2)p^(-1/2+o(1)) + Z^(2+o(1))`,

which is cleanly `Z^(2+o(1))` for `Z<=p^(1/3)`.

After the source memo was frozen, G526 was opened. Its actual two-split sets are instead

`(I+c)^(-1)`,

i.e. **inverses of translated intervals**, not shifted reciprocals `I^{-1}+a`.

This distinction matters for provenance. G526 correctly uses the stronger primary interval source Ayyad--Cochrane--Zheng (ACZ), not the weaker Cilleruelo--Garaev shifted-reciprocal route.

Thus the provisional source memo requires a provenance correction, but the G526 mechanism itself does not.

## 4. Primary ACZ audit — arbitrary translated interval energy

Child-owned source:

`outputs/G543/sources/ayyad_cochrane_zheng_1996.pdf`

SHA-256:

`a208233520373a89b64ae6c8f93b29276a284eaa8fb3e529ea6093374d72ea6a`.

Paper:

A. Ayyad, T. Cochrane, Z. Zheng,
*The congruence x1 x2 = x3 x4 (mod p), the equation x1 x2 = x3 x4 and mean values of character sums*.

The PDF is image-only; pages 1--2 were visually inspected from task-local renderings `acz_p1.png`, `acz_p2.png`.

The abstract and Theorem 1 state the box may have **arbitrary size and position**. For a box

`B={x in Z^4 : a_i <= x_i < a_i+B_i}`

that does not meet a coordinate plane modulo `p`, Theorem 1 gives

`|B cap V| = |B|/p + O(sqrt(|B|) log^2 p)`

for the congruence `x1 x2 = x3 x4 mod p`.

Taking four copies of one interval `I` of length `L` gives exactly

`E^x(I) << L^4/p + L^2 log^2 p`.

For a unit interval image, inversion preserves multiplicative energy exactly:

`E^x(I^(-1))=E^x(I)`.

A translated interval `(I+c)` is still an arbitrary-position interval. If its reduction modulo `p` wraps, it is split into at most two ordinary intervals; if it contains zero, primitive support removes that one nonunit point. These are constant/subpower costs only.

Therefore the actual two-split energy condition is

`L^2 < p`

(with fixed power room for clean `L^(2+o(1))` usage), not `L<=p^(1/3)`.

This is strictly stronger than the provisional Cilleruelo--Garaev route and is exactly the source G526 claims.

## 5. Independent reconstruction of the two-split CRT interface

Inherited hostile-certified balanced Type-III geometry:

`q=p r ~ N^(1/2)`,

`p=N^(1/2-rho+o(1))` prime,

`r=N^(rho+o(1))`,

`9/16 < beta < 7/12`,

`0<=rho<=2 beta-1`,

`d,ell,k ~ T=N^(beta/3)`.

On primitive support `(d ell k,pr)=1`, CRT gives

`e_pr(K overline(d ell k))`

`= e_p(K overline(r) overline(d ell k)) e_r(K overline(p) overline(d ell k))`.

Split exactly two variables modulo `r`:

`d=a+r x`, `ell=b+r y`, leaving `k` unsplit.

Modulo `r`, the second factor becomes

`e_r(C_{a,b} overline(k))`,

which is a bounded **unary coefficient in k**.

Modulo `p`, write `c_a=a overline(r)`, `c_b=b overline(r)`. Then

`d = r(x+c_a) (mod p)`,

`ell = r(y+c_b) (mod p)`,

and the prime-field phase is

`e_p(A (x+c_a)^(-1) (y+c_b)^(-1) k^(-1))`

with fixed `A=K overline(r)^3`.

For `A!=0 mod p`, multiply the long theorem set by `A`. MPSSh allows arbitrary sets, so this dilation preserves cardinality and the unary weight interface. No energy penalty is introduced because the energy-bearing role remains one short set; even if dilation were applied there, nonzero scalar dilation preserves multiplicative energy.

The theorem-facing set sizes are therefore

`(T,L,L)`,  `L=T/r`.

Exactly two splits are minimal for the unary `S` interface:

- zero splits: residual coefficient depends on three variables;
- one split: residual coefficient is genuinely pairwise in the two unsplit variables;
- two splits: residual coefficient is unary;
- three splits: residual coefficient is constant, but the third split is unnecessary.

## 6. Weight legality

The physical coefficients remain unary after the residue restriction and inverse bijections:

- `mu(d)` is bounded by 1;
- `Lambda(ell)` is divided by `log(2T)` before theorem use, costing one logarithm and leaving sup norm <=1;
- the inherited `k` coefficient is unary/divisor-bounded and is normalized at `N^(o(1))` cost;
- `e_r(C_{a,b} overline(k))` is a modulus-one unary twist;
- smooth dyadic/tensor localizers are separated with only logarithmic/subpower overhead.

No sign cancellation is credited. Fixed adversarial `N` remains fixed.

## 7. Optimal long/short assignment and source-size conditions

Use

`X=T`, `Y=L`, `Z=L`.

This is source-legal and optimal for the main unary attachment:

- the long set sits in X, which has no displayed `sqrt(p)` restriction;
- `Y=L` is short and must satisfy `L<=sqrt(p)`;
- `Z=L` is short and carries the ACZ multiplicative energy.

At exponent level

`L=N^(beta/3-rho)`.

The MPSSh condition `L<=p^(1/2)` is

`beta/3-rho <= 1/4-rho/2`.

The ACZ clean-energy condition `L^2<p` is

`2 beta/3-rho < 1/2`.

On the final claimed polygon `beta<39/68`, `rho>=0`, both have fixed power room. At the beta intercept and rho=0 the margins are respectively

`1/17` and `2/17` in N-exponent.

Also `r<T` throughout the polygon; its worst wall margin is `13/80`. The long set itself is far shorter than `p`.

Hence no hidden size/order hypothesis cuts the claimed cells.

## 8. Exact unequal residue-family restoration

For one residue pair `(a,b)`, let the actual quotient lengths be `L_a,L_b`. Using the MPSSh unary theorem and ACZ energy gives

`|S_ab| << p^(1/4) T^(3/4) L_a^(21/26) L_b^(3/4) N^(o(1))`.

Do **not** replace all `L_a,L_b` by a common worst value and then forget the theorem powers. Restore the actual residue families by concavity:

`sum_a L_a^(21/26) << r^(5/26) T^(21/26)`,

`sum_b L_b^(3/4) << r^(1/4) T^(3/4)`.

Thus the full two-split residue-pair packet is

`p^(1/4) T^(30/13) r^(23/52) N^(o(1))`.

The residual restoration exponent is exactly

`5/26 + 1/4 = 23/52`.

Relative to the original Type-III volume `T^3`, the MPSSh factor is

`p^(1/4) T^(-9/13) r^(23/52) N^(o(1))`.

Substitute

`p=N^(1/2-rho)`, `T=N^(beta/3)`, `r=N^rho`.

The relative exponent is

`1/8 - 3 beta/13 + 5 rho/26`.

The hostile-certified Route200 deficit is

`Delta_200=(16 beta-9)/24`.

Adding it gives

`(-39+68 beta+30 rho)/156`.

Therefore the exact strict deletion line is

`68 beta + 30 rho < 39`.

No correction to the inequality is needed.

## 9. Three-split comparison

The same effective unary MPSSh powers sum to `30/13`.

Three splits restore

`r^(3-30/13)=r^(9/13)`.

Two splits restore only `r^(23/52)`.

The improvement is

`r^(9/13-23/52)=r^(1/4)`.

After conversion to the common denominator 156, this lowers the rho coefficient by

`156*(1/4)=39`,

so the hostile-certified three-split line

`68 beta+69 rho<39`

becomes exactly

`68 beta+30 rho<39`.

At beta=9/16 the residual ceiling improves

`1/92 -> 1/40`.

The beta intercept remains `39/68`.

## 10. Zero/principal, nonunit, and exceptional numerator audit

### Zero / principal frequency

MPSSh is attached only to the inherited **nonzero material-frequency** balanced Type-III component. The `h=0` / principal term is not silently included; it remains in the already audited Route125/135 principal bookkeeping. No new positive residual power is introduced by the two-split theorem because this sector is outside its claim.

### Nonunits

Primitive support `(d ell k,pr)=1` removes nonunit denominator classes before the reciprocal theorem. The inverse maps are injective on the remaining unit sets. Residue classes with nonunit denominators are absent rather than restored absolutely.

### Exceptional numerator A=0 mod p

For nonzero material frequency the numerator is `A` proportional to `Nh`. The frequency length is strictly shorter than the giant prime `p`; hence `p|h` is impossible for nonzero material `h`. Therefore `p|A` forces `p|N`.

A fixed adversarial `N` has only O(1) giant prime divisors of this size. Absolute restoration of such exceptional giant primes costs at most `N^(beta+rho+o(1))`. On the active two-split polygon this exponent is maximized at the old wall and equals `47/80<1`, so the sector is fixed-power negligible. It does **not** restore a positive residual power threatening the claimed deletion.

## 11. Strictness and subpower losses

The source has:

- MPSSh `p^(o(1))` notation;
- ACZ `log^2 p` interval-energy loss;
- `Lambda` normalization/logarithmic factors;
- smooth/Mellin/tensor/dyadic bookkeeping of logarithmic or `N^(o(1))` size.

A fixed positive margin

`39-68 beta-30 rho > c >0`

absorbs all of these. Equality is not certified. An N-dependent approach to the boundary with vanishing margin is not part of the theorem.

## 12. Exact PowerShell guardrail

Because G543 forbids Python, all exact arithmetic checks were implemented in

`outputs/G543/check_g543.ps1`.

SHA-256:

`0aa934b74136d839440ff3b8334aabb685bda73b1042a5de27325febed91dec3`.

Output:

`G543 POWERSHELL CHECK PASS`

It verifies:

- theorem T exponent `30/13`;
- two-split residue exponent `23/52`;
- relative exponent `1/8-3 beta/13+5 rho/26`;
- final line `68 beta+30 rho<39`;
- three-split line `68 beta+69 rho<39`;
- wall ceilings `1/40` and `1/92`;
- physical-ceiling intersection below the post-wall strip;
- MPSSh and ACZ source-size margins;
- exceptional-sector exponent `<1`;
- witness `(113/200,1/200)` surplus `43/15600`.

## 13. Post-freeze sibling/route comparison

Only after `SOURCE_PROVISIONAL.md` was read-only and hashed did I open:

- G526 RESULT/TRACE;
- Route229;
- Route234.

Line-by-line comparison found:

1. G526 uses the same exact MPSSh unary theorem and long/short assignment.
2. G526's actual energy source is ACZ, which the present audit visually checked from primary pages 1--2.
3. G526's `r^(23/52)` restoration is exactly reproduced.
4. G526's translation to `68 beta+30 rho<39` is exactly reproduced.
5. Route229 labels the two-split chain a parent-checked candidate specifically awaiting an independent hostile duplicate. G543 supplies that duplicate.
6. Route234 names G526 as a Wave21 promotion gate and repeats the infrastructure instruction to avoid Git/Python and defer registry completion if needed.

The only repair found is to G543's own provisional source provenance: Cilleruelo--Garaev is a valid source for a different shifted-reciprocal set, while ACZ is the correct sharper source for the actual inverse-translated intervals. G526 itself already used ACZ correctly.

## Final audit classification

**PASS.**

The target two-split MPSSh component line survives unchanged:

`68 beta+30 rho<39`

with fixed positive margin.

No whole-U1 or Goldbach claim follows. Goldbach remains OPEN.

## 14. Final freeze / scope record

- Authored-text integrity was checked before freeze. A JSON-escape form-feed artifact in five intended LaTeX `\frac` sequences of `RESULT.md` was detected and repaired before hashing; the final file has zero replacement/control characters and no trailing whitespace.
- `RESULT.md` is frozen read-only.
- Frozen RESULT SHA-256: `583960455735bea8ea08c34669abaf6b0b3134b4d3ab75cf8458d0494f9228b1`.
- `RESULT.sha256` matches the frozen file.
- Blind `SOURCE_PROVISIONAL.md` remains read-only with SHA-256 `d98330c5127367df1621e8c7b9ea8223937125b452baec1347fb6fe3efe5ea51`.
- `check_g543.ps1` reran after final content repair and printed `G543 POWERSHELL CHECK PASS`.
- Local Shell secret scan of `outputs/G543` was clean.
- Recursive PowerShell scope listing confirmed all project artifacts created by this child are under `outputs/G543`.
- No Git, Python, or Python LWS CLI was invoked after the G543 packet was read. No Lean/lake and no push were run.
- Durable LWS registry `child-complete` remains **deferred**: the one pre-packet bind attempt had already failed with `unknown child dispatch`, and the task packet explicitly forbids the Python LWS CLI during the current infrastructure repair. This is an administrative deferral, not an incomplete mathematical artifact.
