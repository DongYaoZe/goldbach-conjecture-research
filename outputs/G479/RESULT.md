# G479 RESULT — beyond-joint-root H4: the fixed k=2 slice is thin, but the bulk is a growing-coefficient fixed-target two-Möbius problem

Date: 2026-08-30
Durable child: `goldbach-g479-260830`

## Verdict

**PARTIAL POSITIVE STRUCTURAL LEMMA + NEGATIVE BEYOND-JOINT-ROOT CERTIFICATE. Goldbach remains OPEN.**

Starting from the hostile-certified normalized H4 equation

\[
Ek+Bun=C,
\qquad B=A_0J,
\tag{479.1}
\]

with retained sign

\[
\mu(E)\mu(u)\mu(n),
\tag{479.2}
\]

and physical scales

\[
X\asymp \frac{V}{HJ},
\qquad
Y\asymp \frac{N}{gAV},
\qquad
XY\asymp \frac{N}{gAHJ},
\tag{479.3}
\]

one has at scale level the exact normalization relation

\[
\boxed{BXY=C.}
\tag{479.4}
\]

G479 finds an important correction to the obstruction picture inherited from G443:

> **The first nonzero complementary slice `k=2` is not itself an `XY`-scale hard barrier near the joint root.**

Indeed, for `E~Q`, every fixed or sufficiently short initial `k` range forces `Bun` into a thin boundary layer immediately below `C`. The whole initial complementary segment is therefore small by counting alone. Moreover each individual fixed `k` slice has an elementary signed `L^2` bound

\[
\boxed{
T_k\ll (QXY)^{1/2}N^{o(1)}.
}
\tag{479.5}
\]

The genuine hard component is the **bulk complementary range**

\[
\boxed{k\asymp K:=C/Q\asymp BXY/Q.}
\tag{479.6}
\]

For fixed `(u,k)` this bulk is exactly a two-linear-form Möbius correlation with coefficients growing with `N`. Writing

\[
d=(Bu,k),\quad a=Bu/d,\quad b=k/d,\quad C'=C/d,
\]

the solutions of

\[
bE+an=C'
\]

are

\[
\boxed{
n=n_0+bt,
\qquad
E=E_0-at,
}
\tag{479.7}
\]

with common parameter length, on generic root layers,

\[
\boxed{T\asymp Q/(BX).}
\tag{479.8}
\]

Thus the theorem-facing core is a fixed-adversarial-target correlation

\[
\boxed{
\sum_t \mu(n_0+bt)\mu(E_0-at),
}
\tag{479.9}
\]

where `a=Bu/d` and `b=k/d` vary over large families and normally grow with `N`. Current audited Chowla/Elliott, short-average, large-modulus progression, and Möbius-trace-function theorems do not supply the required uniform unweighted estimate with arbitrary logarithmic saving.

No unconditional nonempty deletion region **beyond**

\[
Q\asymp \sqrt{XY}
\]

is proved by G479. The Route195 joint-root corridor remains the current certified frontier. Beyond it, the exact missing input is a genuinely joint signed theorem of the type isolated in §9.

---

## 1. Exact H4 starting packet

The hostile-certified Route195 ancestry gives, after the exact H4 gcd normalizations,

\[
Ek+Bun=C,
\qquad B=A_0J,
\qquad C=\frac{N}{gFH}.
\tag{479.10}
\]

The full sign contains

\[
\mu(E)\mu(u)\mu(n)
\]

up to fixed outer Möbius factors. The physical free lengths are (479.3). Since `A=FA_0`,

\[
BXY
\asymp
A_0J\cdot \frac{V}{HJ}\cdot\frac{N}{gF A_0V}
=\frac{N}{gFH}=C,
\]

which is (479.4) at the normalized dyadic scale.

Route195 controls the signed conductor-lift corridor up to

\[
Q\le \sqrt{XY}L^{-D}
\]

under its explicit lower-length and occupancy hypotheses. G479 begins beyond that joint root and does not re-prove or enlarge Route195.

Complementary divisor switching is exact:

\[
\boxed{E=\frac{C-Bun}{k}.}
\tag{479.11}
\]

The `k=1` term is killed by the inherited `log k` weight. G443 therefore identified `k=2` as the first *possible* nonzero two-Möbius slice. G479 distinguishes “first nonzero” from “first mass-scale obstruction.”

---

## 2. New proved lemma: the small-k complementary edge is thin

Fix a dyadic reduced-modulus block

\[
E\asymp Q.
\]

If

\[
1\le k\le K_0,
\]

then (479.10) gives

\[
0<C-Bun=kE\ll K_0Q.
\tag{479.12}
\]

Using `C=BXY` at scale level, the product `un` is confined to a one-sided strip of thickness

\[
\Delta\asymp K_0Q/B
\]

below `XY`. For each `u~X`, the number of possible `n` is

\[
O\!\left(\frac{\Delta}{X}+1\right)
\]

on average over the dyadic `u` interval; summing `u~X` gives

\[
O(\Delta+X).
\]

For each `(u,n)` the number of eligible complementary divisors is at most `tau(C-Bun)=N^{o(1)}`. The inherited logarithmic weight and smooth/finite-prime factors cost only `N^{o(1)}` at this level. Hence:

### Lemma G479.A — small-k edge deletion

For every normalized H4 block with `E~Q`,

\[
\boxed{
\mathcal H_{Q,\,k\le K_0}
\ll
\left(\frac{K_0Q}{B}+X\right)N^{o(1)}.
}
\tag{479.13}
\]

The natural complementary length is

\[
K_{\max}\asymp C/Q\asymp BXY/Q.
\tag{479.14}
\]

Therefore, if

\[
K_0\le K_{\max}L^{-A_0},
\]

then

\[
\frac{K_0Q}{B}\ll XYL^{-A_0}.
\]

Under the Route195-style lower-length assumptions, the extra `X` boundary term is also logarithmically negligible after requesting spare powers because `X=XY/Y` and `Y` is a sufficiently large fixed power of `L`.

In particular:

\[
\boxed{\text{the fixed slice }k=2\text{ is negligible near the joint-root frontier.}}
\tag{479.15}
\]

This does **not** say every fixed-k slice is harmless when `Q` is so large that `C/Q=O(1)`. In that far exterior, the entire complementary family itself has bounded length and a fixed `k` may again carry macroscopic mass. The present lemma is the relevant correction in the beyond-joint-root collar where `K=C/Q` is still long.

---

## 3. New fixed-k energy bound

For one fixed positive `k`, suppress harmless smooth factors and write

\[
T_k
=\sum_{\substack{E\sim Q,\ u\sim X,\ n\sim Y\\kE+Bun=C}}
\mu(E)\mu(u)\mu(n)W.
\tag{479.16}
\]

Fourier inversion gives a model integral

\[
T_k=\int_0^1 A_k(\alpha)D(\alpha)e(-C\alpha)\,d\alpha,
\]

where

\[
A_k(\alpha)=\sum_{E\sim Q}c_E e(kE\alpha),
\qquad |c_E|\le1,
\]

and

\[
D(\alpha)=\sum_{u\sim X}\sum_{n\sim Y}c_{u,n}e(Bun\alpha),
\qquad |c_{u,n}|\le1.
\]

Parseval gives

\[
\|A_k\|_2^2\ll Q.
\]

For the product polynomial, grouping by `t=un`,

\[
\|D\|_2^2
\le
\sum_{t\asymp XY}\tau(t)^2
\ll XY(\log N)^{O(1)}.
\]

Thus Cauchy **inside one fixed-k component** yields

\[
\boxed{|T_k|\ll (QXY)^{1/2}(\log N)^{O(1)}.}
\tag{479.17}
\]

This is a real signed fixed-k estimate. It is useful because it shows again that `k=2` is below the natural `XY` scale whenever `Q=o(XY)`.

But summing (479.17) absolutely over the full bulk length

\[
K\asymp C/Q\asymp BXY/Q
\]

would cost

\[
K(QXY)^{1/2}
\asymp
B\frac{(XY)^{3/2}}{Q^{1/2}},
\tag{479.18}
\]

which is not the desired `XYL^{-A}` in the beyond-root geometry. The bulk therefore **must be estimated jointly in `k`**. The fixed-k lemma is a localization diagnostic, not a closure theorem.

---

## 4. Exact reassembly explains why k is not a free averaging variable

If the dyadic `E` restriction and H4 structural selectors are removed, then for every integer `m>1`,

\[
\boxed{
\sum_{kE=m}\mu(E)\log k=\Lambda(m).
}
\tag{479.19}
\]

Indeed this is the standard convolution identity

\[
\mu*\log=\Lambda.
\]

Thus summing `k,E` back together in (479.11) reconstructs a reflected prime-weight object. With `E~Q`, one gets a truncated version of the same divisor identity.

Consequently the `k`-average cannot be treated as an independent Matomäki–Radziwiłł additive-shift average. Its exact arithmetic meaning is part of the original prime/Möbius structure. Any method that obtains a saving by pretending the complementary divisor is a generic free shift must explain how it avoids simply reassembling (479.19).

A finite exact checker independently verified (479.19) for every `2<=m<500`, the fixed-k product-energy Parseval identity on three finite dyadic boxes, and 1,502 exact small-k solutions satisfying the boundary strip (479.12).

---

## 5. The real bulk: growing-coefficient binary Elliott geometry

On the hard range put

\[
k\asymp K:=C/Q.
\tag{479.20}
\]

Fix `(u,k)` and set

\[
d=(Bu,k),
\qquad a=Bu/d,
\qquad b=k/d,
\qquad C'=C/d.
\tag{479.21}
\]

If `d\nmid C`, there are no solutions. Otherwise `(a,b)=1` and every solution of

\[
bE+an=C'
\tag{479.22}
\]

has the exact parametrization

\[
\boxed{
E=E_0-at,
\qquad n=n_0+bt.
}
\tag{479.23}
\]

The common available `t` length is

\[
T_{u,k}\asymp \min(Q/a,Y/b).
\tag{479.24}
\]

On generic gcd layers with `u~X`, `k~BXY/Q`, both sides match at power scale:

\[
\boxed{T_{u,k}\asymp Q/(BX).}
\tag{479.25}
\]

The signed inner object is therefore exactly

\[
\boxed{
\sum_{t\in I_{u,k}}
\mu(n_0+bt)\mu(E_0-at)W_{u,k}(t).
}
\tag{479.26}
\]

Its determinant is tied to the fixed target:

\[
a n_0+b E_0=C'.
\]

Unlike standard two-point Chowla, both slopes `a,b` generally grow with `N`, and their intercept relation varies with the outer `(u,k)` while the Goldbach target stays fixed.

This is the precise primitive barrier beyond the joint root.

---

## 6. Chowla / Elliott / short-average audit

### Matomäki–Radziwiłł–Tao averaged Chowla

Primary source: K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.

Theorem 1.1 averages the correlation over additive shifts `h_1,...,h_k` in intervals of length `H`. Theorem 1.6 allows bounded fixed linear coefficients `a_j<=A` and then still averages additional shifts `h_j`.

G479 cannot map `(u,k)` to these shift variables:

- `u,k` determine the **slopes** in (479.26), not merely additive shifts;
- the coefficients grow with `N`;
- the fixed target `C` is not averaged;
- the required final estimate needs arbitrary logarithmic saving after restoring all H4 outer ledgers.

The paper itself emphasizes that its method exploits the averaging in the shift parameters and that much stronger short-shift gains are beyond that method. Thus MRT supplies no legal bulk estimate here.

### Tao logarithmically averaged two-point Chowla/Elliott

Primary source: T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422.

Theorem 1.2 treats two fixed affine forms and uses logarithmic averaging. The source explicitly notes that the logarithmic averaging is needed in the argument and is not known how to be removed there.

Even before the weight issue, G479 has coefficients `a,b` varying and growing with `N`. Thus the theorem cannot be invoked uniformly on (479.26).

### Tao–Teräväinen and Klurman–Mangerel–Teräväinen unweighted results

Tao–Teräväinen, *The structure of correlations of multiplicative functions at almost all scales...*, Corollary 1.13, gives binary unweighted Elliott for **fixed distinct shifts** outside a set of logarithmic Banach density zero. Their Corollary 1.14 includes Möbius/Liouville variants.

Klurman–Mangerel–Teräväinen, *On Elliott's conjecture and applications* (2023), likewise obtains two-point cancellation for fixed shifts along a set of scales of full upper logarithmic density.

These do not suffice for G479 because:

1. the Goldbach target is adversarial and pointwise; it may lie on an exceptional scale;
2. the theorem-facing slopes/intercepts in (479.26) vary with `N,u,k` rather than being one fixed shift pattern;
3. `o(1)` along almost-all scales is not the uniform arbitrary-logarithmic saving required by the H4 packet.

Hence current unweighted Elliott progress does not close the bulk.

---

## 7. Large-modulus multiplicative-function audit

Primary source: B. Green, *A note on multiplicative functions on progressions to large moduli*, arXiv:1604.04481.

Green's Theorem 1.1 proves distribution of a bounded multiplicative function for almost all **prime** moduli `q~Q` up to

\[
Q<X^{1/2+1/78-o(1)},
\]

with a **fixed** residue integer `a` and `|a|<10Q`. Corollary 1.2 includes Möbius and Liouville.

This looks tempting because G479 has

\[
n\equiv C(Bu)^{-1}\pmod E.
\tag{479.27}
\]

But the residue in (479.27) varies with both `u` and `E`; the exact H4 family also contains composite squarefree `E`, not just primes. Green explicitly remarks that a corresponding result where the residue is allowed to vary with `q` for `Q>X^{1/2}` is not known by that method and is substantially harder.

Therefore the celebrated `1/78` exponent does **not** provide a G479 collar beyond `sqrt(XY)`. This is an exact interface failure, not merely an exponent shortfall.

---

## 8. Kloosterman / trace-function audit

Primary source: M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, arXiv:1804.01337.

Their Theorem 2.1 gives, for a prime modulus `p`, a nonexceptional bounded-conductor trace function `K`, and interval length

\[
N\ge p^{1/2+\varepsilon},
\]

a Möbius-twisted estimate

\[
\sum_{n\le N}\mu(n)K(n)
\ll_\varepsilon
N\frac{\log\log p}{\log p}.
\tag{479.28}
\]

This confirms that Möbius can coexist with genuine trace-function cancellation near a square-root length, but it is not a legal insertion here:

- `E` is a composite dyadic family, not one prime modulus;
- the phase/reciprocal object generated by H4 depends on outer `u,k,E` and the fixed target;
- there are **two** Möbius factors in the linear-form bulk;
- no one fixed bounded-conductor trace function `K` independent of the outer family emerges from the exact transform;
- the saving in (479.28) is only logarithmic and would still need compatible family summation.

Ben Green's proof itself reaches Kloosterman-fraction bilinear estimates, but its fixed-residue theorem interface already fails as explained in §7. No audited spectral/Kloosterman theorem was found that accepts the complete G479 packet with fixed adversarial `C` and retains the required signs.

---

## 9. Exact missing theorem beyond the joint root

G479 isolates two equivalent reusable interfaces.

### Target A — joint complementary-divisor theorem

For every fixed normalized H4 outer state, let

\[
Q>\sqrt{XY}L^D,
\qquad K\asymp C/Q\asymp BXY/Q,
\]

and let `W` encode the exact inherited H4 selectors, coprimalities, moving endpoint and smooth dyadic factors. Prove, uniformly for every fixed adversarial even Goldbach target,

\[
\boxed{
\sum_{k\asymp K}(\log k)
\sum_{u\asymp X}\mu(u)
\sum_{\substack{E\asymp Q,\ n\asymp Y\\kE+Bun=C}}
\mu(E)\mu(n)W(k,E,u,n)
\ll_A XYL^{-A}.
}
\tag{479.29}
\]

The theorem must exploit the `k`-bulk jointly. Applying (479.17) separately for each `k` and then summing absolute values is insufficient.

### Target B — growing-coefficient fixed-determinant binary Elliott theorem

Uniformly over the `(u,k)` family above, after `d=(Bu,k)`, prove enough cancellation in

\[
\boxed{
\sum_{t\in I_{u,k}}
\mu(n_0+(k/d)t)
\mu(E_0-(Bu/d)t)
}
\tag{479.30}
\]

when the two affine coefficients grow with `N`, their determinant is the fixed integer `C/d`, and the interval may be as short as `Q/(BX)`, so that the signed outer sum over `u,k` is `O_A(XYL^{-A})`.

This is substantially stronger in quantifiers than current fixed-shift/log-averaged/almost-all-scale Elliott results.

### Equivalent dispersion target

After E-dispersion, retain rather than erase the relevant signs and beat the product-difference energy

\[
\boxed{
u_1n_1-u_2n_2=hE,
\qquad 0<|h|\ll XY/Q,
}
\tag{479.31}
\]

with the surviving fixed-target congruence and H4 selectors. For `Q>sqrt(XY)`, the `h` family is short:

\[
|h|<\sqrt{XY}.
\]

But it is an autocorrelation of the signed product coefficients

\[
a(t)=\sum_{un=t}\mu(u)\mu(n),
\]

not an ordinary one-dimensional shift of Möbius. Early Cauchy makes this a positive energy and discards `mu(E)`, reproducing the joint-root barrier rather than crossing it.

Any one of (479.29)--(479.31) with a genuine saving beyond ordinary character energy would constitute new H4 progress.

---

## 10. Beyond-joint-root quantitative conclusion

At fixed power scales

\[
X=N^x,
\qquad Y=N^y,
\qquad Q=N^\rho,
\]

Route195 reaches

\[
\rho<(x+y)/2.
\]

G479 proves no new interval with

\[
\rho>(x+y)/2.
\]

The small-k lemma removes only an initial fraction of the complementary family:

\[
k\le K L^{-A},
\qquad K\asymp BXY/Q,
\]

and leaves the bulk `k~K`. The fixed-k bound similarly cannot be summed across that bulk. None of the audited external theorems has the right quantifiers to estimate it.

Thus the sharp current conclusion is

\[
\boxed{
\text{no unconditional beyond-joint-root H4 collar obtained.}
}
\tag{479.32}
\]

What G479 does improve is the **location of the obstruction**: it is not the literal first `k=2` slice near the joint root, but the full complementary bulk / growing-coefficient binary Elliott geometry.

---

## 11. Primary-source ledger

Primary sources independently audited for this child:

1. K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121.
   Local audit PDF SHA-256: `8A2633B1594615FE0C340BBCA01AD059BE5BD66D3495BD028E7E9D2264F1E688`.

2. T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, arXiv:1509.05422.
   SHA-256: `467329AE414B669808555FDDF131BE3BC07025777AE3AF8CCDEA6E98DB6722E9`.

3. T. Tao and J. Teräväinen, *The structure of correlations of multiplicative functions at almost all scales, with applications to the Chowla and Elliott conjectures*, arXiv:1809.02518.
   SHA-256: `488B266BDF62ADF9DA8759717646B534339A5AC86B519072A3E370735FB01608`.

4. O. Klurman, A. P. Mangerel, J. Teräväinen, *On Elliott's conjecture and applications*, arXiv:2304.05344.
   SHA-256: `82B6B6B8290C7F36115794CBFCC987E8DF4AC2447BD41232D740198FDEF8E6A5`.

5. B. Green, *A note on multiplicative functions on progressions to large moduli*, arXiv:1604.04481.
   SHA-256: `A0D643D0E88B34AAACE726EF09FA1FDE23D1A82666E4C50BA48FA4E640670AA9`.

6. M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, arXiv:1804.01337.
   SHA-256: `00FFDAE19F3AD7063AA4A833BBEA78BEFECD4F8DEE358E3D456EF05FF36364AC`.

A targeted current arXiv/web search through August 2026 did not identify a newer theorem matching the required combination of fixed adversarial target, growing affine coefficients, unweighted pointwise scale, composite modulus family, and arbitrary-logarithmic saving. This is a negative search result, not a proof that no such theorem exists.

Project inputs read:
- hostile-certified Route195;
- G443 RESULT/TRACE;
- Route192 theorem-target summary;
- Route199 live map.

No target average was introduced anywhere in G479.

---

## 12. Classification

| Statement | G479 status |
|---|---|
| normalized relation `BXY=C` at H4 scale | **proved algebra / inherited normalization** |
| small-k boundary localization (479.12) | **proved lemma** |
| small-k aggregate bound (479.13) | **proved counting lemma** |
| `k=2` is mass-scale hard near joint root | **REFUTED** |
| fixed-k `sqrt(QXY)` bound (479.17) | **proved energy lemma** |
| summing fixed-k bounds closes bulk | **NO** |
| exact `k,E` reassembly gives `Lambda` | **proved exact identity** |
| bulk two-linear-form parametrization | **proved exact algebra** |
| MRT averaged Chowla closes bulk | **NO; wrong averaging variable / growing coefficients** |
| Tao logarithmic Elliott closes bulk | **NO; log average + fixed coefficients** |
| almost-all-scale unweighted Elliott closes fixed adversarial N | **NO** |
| Green large-modulus Möbius AP theorem closes bulk | **NO; prime modulus + fixed-residue interface** |
| Korolev--Shparlinski Möbius trace theorem closes bulk | **NO; fixed prime modulus/trace interface** |
| current Kloosterman theorem gives a legal beyond-root collar | **none identified** |
| unconditional H4 deletion beyond `sqrt(XY)` | **OPEN / NO NEW COLLAR** |
| exact missing theorem | **(479.29)/(479.30)/(479.31)** |
| Goldbach conjecture | **OPEN** |

## Goldbach

**OPEN.** G479 does not prove the binary Goldbach conjecture and does not produce a new unconditional H4 region beyond the joint square root.
