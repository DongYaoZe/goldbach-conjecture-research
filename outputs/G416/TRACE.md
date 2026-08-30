# G416 TRACE — blind hostile squarepart × first-crossing promotion audit

Date: 2026-08-30
Durable child: `goldbach-g416-260830`
Logical session: `s_26d4eae90c21fcaf15f7b7f1`
Active run: `r_34f50bb5492643ffaaaf42e5`
Write scope: only `outputs/G416`.

## T00 — discipline

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G416.md` first.
- Bound fresh durable Goal session to `goldbach-g416-260830`.
- Before freezing `PROVISIONAL.md`, obeyed blindness exactly: did **not** read `outputs/G402/*`, Route172, or derived squarepart-first-crossing synthesis.
- Blind inputs were restricted to certified Routes153/156/158/160/161/169 and the primary Fouvry--Shparlinski source, as required.
- No Lean/lake. No push.
- Fixed even target `N` remained fixed throughout.

## T01 — primary source audit

Primary cached PDF:

É. Fouvry and I. E. Shparlinski, *A ternary quadratic form over primes*.

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`

Independently read primary Lemma 2.3 p.294, Lemma 2.4 p.295, Corollary 2.6 pp.295--296.

Literal interface recorded:

- `(a,q)=1`;
- outer integer variable and one arbitrary inner coefficient sequence `beta_m`;
- variable inner cutoffs `M_l`;
- source lengths `L,M<=q`;
- Corollary 2.6 bound
  `Q^(5/4)L^(1/2)M^(3/4)+QLM^(3/4)` after the q-family is restored.

## T02 — blind squarepart rederivation

Write `m=u v^2`, `V=N^nu`, `U=N^sigma`, `sigma=beta-2nu`, and first-crossing kernel factors `D=N^lambda`, `E=N^(sigma-lambda)`.

For fixed `v`, Corollary 2.6 plus complete `V` restoration gives independently

`E1=5/8+3beta/4-nu/2-lambda/4`,

`E2=1/2+3beta/4-nu/2+lambda/4`,

and after swapping orientations

`E3=5/8+beta/2+lambda/4`,

`E4=1/2+beta-nu-lambda/4`.

No second `V` factor appeared.

Combining `Ei<1` with literal source lengths gave the general Route160 windows, then in `0<=nu<beta-1/2` simplified them exactly to

`W1=(3beta-2nu-3/2, 2-3beta+2nu)`

and

`W2=(4beta-4nu-2, 3/2-2beta)`.

Both have width

`w=7/2-6beta+4nu`

and shift

`h=beta-2nu-1/2`.

They are reflected by `lambda -> sigma-lambda`.

## T03 — blind true pure-tiny cap

The physical theorem-good set on a fixed `(beta,nu)` block is `G=W1 union W2`. Its leftmost open-limit good exponent is

`a*=min(3beta-2nu-3/2, 4beta-4nu-2)`.

Equivalently:

- if `sigma>=1/2`, `a*=3beta-2nu-3/2`;
- if `sigma<=1/2`, `a*=4beta-4nu-2`.

This defines only the pure-tiny no-good branch `P+(u)<=N^(a*+o(1))`; gap-prime and upper-complement no-good fibers were kept separate.

## T04 — blind first-crossing interval packing

Used the certified Route169 random-permutation first-crossing partition. For threshold `Y=N^T`, every crossing divisor exponent lies in an interval of width `a*`:

`T<lambda<=T+a*+o(1)`.

The two FS windows have equal width `w` and relative displacement `h`. Therefore the maximal connected good-component length is

- `C=w+|h|` if `|h|<w`;
- `C=w` if `|h|>=w`.

A fixed-margin crossing placement exists iff

`C>a*`.

This is both necessary and sufficient for the current two-window first-crossing architecture.

Solving the inequalities from scratch produced the strict wedge:

- `1/2<beta<9/16`: `0<=nu<beta-1/2`;
- `9/16<=beta<7/12`: `2beta-9/8<nu<beta-1/2`;
- `7/12<=beta<9/14`: `(11beta-6)/10<nu<beta-1/2`;
- `9/14<=beta<13/20`: `(5beta-3)/2<nu<beta-1/2`;
- `13/20<=beta<3/4`: `(20beta-11)/16<nu<beta-1/2`.

The first two lines are equivalent to the compact G402-style first branch `nu>2beta-9/8` plus physical `nu>=0`.

Exact-rational blind checker: compared the unsimplified criterion `C>a*` with the piecewise formula on 64,740 rational cells; zero mismatches.

## T05 — why the beta projection reaches 3/4

A symmetric crossing interval is optimal only while the good windows overlap in the relevant way. At large beta they separate. Forcing the crossing interval to remain centered would put it through the central bad gap and create an artificial earlier wall.

The correct optimization puts the complete interval inside one disjoint FS window; the complementary factor lands in the reflected window.

Final-regime width:

`(beta-1/2)-(20beta-11)/16=(3-4beta)/16`.

Thus the strict beta projection is exactly `beta<3/4`, collapsing at `beta=3/4`.

## T06 — blind restoration audit

### Repeated prime powers

`kappa(p)=-2`, `kappa(p^2)=1`, `kappa(p^e)=0` for `e>=3`; hence `m=u v^2` uniquely and `kappa(m)=kappa(u)`.

### Coprimality

The first-crossing support has `(d,e)=1`. Expanding

`1_(d,e)=1 = sum_{c|d,e} mu(c)`

and scaling both FS variables by `c` produces factors `c^(-5/4)` and `c^(-7/4)` in the two Corollary-2.6 terms, hence an absolutely summable gcd family. Fixed-v outer restrictions can likewise be expanded over divisors of `v`; source lengths only shorten. Inner restrictions stay in the arbitrary coefficient slot.

### Frequency

Material Poisson frequency length is governed by total `m~N^beta`, not kernel `U`; at root `H~N^(beta-1/2+o(1))`. Original Poisson prefactor cancels the material frequency family at power scale. No hidden `V`, `U`, or frequency factor remains.

### Numerator descent

Exact numerator gcd descent commutes with multiplication by the unit `v^-2`. The large-descent tail is

`N^(beta-nu+max(lambda,sigma-lambda)+o(1))`,

saving on

`2beta-3nu-1<lambda<1-beta+nu`.

Direct algebra showed the whole physical good set `W1 union W2` lies inside that interval, so descent does not shrink the wedge.

### Physical modulus overlap

Kept distinct from numerator descent. The theorem is only on the reduced Route153/160/161 reciprocal component. Unreduced original `(q,m)>1` anatomy remains separate and is not promoted here.

## T07 — blind provisional freeze

Wrote the complete independent verdict to `outputs/G416/PROVISIONAL.md` before any G402/Route172 access.

Frozen read-only SHA-256:

`dcdc585b31ef85a90b15daa3d0047d38d6c082727ac7f60d7ff9453bb3ba05c6`

The frozen provisional was not modified after unblinding.

## T08 — legal unblinding and comparison

After the provisional freeze, read:

- `outputs/G402/RESULT.md` SHA-256 `e399754e8bde6211d4a5bf1823de360902528b25c2852c49eaf95b93e9bc52be`;
- `outputs/G402/TRACE.md` SHA-256 `ca5a95fa93029bcc9eda718ff8a851e0cc500f95e57ad9437be46ed1bcb08af5`;
- `PARENT_ROUTE_172_wave10_live_obstruction_map.md` SHA-256 `3f063385fe5e3b10ce74299bc5dc0cfd8908f5058637687d9a65c59b232ae98d`.

Comparison showed exact agreement on the substantive theorem. The only presentation difference was that the blind provisional split the first lower-envelope branch at `beta=9/16`, whereas G402 kept the algebraically equivalent condition `nu>2beta-9/8` and let `nu>=0` handle the negative part.

G402 also recorded explicit threshold choices and the useful extra condition `T>a*`, ensuring a genuinely composite selected divisor.

## T09 — post-unblind hostile threshold check

Independently checked G402's explicit thresholds rather than importing them:

- `T=3/4-beta` for `beta<7/12`;
- `T=1-3beta/2+nu` for `7/12<beta<13/20`;
- `T=3/4-beta` for `13/20<beta<3/4`.

On 6,687 exact-rational feasible cells verified simultaneously:

- `T>a*`;
- full crossing interval covered by `W1 union W2`;
- `T+a*<sigma`;
- `T+a*<1/2`;
- `sigma-T<1/2`;
- both endpoints of both FS windows lie inside the large-descent tail-saving interval.

Result: `PASS hostile explicit-threshold/source/descent cells 6687`.

Exact checkpoint widths:

- beta `9/16`: width `1/16` above the strict lower wall (with nu=0 itself critical);
- beta `7/12`: lower `1/24`, upper `1/12`, width `1/24`;
- beta `9/14`: lower `3/28`, upper `1/7`, width `1/28`;
- beta `13/20`: lower `1/8`, upper `3/20`, width `1/40`.

## T10 — transitions

For `nu>beta-1/2`, direct squarepart counting gives

`N^(1/2+beta-nu+o(1))`,

so first crossing is unnecessary. Equality is a critical transition collar.

At `u=1`, `m=v^2`, `nu=beta/2`, `kappa(m)=1`; direct counting gives

`N^(1/2+beta/2+o(1))`,

saving for every fixed `beta<1`.

## T11 — final classification before freeze

- G402 reduced-component pure-tiny squarepart wedge: **blind hostile PASS**.
- Exact beta projection of current architecture: **beta<3/4**.
- Hidden V/frequency/selector/descent loss shrinking it: **NO**.
- Physical modulus overlap: **separate scope; not deleted**.
- Other no-good squarepart anatomy: **not deleted**.
- Whole H5: **OPEN**.
- Goldbach: **OPEN**.

Final freeze/hash/scope validation follows after RESULT is frozen.
