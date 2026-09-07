# G1055 TRACE — structured low-entropy bounded-skeleton M2 theorem

Date: 2026-09-01 (+08:00)  
Logical session: `s_a20f2ce45b21d48517e8707f`

## T00 — task resolution and protocol

The user supplied the Goldbach task directory.  Direct-opened:

- `tasks/G1055.md`, SHA-256 `4af50b1e93c0e7991aac7811a36c88dd7216e407022b6fa3c74e2b9ed4abc9d9`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

G1055 has no STRICT BLIND fence.  A new Local Shell logical session was started:

`s_a20f2ce45b21d48517e8707f`.

A four-step Goal plan was created.  No browser mutation was needed.

Task objective: attack G992's bounded giant-prime skeleton plus nonsmooth mesoscopic tail; seek a specialized reciprocal theorem or iterate a deterministic decomposition until a logarithmic gain appears; if this fails, return the sharpest obstruction and weakest sufficient successor theorem.

## T01 — frozen G992 survivor

Directly read frozen G992 RESULT/TRACE.

G992 hash:

`ba3d09e7856d6f31340bf477c31126254d1f44231fea873711aebe0f08e67faa`.

For one lift scale `X=Q/s`, fixed `k>=2`, threshold

`T=X^(1/(4k))`,

and subpower smoothness boundary

`Y=exp((log X)^a)`, `0<a<1/2`,

G992 leaves the exact nonsmooth low-entropy survivor

`r=A q m'`,

where

- `1<=omega(A)<=k-1`;
- every prime in A is at least T;
- `A>X^(1/2+3/(4k))`;
- `Y<q=P+(m)<T`;
- `m=q m'` and `P+(m')<q`.

G992's smooth-tail harmonic theorem is

`sum_{m<=Z, sf, P+(m)<=Y} 1/m << (log Y)^2`.

This is a frozen positive input.

## T02 — exact physical and reciprocal coordinates

Read frozen G868 and G926.

G868 hash:

`215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`.

G926 hash:

`38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f`.

G868 clean fixed-level majorant:

`|T_r| << P sqrt(Hr)/log P`.

After full conductor density and the physical Route125 logarithm this lands exactly at the clean `Q^2` wall.  Therefore a new conductor-density factor or signed cross-level factor is necessary.

G926 additive reciprocity uses

`u=s p1 p2`

and turns the top-shell varying-conductor phase into a reciprocal phase modulo the physical composite modulus u.  The source conductor length is `Q=u^(6/7..7/8)` on M2.

## T03 — first attempt: iterate the G992 decomposition

The natural first question was whether the survivor might become logarithmically sparse after one more deterministic tail decomposition.

Instead of immediately peeling another prime, tested the simplest legal subfamily of the survivor.

Fix

`gamma=1/(4k)`, `T=X^gamma`, `Z=T/2`,

and let

`M(X)={m<=Z: m squarefree, P+(m)>Y}`.

For each m, complete the conductor with one prime ell in

`X/m < ell <= 2X/m`,

and put

`r=ell*m`.

This construction is canonical enough to test whether the low-entropy survivor is actually sparse.

## T04 — exact inclusion in the G992 survivor

For `m<=T/2`, any completing prime satisfies

`ell > X/m >= 2 X^(1-gamma)`.

For k>=2,

`1-gamma >= 1/2+3 gamma`,

because this inequality is equivalent to k>=2.

Thus

`ell > X^(1/2+3/(4k))`.

Also ell>T>m, so `(ell,m)=1` and r is squarefree.

Under the exact G992 block algorithm:

- ell is one singleton giant block;
- every prime of m is below T;
- their total product is m<T, so they never complete a small composite block;
- the canonical block count is exactly 1<k.

Hence the skeleton is exactly `A=ell` and the tail is exactly m.  Since `P+(m)>Y` and `P+(m)<=m<T`, setting `q=P+(m)` gives the exact G992 survivor form

`r=ell*q*m'`.

No sign or positivity is used in this inclusion.

## T05 — harmonic mass of squarefree nonsmooth tails

Needed a lower bound for

`sum_{m in M(X)} 1/m`.

Used an elementary squarefree harmonic estimate.  Every nonsquarefree n is divisible by p^2 for some prime p, so

`sum_{n<=Z, nonsf} 1/n <= H_Z sum_p 1/p^2`.

Without importing zeta(2),

`sum_p 1/p^2 <= sum_{n>=2}1/n^2 <= 1/4 + integral_2^infty t^-2 dt = 3/4`.

Therefore

`sum_{n<=Z, sf}1/n >= H_Z/4`.

Frozen G992 gives

`sum_{n<=Z, sf, P+(n)<=Y}1/n << (log Y)^2=(log X)^(2a)`.

Because `2a<1` while `log Z=gamma log X+O(1)`, subtracting the smooth tails gives

`sum_{m in M(X)}1/m >>_k log X`.

This is a new elementary lemma.

## T06 — primary prime-counting source and correction audit

To convert harmonic tail mass into a conductor lower count, needed a uniform lower bound for primes in `[z,2z]`.

Primary/current source audit:

Pierre Dusart, *Explicit estimates of some functions over primes*, Ramanujan Journal 45 (2018), 227--251, DOI `10.1007/s11139-016-9839-4`.

The cached earlier primary TeX is

`outputs/G766/sources/Dusart_Estimates2.tex`

with SHA-256

`684c06ddd78deb4b7a7a6d0b3d275fc9fb3d8c1cca6e3acb8cdd8c9d9763befc`.

Directly inspected its displayed bounds

`pi(x)>=x/(log x-1)` for x>=5393,

and

`pi(x)<=x/(log x-1.1)` for x>=60184,

plus the stronger expansion bounds.  The current 2018 article contains corresponding/current Section 5 bounds, including Corollary 5.3.

Correction audit was not skipped.  Dusart's author publication page explicitly links a correction dated 26 February 2018.  The correction states that two typing errors occur in published Theorem 3.5 and prints the corrected psi(x) theorem.  It does not replace the Section 5 pi(x) corollary used here.

The current two-sided pi bounds imply for sufficiently large z

`pi(2z)-pi(z) >> z/log z`.

No target average enters this use of prime distribution.

## T07 — positive-density conductor theorem

For m in M(X), `z=X/m >= 2X^(1-gamma)`, so the dyadic prime lower bound is uniform:

`#{ell prime: X/m<ell<=2X/m} >> X/(m log X)`.

The representation `r=ell*m` is unique because ell>m, hence ell is the largest prime factor of r.

Summing over m gives

`#D(X) >> X/log X * sum_{m in M(X)}1/m >> X`.

Therefore the exact G992 nonsmooth low-entropy survivor contains a positive-density one-giant-prime core.

This is the decisive G1055 theorem.

Important interpretation: this is a lower bound for the number of legal conductors, not a lower bound for the oscillatory M2 sum.  It proves that conductor sparsity cannot be the missing mechanism.

## T08 — deterministic decomposition obstruction

A further deterministic prime peel or dyadic factor partition is a one-count reparameterization of the same positive-density family.

If every resulting cell is estimated by absolute values and cardinality, summing those cell bounds restores the original count.  Hence pure anatomy cannot transform the positive-density set into a global `L^-delta` density set.

Bounded peel depth may create fixed-omega sparse sectors, but the unbounded-depth complement recreates the same high-factor-count low-entropy tail lower down.

Conclusion: the deterministic-decomposition branch is exhausted as a source of a *counting* logarithm.  Future decomposition is useful only if it exposes variables for an analytic cancellation theorem.

## T09 — sign location

On the one-giant core

`r=ell*m`,

so exactly

`mu(r)=-mu(m)`.

Thus the giant skeleton prime supplies only a constant -1.  All nontrivial conductor-Mobius oscillation lives in the tail m.

This matters: the positive-density obstruction says skeleton primality cannot be credited with a second density log; a successor must exploit `mu(m)` and/or reciprocal oscillation before positivity.

## T10 — primary Fouvry--Shparlinski theorem inspection

The closest obvious arbitrary-modulus reciprocal-prime theorem was audited directly from the primary paper:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arithmetica 150 (2011), 285--314, DOI `10.4064/aa150-3-5`.

Cached primary PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Direct extraction of printed p.301 confirmed Theorem 3.3:

`sum_{u~U} max_(b,u)=1 |S_u(b;x)| << (U^(13/10)x^(3/5)+U^(13/12)x^(5/6)) U^eps`

uniformly for `1<=x<=U^(3/2)`.

The modulus is an arbitrary integer.  Therefore the theorem passes the basic modulus-class test for `u=s p1p2`.

Publisher/Mathdoc metadata was checked; no correction notice affecting this theorem was encountered.  G1055 uses the theorem only as a negative interface comparison.

## T11 — F-S after G926 reciprocity

Use the most favorable reciprocal orientation:

`u=s p1 p2 ~ U`, `U=Q^(2 beta+o(1))`.

On the one-giant core, for fixed m the skeleton prime has length

`x~Q/m`.

The primitive numerator can be swallowed by F-S's maximum.  The semiprime modulus set is a subset of all u~U, so enlargement to the full modulus family is legal.  For fixed s and separated physical prime cells, product multiplicity is bounded.

Restore m positively up to

`T=Q^(gamma+o(1))`, `gamma=1/(4k)`.

First term:

`U^(13/10) Q^(3/5) sum_{m<=T}m^(-3/5)
 << U^(13/10)Q^(3/5)T^(2/5)`.

Second term:

`U^(13/12) Q^(5/6) sum_{m<=T}m^(-5/6)
 << U^(13/12)Q^(5/6)T^(1/6)`.

Thus

`E1=13 beta/5+3/5+2 gamma/5`,

`E2=13 beta/6+5/6+gamma/6`.

At the smallest and therefore most favorable M2 beta=4/7,

`13 beta/5+3/5 = 73/35 = 2+3/35`,

`13 beta/6+5/6 = 29/14 = 2+1/14`.

Both already exceed Q^2 by fixed powers before the positive gamma terms and before any inherited restoration budget.

Therefore the black-box F-S reciprocity attachment fails uniformly throughout M2.

## T12 — F-S in the original conductor-modulus orientation

Second natural orientation: keep conductor r~Q as F-S modulus, take one physical prime p2~P as the reciprocal-prime variable, and restore p1 trivially.  H^-1 cancels the trivial h count.

Powers:

`F1=13/10+8 beta/5`,

`F2=13/12+11 beta/6`.

At beta=4/7:

`F1=31/14`,

`F2=179/84`.

This is worse than the reciprocal orientation.  Hence simply swapping F-S coordinates does not produce the missing logarithm.

## T13 — weakest sufficient successor theorem

Because G868 is exactly at Q^2, a successor needs only logarithmic cross-level cancellation.

Defined the theorem-facing target in RESULT Section 10: uniformly on the exact G992 survivor and every legal cell,

`|sum_r mu(r) Xi_{r,s} physical_packet(r)|
 <= L^-eta sum_r P sqrt(Hr)/log P`

before level positivity.

After exact G868 lift/physical restoration, this gives clean `Q^2 L^-eta`.  To pay a known inherited restoration budget `L^C_rest` and retain a final `L^-delta`, it is enough to prove `eta>C_rest+delta`.

On the one-giant positive-density core the reciprocal form is

`-mu(m) e_{s p1 p2}(-B h \bar ell \bar m)`.

Thus the theorem should act jointly on `(m,ell,p1,p2,h)` and must exploit tail Möbius and/or bilinear reciprocal cancellation.  An L1 modulus average with positive m-restoration is provably too weak by T11.

For general bounded skeleton, designate one canonical giant prime and absorb at most k-2 remaining giant primes into bounded auxiliary skeleton data.  Uniformity in this data plus one-count dyadic restoration is a sufficient full-survivor interface.

## T14 — diagnostics

Created dependency-free `outputs/G1055/checker.py` and ran it with Python.

Output:

```text
GIANT_SKELETON_EXPONENT_IDENTITY_PASS
FS_RECIPROCITY_GAP_TERM1 3/35
FS_RECIPROCITY_GAP_TERM2 1/14
FS_DIRECT_EXPONENTS 31/14 179/84
SQUAREFREE_HARMONIC_UNION_BOUND 3/4
DUSART_DYADIC_LOWER_SANITY_PASS
ALL_G1055_DIAGNOSTICS_PASSED
```

The checker verifies exact rational exponent bookkeeping and elementary inequalities only.  It is not used as proof of the infinite theorem.

## T15 — evidence discipline and final status

Positive new theorem status:

- one-giant structural inclusion: `proved_lemma`;
- nonsmooth tail harmonic lower bound: `proved_lemma`;
- positive-density survivor theorem: `proved_lemma`, literature-dependent on audited explicit prime-counting bounds;
- deterministic counting route to a global negative log: `refuted` by positive density;
- Fouvry--Shparlinski black-box attachment in both natural orientations: insufficient by fixed power;
- bounded-skeleton reciprocal logarithmic theorem: `open`, stated as successor interface.

No target averaging.  No Lean/lake.  No push.  No shared synthesis file edited.  All writes are confined to `outputs/G1055`.

M2 remains OPEN.  Binary Goldbach remains OPEN.
