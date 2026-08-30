# G38 TRACE — Route 006 high-divisor parity tail

Date: 2026-08-28

Durable child: `goldbach-g38-260828`

Logical session: `s_b2f09e11588eaa0b195b3794`

Scope: only `outputs/G38/` was written. No Lean/lake compilation and no push were performed.

## 0. Inputs and target

Read:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G38.md`.
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`.
- A small amount of the already-existing Route-006 audit material when needed to check the positivity scale and exact high-divisor identity.

The exact high-divisor form supplied by Route 006 is

\[
S_2(\alpha)
=-\sum_{d>\alpha}\mu(d)\log d
  \sum_{k<N/d}\mu^2(dk)\Lambda(N-dk),
\qquad
\alpha=\frac{N^{1/2}}{(\log N)^L}.
\tag{HD}
\]

The parent one-sided criterion `(TSC-1S)` only needs an error on the scale of the unconditional positive margin

\[
\mathfrak S(N)(1-\mathcal A(N))N\gg \frac{N}{(\log N)^2}.
\]

Therefore an argument which destroys signs and leaves an `O(N)` error is still short by a factor comparable with `(log N)^2`; this scale comparison is used repeatedly below.

---

## 1. Exact squarefree expansion of one dyadic high-divisor block

**Status: proved_lemma (finite algebra plus complete derivation).**

Fix a dyadic block `D<d<=2D`. Terms with `mu(d)=0` vanish, so throughout the block we may suppose `d` is squarefree. Expand

\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]

Only squarefree `b` occur. Put

\[
g=(b,d),\qquad b=gc.
\]

Because both `b` and `d` are squarefree,

\[
g\mid d,\qquad (c,d)=1,\qquad \mu(b)=\mu(g)\mu(c).
\]

Write `d=g d'`. Then `(gc^2,d')=1`, and

\[
b^2\mid dk
\iff g^2c^2\mid gd'k
\iff gc^2\mid k.
\]

Thus `k=gc^2 ell`, and the prime progression modulus is exactly

\[
q=dgc^2=[d,b^2].
\]

Consequently

\[
\boxed{
S_{2,D}
=-\sum_{D<d\le 2D}\mu(d)\log d
  \sum_{g\mid d}\mu(g)
  \sum_{\substack{c\ge1\\(c,d)=1}}\mu(c)
  \sum_{\ell<N/(dgc^2)}\Lambda(N-dgc^2\ell).
}
\tag{1.1}
\]

Every innermost term is a prime-counting sum in the reduced residue `N mod q` when `(q,N)=1`, with the exact strict endpoint `q ell<N`.

### Finite identity stress test

`check_expansion.py` independently computes the original `sum_k mu^2(dk)Lambda(N-dk)` and the `(g,c,ell)` expansion for all squarefree `d<N` in

`N = 60,84,90,120,180,210,300,420`.

Output `check_expansion.txt`:

`tested 888 max_abs_err 7.105427357601002e-15 bad 0`.

The discrepancy is floating-point roundoff only. This is finite evidence, not a proof of an infinite statement; the algebra above supplies the proof.

---

## 2. Large-`c` and large-`g` tails are logarithmically truncatable

**Status: proved_lemma.**

Use the elementary bound

\[
\sum_{\ell<N/q}\Lambda(N-q\ell)\le \frac{N\log N}{q}.
\tag{2.1}
\]

For a dyadic block, the absolute contribution with `c>C` is at most

\[
N\log N\sum_{D<d\le2D}\frac{\log d}{d}
 \sum_{g\mid d}\frac1g
 \sum_{c>C}\frac1{c^2}.
\]

The divisor average needed here is uniformly bounded:

\[
\sum_{D<d\le2D}\frac1d\sum_{g\mid d}\frac1g
\le
\sum_{g\le2D}\frac1{g^2}
\sum_{D/g<m\le2D/g}\frac1m
\ll1.
\tag{2.2}
\]

Therefore

\[
|S_{2,D}(c>C)|\ll \frac{N(\log N)^2}{C}.
\tag{2.3}
\]

Similarly, with `g>G`,

\[
\sum_{D<d\le2D}\frac1d
 \sum_{\substack{g\mid d\\g>G}}\frac1g
\le
\sum_{g>G}\frac1{g^2}
\sum_{D/g<m\le2D/g}\frac1m
\ll \frac1G,
\]

so

\[
|S_{2,D}(g>G)|\ll \frac{N(\log N)^2}{G}.
\tag{2.4}
\]

There are only `O(log N)` dyadic blocks. Thus, for any prescribed `A>0`, taking for example

\[
C=G=(\log N)^R,\qquad R=A+20,
\tag{2.5}
\]

makes the union of these two tails `O_A(N/(log N)^A)` with ample slack.

This is useful because the difficult arithmetic is therefore concentrated on

\[
g\le G,\qquad c\le C,
\qquad q=dgc^2\le 2DG C^2.
\tag{2.6}
\]

---

## 3. An unconditional Bombieri–Vinogradov wedge inside the high-divisor tail

**Status: literature + proved reduction.**

Let `B_BV(A')` denote any fixed exponent supplied by the standard arbitrary-log-saving Bombieri–Vinogradov theorem such that, for

\[
Q\le \frac{N^{1/2}}{(\log N)^{B_{BV}(A')}},
\]

the usual `L^1` prime-progression discrepancy (with maximum over reduced residues/endpoints, or an equivalent standard form) is `O(N/(log N)^{A'})`.

The exact numerical function `B_BV(A')` depends on which standard formulation one imports; only its existence for every fixed requested saving is needed here. To absorb the divisor multiplicities arising from grouping `(d,g,c)` by `q=dgc^2`, choose, safely,

\[
A'=2A+50,
\qquad R=A+20,
\qquad
M=B_{BV}(2A+50)+3R+10.
\tag{3.1}
\]

For a dyadic block with

\[
D\le \frac{N^{1/2}}{(\log N)^M},
\tag{3.2}
\]

the truncated moduli satisfy

\[
q\le2DG C^2
\le \frac{N^{1/2}}{(\log N)^{B_{BV}(2A+50)}}
\]

for all sufficiently large `N`. Grouping equal moduli gives only divisor-power multiplicities; the Huang–Li Cauchy/divisor-moment bookkeeping therefore absorbs them into the deliberately oversized saving `2A+50`.

Hence standard BV controls, unconditionally and uniformly in the fixed Goldbach target `N`, the nonempty high-divisor wedge

\[
\boxed{
\frac{N^{1/2}}{(\log N)^L}<d
\le
\frac{N^{1/2}}{(\log N)^M}
}
\tag{3.3}
\]

provided the parent chooses one fixed `L>M`.

This is genuine progress relative to treating all `d>alpha` as a single parity block: a polylogarithmically thick band above the chosen hyperbola can be reduced to ordinary prime-progression main terms using only BV.

### Non-coprime moduli

When `(q,N)>1`, the congruence `n ≡ N (mod q)` forces any von-Mangoldt-supported `n` to have underlying prime dividing `N`; exactly the same local exceptional mechanism used in Huang–Li/Route 006 applies. Restricting to the present dyadic/truncated ranges only reduces it. It is `N^{1/2}` times polylogarithmic factors (or better after direct divisor counting), hence negligible compared with `N/(log N)^A` for every fixed `A`.

---

## 4. The upper part does not retain a long progression variable

**Status: proved_lemma; central obstruction.**

For

\[
d>N/2,
\]
we have `1<N/d<2`, so the strict condition `k<N/d` permits only `k=1`. Therefore (HD) contains the exact slice

\[
\boxed{
S_{2,>N/2}
=-\sum_{N/2<d<N}\mu(d)\log d\,\Lambda(N-d)
=-\sum_{n<N/2}\Lambda(n)\mu(N-n)\log(N-n).
}
\tag{4.1}
\]

There is no remaining arithmetic-progression average, no long `k` variable, and no square-root-modulus theorem to invoke. This is a fixed-target reflected Möbius-prime convolution, essentially a half-range `C_{mu log}(N)`.

This does **not** prove that the slice must be bounded separately: cancellation with smaller `d` can occur. It does prove that any strategy based on estimating every dyadic high-`d` block separately eventually reaches an intrinsically parity-sensitive fixed-`N` correlation.

The same degeneration begins gradually for `d=N^theta`, `theta>1/2`: the complementary length is only `K≈N^{1-theta}`.

---

## 5. Exact sign structure and the strongest elementary one-sided simplification

**Status: proved_lemma + failed route.**

Put

\[
A_d(N):=\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk)\ge0.
\]

Then

\[
S_2=-\sum_{d>\alpha}\mu(d)\log d\,A_d(N).
\tag{5.1}
\]

For squarefree `d`:

- `mu(d)=-1` (odd `Omega(d)`) contributes **positively**;
- `mu(d)=+1` (even `Omega(d)`) contributes **negatively**.

Thus a lower bound may discard all odd-parity positive contributions:

\[
S_2\ge
-\sum_{\substack{d>\alpha\\\mu(d)=+1}}\log d\,A_d(N).
\tag{5.2}
\]

This observation is important when testing well-factorable theorems: the prime-`d` obstruction is fatal to a two-sided estimate but prime `d` itself is harmless for a lower bound.

However (5.2) is far too weak. The dangerous set begins with squarefree semiprimes, precisely the parity class that ordinary upper-bound sieve methods naturally overcount.

I tried to replace `(TSC-1S)` by a simpler lower bound on the raw `S2`. The exact relation is

\[
\mathcal E_\triangle
=S_2+\mathfrak S(N)C_\mu(N)+o(N/\log^2N).
\tag{5.3}
\]

Using only the known two-sided squarefree-mass consequence

\[
|C_\mu(N)|\le \mathcal A(N)N+o(N/\log^2N)
\]

(with the stronger arbitrary-log-saving squarefree estimate understood when the singular series multiplies the error), the worst lower value is `C_mu=-A(N)N`. Therefore an `S2`-only condition that would **uniformly imply** `(TSC-1S)` is the much stronger

\[
\boxed{
S_2\ge
\mathfrak S(N)\bigl[\mathcal A(N)-(1-\delta)(1-\mathcal A(N))\bigr]N
+o(N/\log^2N).
}
\tag{5.4}
\]

Equivalently the bracket is `2A(N)-1+delta(1-A(N))`. This is an order-`N` demand and is not a useful weakening. Thus the attempt to eliminate `C_mu` from `(TSC-1S)` using only its known absolute bound fails at the first algebraic inequality.

There is, however, a different direct one-sided condition sufficient for **Goldbach positivity itself**. Since the low-divisor term is

\[
S_1=\mathfrak S(N)N+o(N/\log^2N),
\]

it would suffice to prove, for some fixed positive margin `eta`,

\[
\boxed{
S_2\ge-\mathfrak S(N)N+\eta\,\frac{N}{(\log N)^2}.
}
\tag{5.5}
\]

This condition is not asserted to imply `(TSC-1S)`; it bypasses that normalization and attacks positivity directly. It is still genuinely one-sided and far weaker than a full asymptotic for `S2`. Simply throwing away all positive parity classes does not approach even (5.5), as the finite tests below quantify.

---

## 6. BFI / Maynard II / Lichtman / Pascadi: exact theorem matches and failures

### 6.1 Well-factorability has an exact support obstruction

**Status: proved_lemma.**

A sequence `lambda_q` well-factorable of level `Q` must factor, for **every** decomposition `Q=Q1 Q2`, as a convolution of 1-bounded sequences supported on `q_i<=Q_i`.

Choose `Q1=Q2=sqrt(Q)`. If `q` is prime and `sqrt(Q)<q<=Q`, the only integer factorizations are `1*q` and `q*1`, so no allowed pair exists. Hence

\[
\lambda_q=0
\qquad(\sqrt Q<q\le Q,\ q\ \text{ prime}).
\tag{6.1}
\]

The analogous triply-well-factorable definition, with `Q1=Q2=Q3=Q^(1/3)`, likewise forces zero on primes `q>Q^(1/3)`.

But in (1.1), a prime modulus `q=d` has the unique representation `g=c=1`, and its coefficient is nonzero (`-mu(q)log q=+log q`). Therefore the raw G38 modulus weight is **provably not** well-factorable or triply-well-factorable.

For the one-sided problem, primes can be discarded because they are positive. The obstruction remains on dangerous rough semiprimes. If `q~Q` is `p1 p2` with both `p_i~Q^(1/2)`, choose the well-factorable split `Q1=Q^(1/3)`, `Q2=Q^(2/3)`: neither `1*q` nor `p1*p2` can place one factor under `Q^(1/3)` and the other under `Q^(2/3)`. Thus such dangerous support is not compatible with well-factorability either.

### 6.2 Bombieri–Friedlander–Iwaniec as quoted by Maynard

Primary source checked through James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, arXiv:2006.07088.

Maynard's Definition 1 is the all-factorizations well-factorable definition above. His Theorem A quotes BFI: for **fixed** nonzero residue `a`, well-factorable `lambda_q` of level

\[
Q\le x^{4/7-\varepsilon}
\]

gives arbitrary logarithmic saving in the weighted prime-progression discrepancy.

**First failed hypotheses for G38:**

1. the raw weight fails well-factorability by (6.1), even before considering its Möbius signs;
2. the residue in G38 is `a=N`, growing with the prime scale, not a fixed integer.

### 6.3 Maynard II

Same primary paper:

- Theorem 1.1: triply-well-factorable weights, fixed `a`, level `Q<=x^(3/5-eps)`.
- Theorem 1.2: a specific well-factorable **upper-bound linear sieve weight**, reaching the `7/12`-type range.

G38's coefficient is neither of these classes. Theorem 1.2 is also an upper-bound sieve weight tailored to a nonnegative sieve problem, not the alternating high-divisor Möbius coefficient required here.

### 6.4 Lichtman 2023

Primary source: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

Definitions 1.3–1.4 again require well-/triply-well-factorable weights for every prescribed factorization. Corollary 1.5 reaches

\[
\vartheta<66/107\approx0.6168
\]

for triply-well-factorable weights and fixed small residue.

More relevant to the fixed Goldbach target is Theorem 1.7. With the Kim–Sarnak value `theta=7/32`, its large-residue version is uniform for

\[
|a|<x^{1+\varepsilon}
\]

at level

\[
\vartheta_1=(5-\theta)/8-\varepsilon
=153/256-\varepsilon\approx0.59766-\varepsilon.
\]

So Lichtman **does repair the varying-residue problem** that defeats the classical fixed-`a` BFI statement. It still does not apply because the G38 modulus coefficient is not triply well-factorable. This is the precise failure, rather than a vague appeal to “parity.”

### 6.5 Pascadi 2025

Primary source: Alexandru Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653.

Definition 1.1 is the triply-well-factorable definition. Theorem 1.3 gives:

1. `Q<=x^(5/8-eps)` for triply-well-factorable weights;
2. `Q<=x^(3/5-eps)` for the specific upper-bound well-factorable linear-sieve weights.

The theorem is stated for a fixed nonzero integer residue `a`, with the implied constant depending on `a`.

**First failures:** G38 has neither admissible weight class, and `a=N` varies with `x`. Therefore the record `5/8` exponent cannot simply be imported into the Route-006 tail.

---

## 7. Maynard III: uniform residues help, but only on convenient factorizations

Primary source: James Maynard, *Primes in Arithmetic Progressions to Large Moduli III: Uniform Residue Classes*, arXiv:2006.08250; later Memoirs AMS.

This paper is important because it directly addresses the varying-residue issue.

### Theorem 1.1

For sufficiently large absolute `C`, fixed `delta>0`,

\[
Q_1\le x^{1/10-3\delta}(\log x)^{-C},
\qquad
Q_2\le x^{4/10+4\delta}(\log x)^C,
\]
Maynard obtains complete uniformity over the residue class for moduli `q=q1 q2`, but with only the weak error

\[
\ll C\delta\,\pi(x)+\frac{x(\log\log x)^2}{(\log x)^2}.
\]

After passage from `pi` to `Lambda` by partial summation, this is on the rough scale

\[
O(\delta x)+O\!\left(\frac{x(\log\log x)^2}{\log x}\right),
\]
not `O(x/log^A x)`. With fixed `delta`, it is far too large for the `N/log^2N` Route-006 margin. The theorem also requires a convenient factor near the stated `x^(1/10)` scale.

### Theorem 1.2

For `0<delta<1/1000`, `Q1 Q2 Q3=x^(1/2+delta)` and a specified narrow system of inequalities among `Q2,Q3`, Maynard gives arbitrary logarithmic saving and almost-complete residue uniformity, at the cost of requiring a three-factor modulus with those sizes.

This can control **some structured subfamilies** of `q=dgc^2` just past `sqrt(x)`. It cannot cover all of them. In particular, the dangerous one-sided family `d=p1p2~x^(1/2+delta)` with both primes around `x^(1/4+delta/2)` has no divisor near the small factor windows needed by Theorem 1.1, and no automatic decomposition satisfying the Theorem-1.2 size conditions.

Thus Maynard III gives a genuine conditional partition of the remaining tail into “convenient-divisor” and rough pieces, but does not close the rough piece.

---

## 8. 2026 update: Runbo Li's bilinear/trilinear Harman-sieve ranges

Primary source downloaded and checked: Runbo Li, *Primes in Arithmetic Progressions to Large Moduli and Refinements of Harman's Sieve*, arXiv:2602.20917v6, 27 May 2026.

The abstract advertises bilinear forms of moduli up to `x^(9/17)` and trilinear forms up to `x^(17/32)`.

Theorem 1.1 is explicit. Let `lambda_{1,q1},lambda_{2,q2}` be divisor-bounded and let the residue `a` be a **fixed** nonzero integer. It gives arbitrary-log saving if

\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon}.
\tag{8.1}
\]

This is materially more flexible than well-factorability, but still not a global match to G38:

- the theorem is fixed-`a`, while G38 has `a=N~x`;
- the coefficient induced by `q=dgc^2` has the dependence `g|d`, `(c,d)=1`, a square `c^2`, and a Möbius sign, not automatically an independent product `lambda_1(q1)lambda_2(q2)`;
- even the simple dangerous balanced-semiprime subfamily `q=d=p_1p_2~x^(1/2)` with `Q1~Q2~x^(1/4)` fails the second inequality in (8.1):

\[
Q_1^7Q_2^{12}\asymp x^{19/4}>x^4.
\]

So the balanced rough semiprime block survives this 2026 bilinear theorem. The result can still be useful on suitably unbalanced structured subranges; it is not the missing global parity estimate.

I also checked current 2026 primary-search results on trilinear/bilinear Kloosterman-fraction improvements (including Thomas Wright's 2026 trilinear Kloosterman-fraction work and Anji Dong–Nicolas Robles–Dirk Zeindler on bilinear Kloosterman fractions). These are potentially useful dispersion subroutines. Their stated hypotheses concern structured multiplicative convolutions/exponential sums; I found no theorem that directly estimates the fixed-target reflected Möbius-prime convolution (4.1) or the full G38 modulus weight. They are therefore recorded as possible subrange tools, not imported as a solution.

---

## 9. Friedlander–Iwaniec “Asymptotic sieve for primes” does not supply its own parity-breaking input

Primary paper: John Friedlander and Henryk Iwaniec, *Asymptotic sieve for primes*, arXiv:math/9811186 / Annals-era paper. The PDF was downloaded. Because its text extraction garbled the exponent, pages containing `(R)` and `(B)` were rendered directly as `fi_page3.png` and `fi_page4.png` and visually checked.

Their remainder hypothesis includes

\[
(R)\qquad
\sum_{d\le D}\mu^2(d)|r_d(t)|
\le A(x)(\log x)^{-2^{22}}
\quad(t\le x),
\]
with

\[
(R1)\qquad x^{2/3}<D(x)<x.
\]

The parity-breaking extra axiom is

\[
(B)\qquad
\sum_m
\left|
\sum_{\substack{N_0<n\le2N_0\\mn\le x}}
\gamma(n)\mu(mn)a_{mn}
\right|
\le A(x)(\log x)^{-2^{22}},
\tag{9.1}
\]
for every `N0` in

\[
\Delta^{-1}\sqrt D<N_0<\delta^{-1}\sqrt x,
\]
where

\[
\gamma(n)=\sum_{d\mid n,\ d\le C}\mu(d),
\qquad 1\le C\le xD^{-1}.
\]

(Variable `N0` is written `N` in their paper; it is renamed here to avoid confusion with the fixed Goldbach target.)

If one models the reflected Goldbach sequence by

\[
a_m=\Lambda(N-m),
\]
then `(B)` becomes a bilinear form containing

\[
\mu(mn)\Lambda(N-mn),
\]
with precisely the parity-sensitive cancellation missing from (HD). Moreover `(R)` would demand a pointwise remainder level beyond `x^(2/3)` for this target-dependent sequence.

Thus the FI asymptotic sieve is an excellent description of **what extra bilinear input would break parity**, but its hypothesis `(B)` is not a theorem available for the G38 sequence. Importing FI without proving `(B)` merely renames the blocker.

Attempted literature-provenance step: arXiv source download for `math/9811186` returned “Source Not Public”; therefore the PDF image check was used instead. This failed source-download attempt is intentionally recorded.

---

## 10. Dispersion/Cauchy exposes the first off-diagonal obstruction

**Status: proved reduction; open estimate.**

Ignore only harmless logarithmic/coprimality weights and localize to `d~D`, `k~K`, `DK~N`. A model block is

\[
T(D,K)=\sum_{d\sim D}a_d\sum_{k\sim K}\Lambda(N-dk),
\qquad |a_d|\ll (\log N)^{O(1)},
\]
with `a_d` carrying the Möbius sign.

Cauchy in `k` gives

\[
|T|^2
\le K\sum_{k\sim K}
\left|\sum_{d\sim D}a_d\Lambda(N-dk)\right|^2
\]

and hence

\[
|T|^2
\le K\sum_{d_1,d_2\sim D}
 a_{d_1}\overline{a_{d_2}}
\sum_{k\sim K}
\Lambda(N-d_1k)\Lambda(N-d_2k).
\tag{10.1}
\]

For `d1!=d2`, the inner sum is a **two-prime affine correlation at the fixed target `N`**. The two linear forms are

\[
L_1(k)=N-d_1k,
\qquad
L_2(k)=N-d_2k.
\]

Their local coincidences depend on divisors of `N(d1-d2)`; a prime-pair singular series is therefore the natural off-diagonal main object.

An upper-bound sieve can majorize each off-diagonal correlation at its natural scale `O(K)` (with local/log factors), but after summing `D^2` pairs this gives, from (10.1), only

\[
|T|\ll DK\,(\log N)^{O(1)}\asymp N(\log N)^{O(1)}.
\tag{10.2}
\]

The required Route-006 accuracy is `N/log^2N`. The first failure is therefore not a missing constant: Cauchy followed by unsigned prime-pair upper bounds loses at least a factor of order `(log N)^2` at the critical scale, because it has erased the `mu(d1)mu(d2)` off-diagonal cancellation.

A successful dispersion proof would need a **signed average of these fixed-`N` prime-pair correlations across `(d1,d2)`**, not merely individual upper bounds. No checked theorem provides that statement uniformly for every Goldbach target.

### Mean-square prime-progression version

After the `(g,c)` expansion, a generic signed discrepancy has the form

\[
\sum_{q\sim Q}\lambda_q\Delta(N;q,N\bmod q).
\]

Even granting a Barban–Davenport–Halberstam/large-sieve second moment of size approximately

\[
\sum_{q\sim Q}|\Delta|^2\ll NQ\log N,
\]
and the favorable coefficient norm `sum|lambda_q|^2<<Q(log N)^O(1)`, Cauchy gives

\[
\ll QN^{1/2}(\log N)^{O(1)}.
\]

At `Q~N^(1/2)` this is already `N(log N)^O(1)`; beyond the square root it worsens. Pure `L^2` dispersion without exploiting the arithmetic sign therefore also misses the target.

---

## 11. Vaughan/Heath–Brown identities and the endpoint degeneration

Expanding the von Mangoldt factor with Vaughan's or Heath–Brown's identity can produce Type-I/Type-II variables in the equation

\[
uv+dk=N.
\]

In subranges where `d`, `k`, `u`, `v` all have genuine length, modern dispersion/Kloosterman technology is relevant, and the structured-modulus results above do clear some pieces.

But the degeneration (4.1) is exact: for `d>N/2`, `k=1`. No identity applied to `Lambda(N-d)` manufactures a second independent long variable without replacing the problem by another additive convolution. Thus the high endpoint remains a fixed-target parity correlation.

A second algebraic rewrite makes the same point. Since

\[
\mu(d)\log d=-(\Lambda*\mu)(d),
\]
(HD) can be expanded into sums with one inner Möbius variable and two von-Mangoldt/sieve variables. This resembles the FI bilinear axiom `(B)`; it does not prove it.

---

## 12. Chen switching / Harman sieve / one-sided sieve bounds

**Status: literature comparison; route fails at parity cancellation.**

Chen switching and its modern descendants are exceptionally effective when the goal is to upper/lower bound primes plus almost-primes. They do not, in their currently proved forms, give the signed difference between even and odd factorization parity needed in (5.1).

The current primary 2026 comparison was checked directly:

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (8 Aug 2026), prove that every sufficiently large even `N` has

\[
N=p+rq,
\]
where `p,q` are prime, `r` is `1` or prime, and `r<=q^{0.9}`. Their theorem gives a quantitative lower bound `>0.0004 C(N)N/log^2N` for these representations.

This is a genuine 2026 advance beyond Chen's `(1+2)` formulation, but it still allows a two-prime complement `rq`. For squarefree `rq`,

\[
\mu(rq)=+1,
\]
which is exactly the **negative** parity class in (5.1). Therefore `(1+1.9)` does not supply the cancellation between the prime/three-prime positive classes and the semiprime/four-prime negative classes required for G38. It narrows the almost-prime gap without crossing this signed parity gap.

Similarly, Runbo Li's 2026 Harman-sieve majorants/minorants have valuable distribution on structured moduli, but they are not identities for the Möbius-parity selector. Substituting a one-sided sieve majorant for the dangerous `mu=+1` part leaves a quantity on the natural `N` scale, not the `N/log^2N` margin.

---

## 13. Finite numerical probes

All probes are evidence/falsification tools only.

### 13.1 Full raw high-divisor parity decomposition

`probe_tail.py` computes (HD) directly for

`N=100000,100002,131072,200000,262144,300000`

and `L=0,1,2`, recording the positive `mu(d)=-1` mass, negative `mu(d)=+1` mass, the signed total, the `k=1` slice, and dyadic cancellation. Raw data: `probe_tail.json`.

Representative `L=1` values:

| N | alpha | S2/N | negative mu=+1 part / N | signed/absolute cancellation |
|---:|---:|---:|---:|---:|
|100000|27.47|0.6344|-10.0726|0.0305|
|131072|30.72|0.0793|-11.7662|0.00336|
|200000|36.64|0.5650|-11.1520|0.0247|
|262144|41.04|0.1100|-12.9292|0.00423|
|300000|43.43|1.9072|-9.8975|0.0879|

Dyadic signed/absolute ratios frequently have magnitude only `10^-3`–`10^-2` and change sign. The raw positive and negative parity masses are each much larger than the surviving signed sum. This numerically rejects the idea that a crude one-sided deletion of positive terms is close to the needed answer.

### 13.2 Exact `d>N/2` slice by factorization parity

`probe_large_d_parity.py` computes exactly the slice (4.1), separated by `Omega(d)`. Raw data: `probe_large_d_parity.json`.

The **negative** `mu(d)=+1` mass alone has the following scale:

| N | negative mass / N | ratio to N/log^2 N | signed whole slice / N |
|---:|---:|---:|---:|
|100000|-2.2162|293.8|-0.0158|
|100002|-2.5810|342.1|-0.0221|
|131072|-2.1580|299.6|-0.0321|
|200000|-2.3522|350.5|-0.0159|
|262144|-2.2968|357.5|-0.0428|
|300000|-2.9490|469.0|-0.0819|
|400000|-2.4968|415.4|-0.0378|
|500000|-2.4924|429.2|+0.0553|

At `N=300000`, contributions divided by `N` and grouped by squarefree `Omega(d)` are approximately

- `Omega=1`: `+1.7405`,
- `Omega=2`: `-2.8410`,
- `Omega=3`: `+1.1265`,
- `Omega=4`: `-0.1080`,

leaving only `-0.08194` after cancellation.

So the cancellation needed just in the shortest-complementary-variable slice is hundreds of times finer than the `N/log^2N` scale if one first discards the favorable parity. This is finite, not asymptotic evidence, but it identifies exactly what an upper-bound-sieve-only route would have to recover.

---

## 14. First failed hypotheses / quantitative gaps, collected

1. **Ordinary BV:** after exact `mu^2` expansion it works only while `dgc^2` remains under `sqrt(N)/log^B`; after polylog truncation this gives (3.3), not the whole tail.
2. **BFI / Maynard II:** the actual modulus coefficient is not well-/triply-well-factorable; classical statements also use fixed residue `a`, unlike `a=N`.
3. **Lichtman 2023:** large-residue uniformity is strong enough for `a=N`, but triply-well-factorable weight is still required. Exact support mismatch remains.
4. **Pascadi 2025:** record `5/8` theorem requires triply-well-factorable weights and fixed `a`; both hypotheses fail.
5. **Maynard III Thm 1.1:** residue uniformity succeeds, but moduli need a convenient factor and the error contains a fixed-`delta` `delta*x` term, much larger than `x/log^2x`.
6. **Maynard III Thm 1.2:** error strength is adequate, but only a tightly structured three-factor modulus family is covered; rough semiprimes remain.
7. **Runbo Li 2026 Thm 1.1:** bilinear coefficients are flexible, but residue is fixed and the exact size inequalities fail already for balanced `q=p1p2~x^(1/2)`: `Q1^7Q2^12~x^(19/4)>x^4`.
8. **FI asymptotic sieve:** its parity-breaking hypothesis `(B)` is essentially the missing reflected Möbius-prime Type-II estimate itself; `(R)` also asks for target-dependent distribution beyond `x^(2/3)`.
9. **Cauchy/dispersion + prime-pair upper sieve:** off-diagonal correlations lead only to `O(N polylog)` at the critical scale, missing the `N/log^2N` target by at least a logarithmic-square factor and, more fundamentally, erasing the Möbius sign.
10. **Pure mean square/BDH:** `Q sqrt(N)` at `Q~sqrt(N)` is already `~N`, again too large.
11. **Vaughan/Heath–Brown:** useful Type-II ranges exist, but `d>N/2` has `k=1`, so the endpoint degenerates to (4.1).
12. **One-sided upper-bound sieve / Chen switching:** deleting favorable odd-parity terms leaves an even-parity negative mass on the `N` scale. Finite data puts the `d>N/2` negative mass alone at roughly `300`–`470` times `N/log^2N` in the tested range. Current switching results control almost-prime abundance, not the needed parity cancellation.

---

## 15. Research verdict

**Status: open, with unconditional subrange progress; no Goldbach proof.**

The high-divisor tail is not uniformly opaque. The exact squarefree expansion gives a rigorous BV-controlled wedge between the parent cutoff `sqrt(N)/log^L` and a slightly larger `sqrt(N)/log^M` cutoff, and modern structured-modulus theorems can clear additional specially factorable pieces beyond the square root.

The irreducible remainder is now more sharply localized than the phrase “parity barrier” suggests:

- rough dangerous even-parity divisors, especially balanced semiprimes, fail the factorization hypotheses of the strongest beyond-square-root prime-distribution theorems;
- Cauchy/dispersion exposes fixed-target off-diagonal two-prime correlations whose unsigned estimates are only `O(N)`-scale;
- at the extreme `d>N/2`, the problem collapses exactly to the reflected fixed-target Möbius-prime convolution (4.1), with no distribution variable left.

I found no current theorem (through the checked 2025–2026 literature) proving the one-sided inequality (5.3), `(TSC-1S)`, or an equivalent signed bound for every sufficiently large even `N`.
