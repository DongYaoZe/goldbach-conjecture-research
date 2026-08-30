# G479 TRACE — H4 beyond-joint-root two-Möbius / product-difference audit

Date: 2026-08-30
Durable child: `goldbach-g479-260830`
Logical session: `s_958f09079a829b87ffe179ca`
Session run: `r_4415fcd7b90c1933fba4395e`

## T00 — protocol and durable bind

Started a NEW Local Shell logical session in Goal mode and bound

```text
goldbach-g479-260830 session=s_958f09079a829b87ffe179ca
```

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G479.md`. The task file contained a few encoding/control artifacts, so after the MCP text reader classified it as binary I reread the file with explicit PowerShell UTF-8. The mathematical task was unambiguous.

G479 has no sibling-blindness restriction. The target is fixed adversarial `N`; no target averaging is allowed. Route195 was to be treated as the current conductor-lift frontier, and the task asks what happens beyond the joint square root.

No Lean/lake command and no push were used.

## T01 — project ancestry read

Read:

- `synthesis/PARENT_ROUTE_195_hostile_certified_repaired_H4_conductor_lift.md`;
- `outputs/G443/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_192_H4_signed_conductor_lift_target.md`;
- `synthesis/PARENT_ROUTE_199_wave15_acceptance_live_map.md`.

The normalized H4 equation is

\[
Ek+Bun=C,
\qquad B=A_0J,
\qquad C=N/(gFH),
\]

with retained sign `mu(E)mu(u)mu(n)` and scales

\[
X\asymp V/(HJ),
\qquad Y\asymp N/(gAV).
\]

Using `A=FA_0`, the scale relation is

\[
BXY=C.
\]

Route195 reaches the joint-root corridor `E<=sqrt(XY)L^{-D}` under its explicit lower-length/occupancy guards. G479 starts beyond this frontier.

## T02 — first correction: fixed k=2 is a boundary layer

Complementary switching is exact:

\[
E=(C-Bun)/k.
\]

G443 correctly observed that `k=1` vanishes because of `log 1=0` and that `k=2` is the first possible nonzero two-Möbius slice. G479 asked whether that first slice is already the primitive mass-scale obstruction.

It is not, near the joint root.

For `E~Q` and `k<=K0`,

\[
0<C-Bun=kE\ll K_0Q.
\]

Since `C=BXY`, this confines `un` to a one-sided product strip of thickness

\[
\Delta\asymp K_0Q/B
\]

below `XY`. For each `u~X` the `n` interval contains `O(Delta/X+1)` points; summing over `u` gives `O(Delta+X)`. The divisor multiplicity in `k` is only `N^{o(1)}`. Therefore

\[
\mathcal H_{Q,k\le K_0}
\ll (K_0Q/B+X)N^{o(1)}.
\]

Natural complementary length:

\[
K\asymp C/Q\asymp BXY/Q.
\]

Thus any initial fraction `K0<=K L^{-A}` is logarithmically negligible with spare Route195 lower-length margin. In particular `k=2` is negligible whenever the complementary family is long, including the relevant near-joint-root regime.

Classification: **proved counting lemma**.

## T03 — fixed-k signed energy

For one fixed `k`, Fourier inversion of

\[
kE+Bun=C
\]

separates an `E` exponential polynomial and a product `un` polynomial. Parseval gives

\[
\|A_k\|_2^2\ll Q.
\]

Grouping the product polynomial by `t=un` gives coefficients bounded by `tau(t)` and therefore

\[
\|D\|_2^2\ll XY(\log N)^{O(1)}.
\]

Hence

\[
T_k\ll (QXY)^{1/2}(\log N)^{O(1)}.
\]

This is enough to show every fixed `k` is sub-mass while `Q=o(XY)`, but summing it absolutely over `K~BXY/Q` gives

\[
B(XY)^{3/2}Q^{-1/2},
\]

which is not an H4 closure beyond the joint root.

Classification: **proved fixed-component energy lemma; absolute bulk restoration fails**.

## T04 — exact k,E reassembly

For every integer `m>1`,

\[
\sum_{kE=m}\mu(E)\log k=\Lambda(m).
\]

This is `mu*log=Lambda`. Therefore the full complementary divisor family is not a free averaging parameter; reassembling it reconstructs a prime-weighted reflected object. A Matomäki–Radziwiłł-style shift average cannot simply be identified with averaging `k`.

Classification: **exact identity / structural guardrail**.

## T05 — bulk parametrization

The real hard range is

\[
k\asymp K=C/Q.
\]

For fixed `(u,k)`, write

\[
d=(Bu,k),\quad a=Bu/d,\quad b=k/d,\quad C'=C/d.
\]

If `d|C`, the equation becomes

\[
bE+an=C',
\]

with `(a,b)=1`. Hence

\[
E=E_0-at,
\qquad n=n_0+bt.
\]

The common parameter length is

\[
T_{u,k}\asymp\min(Q/a,Y/b),
\]

and on generic gcd layers with `u~X`, `k~BXY/Q`,

\[
T_{u,k}\asymp Q/(BX).
\]

Thus the exact inner object is a two-Möbius affine correlation

\[
\sum_t\mu(n_0+bt)\mu(E_0-at),
\]

where both slopes usually grow with `N` and the determinant is tied to the fixed target `C/d`.

This is more precise than calling the obstruction simply a `k=2` fixed-target correlation.

## T06 — primary Chowla/Elliott audit

Downloaded and inspected primary PDFs under temporary `outputs/G479/sources`.

### Matomäki–Radziwiłł–Tao

*An averaged form of Chowla's conjecture*, arXiv:1503.05121.

SHA-256:
`8A2633B1594615FE0C340BBCA01AD059BE5BD66D3495BD028E7E9D2264F1E688`.

Theorem 1.1 averages over additive shifts. Theorem 1.6 permits bounded fixed linear coefficients and still averages additional shifts. The G479 `(u,k)` family changes slopes, not only shifts, and the slopes grow with `N`; no fixed-target theorem follows.

### Tao logarithmic Elliott

*The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422.

SHA-256:
`467329AE414B669808555FDDF131BE3BC07025777AE3AF8CCDEA6E98DB6722E9`.

Theorem 1.2 has fixed affine coefficients and logarithmic averaging. The paper explicitly states that the logarithmic averaging is needed by its method and is not known how to remove there. G479 needs unweighted pointwise fixed-N control with growing coefficients.

### Tao–Teräväinen almost-all-scale result

*The structure of correlations of multiplicative functions at almost all scales...*, arXiv:1809.02518.

SHA-256:
`488B266BDF62ADF9DA8759717646B534339A5AC86B519072A3E370735FB01608`.

Corollary 1.13 gives binary unweighted Elliott for fixed distinct shifts outside a set of logarithmic Banach density zero. Corollary 1.14 includes Möbius/Liouville. An adversarial fixed Goldbach target may lie on an exceptional scale, and the G479 affine slopes are not fixed.

### Klurman–Mangerel–Teräväinen 2023

*On Elliott's conjecture and applications*, arXiv:2304.05344.

SHA-256:
`82B6B6B8290C7F36115794CBFCC987E8DF4AC2447BD41232D740198FDEF8E6A5`.

The source treats fixed distinct shifts and obtains vanishing along a set of scales of full upper logarithmic density. Again the quantifiers do not cover adversarial fixed `N` or growing G479 coefficients.

A targeted current web/arXiv search through August 2026 did not identify a later theorem with the exact stronger quantifiers needed here. This is recorded only as a negative search result.

## T07 — large-modulus progression audit

Primary source: Ben Green, *A note on multiplicative functions on progressions to large moduli*, arXiv:1604.04481.

SHA-256:
`A0D643D0E88B34AAACE726EF09FA1FDE23D1A82666E4C50BA48FA4E640670AA9`.

Theorem 1.1 applies to almost all **prime** moduli and one fixed residue integer, up to `Q<X^{1/2+1/78-o(1)}`. Corollary 1.2 includes Möbius/Liouville.

The H4 residue for fixed `u` is

\[
n\equiv C(Bu)^{-1}\pmod E,
\]

and varies with `E` (and `u`). Green explicitly remarks that allowing the residue to vary with `q` for `Q>X^{1/2}` is not known by that method. Composite H4 `E` is also outside the printed theorem. Therefore the `1/78` improvement does not create a legal H4 beyond-root collar.

## T08 — Kloosterman / trace-function audit

Primary source: Korolev–Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, arXiv:1804.01337.

SHA-256:
`00FFDAE19F3AD7063AA4A833BBEA78BEFECD4F8DEE358E3D456EF05FF36364AC`.

Theorem 2.1 gives, for one prime modulus `p`, a fixed nonexceptional bounded-conductor trace function `K`, and length `N>=p^{1/2+epsilon}`,

\[
\sum_{n\le N}\mu(n)K(n)
\ll N\frac{\log\log p}{\log p}.
\]

This is a useful near-miss but does not match the composite `E` family, varying outer reciprocal data, two Möbius factors, or fixed-target determinant of G479. No exact one-trace-function transform was found.

## T09 — dispersion audit

E-dispersion gives

\[
u_1n_1-u_2n_2=hE,
\qquad h\ne0.
\]

For `Q>sqrt(XY)`, the natural frequency satisfies

\[
|h|\ll XY/Q<sqrt(XY).
\]

But this is an autocorrelation of the product-convolution coefficients

\[
a(t)=\sum_{un=t}\mu(u)\mu(n),
\]

not a shift correlation of one bare Möbius sequence. Early Cauchy also discards `mu(E)` and reproduces the positive energy barrier. The MRT short-shift theorem therefore does not insert directly into this product-difference family.

## T10 — exact missing theorem

Recorded three equivalent theorem interfaces in RESULT:

1. joint `k~C/Q` complementary-divisor estimate with total `O_A(XYL^{-A})` beyond `Q>sqrt(XY)`;
2. growing-coefficient fixed-determinant binary Elliott estimate for the parametrized linear forms;
3. signed product-difference estimate retaining enough sign structure in `u_1n_1-u_2n_2=hE`.

Any proof that estimates each fixed `k` separately and then sums absolute values is insufficient. Any dispersion proof that erases `mu(E)` before crossing the energy barrier also does not solve the assigned problem.

## T11 — finite algebra checks

First attempted a checker using `sympy`; the hardened workbuddy Python environment does not contain that module, so the run failed immediately without project writes.

Reran with a self-contained Möbius/factorization implementation. PASS:

```text
PASS: Lambda reassembly m<=499; Parseval boxes=3; exact small-k solutions checked= 1502
```

The checker confirms only finite algebra/combinatorics, not the infinite analytic estimates.

## T12 — conclusion before freeze

- `k=2` as the first nonzero slice: **exact but not the mass-scale obstruction near joint root**.
- small-k initial segment: **proved negligible by boundary-layer counting**.
- fixed-k energy: **proved `sqrt(QXY)` model bound**.
- full k bulk: **not controlled by summing fixed-k bounds**.
- bulk reduction: **exact growing-coefficient two-linear-form Möbius correlation**.
- MRT/Tao/almost-all Elliott: **wrong quantifiers**.
- Green large-modulus theorem: **fixed prime modulus residue interface mismatch**.
- Korolev–Shparlinski trace theorem: **fixed prime trace interface mismatch**.
- unconditional region beyond `sqrt(XY)`: **none obtained**.
- Goldbach: **OPEN**.

Final freeze, hash, scope, and durable completion are recorded after the temporary source directory is removed.
