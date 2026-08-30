# G79 TRACE — hostile constant comparison for the canonical Omega=3 sector

Date: 2026-08-29
Durable child: `goldbach-g79-260829`
Logical session: `s_24b27befc70bd49de05caaf8`
Run: `r_fc04a0dc0c144db69ca7cf25`

Status: hostile audit completed mathematically; completion bookkeeping follows after RESULT hashing.

Hard constraints observed: only `outputs/G79/` is written in the Goldbach workspace; no Lean/lake command; no push.

## 0. Question actually audited

G79 asks for an independent constant comparison for the canonical three-prime complement

\[
m=p_1p_2p_3,\qquad p_1<p_2<p_3,
\]

in the Route006 root regime, with the canonical Wu pair `d=p_1p_2` and residual prime `k=p_3`.  The hostile target is any inference of the form

> “Li's `1.30656`, Wu's double sieve, or a standard two-dimensional upper sieve is already a small enough numerical constant to beat the Route010/014 negative-block margin.”

I tested that claim after restoring: (i) the parent singular-series convention, (ii) Wu's coefficient `-2`, (iii) Route006's `Lambda` and logarithmic derivative weights, (iv) the ordered `p_1<p_2` factor integral, (v) the dyadic `k` normalization, (vi) Route053's reciprocal pairing and the low-complement remainder, and (vii) the physical-versus-centered distinction.

The claim does **not** survive.

## 1. Reproducible local inputs

SHA-256 hashes of mandatory local inputs:

- `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3` — `00_RESEARCH_PROTOCOL.md`
- `12036266755c9d89fa1bce8ebdc57a83f1f5844e8f02ec36ce0319f7f3b130f2` — `tasks/G79.md`
- `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e` — Route006 exact triangular criterion
- `a4373fb07f8b7b0ac1c55a90735acbff86681e69f16bdc300034b910f8831650` — Route006 BV signed-scalar criterion
- `fd1e9952719cc89fb19bc0ee4a96eabdd0a4d03c1be894fa53aa74e762d8c980` — Route010
- `ad7de25912f5f4304dfccdac7862a178f5755016ef437ce35e4935a1d76c86ad` — Route014
- `27192532cc3ce85fcedb24ed38688091a2bc097bed789db0624748b0db46b1db` — Route035
- `5b39617fd24b2791b2ba56e2fefa4a53b2496350ef11898109ad28c13dde6e4c` — Route053
- `637e44c5aa9abcdf923e4484dc16e16c637890179f4f6b716aaac9a6df6bd22c` / `7d44893bf120119c5b5f73c59bccdd86e5d6cf7548c19dea13dc7a1cdd10e8ea` — G43 RESULT/TRACE
- `50ef49f0911b63c830df4a956fe8a13b3a41bacb029033f3e674256f48fc6a42` / `aac4730e92a72a6b01de9ebf3ab22ac043065ced438856725d66b8467a7741a1` — G54 RESULT/TRACE
- `b71dddd35bf56eba4d3e81e0137442ec7486689e5e44a53c5ad2bcb2679e2de9` / `b5233bdeac9760ebdd1a730a7a7aa9ac3d91ed5a35cdd397fca24baace3c9829` — G57 RESULT/TRACE
- `234e1e945cc155db911bc8bcb52e63ee3bef1acff3310a2ef3f42df202c88918` / `84dd37f8862f51e107bd49fe75787b30b148635c49e8539008dd59d1c73c550a` — G70 RESULT/TRACE

All were read in full where applicable.

## 2. Primary sources checked directly

### Wu 2008

J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), 367–387; arXiv:0709.3764.

Directly checked:

- equations (1.1)–(1.2), where Wu's
  \[
  C_N=\prod_{p\mid N,p>2}\frac{p-1}{p-2}\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
  \]
  and `Theta(N)=C_N N/log^2 N`;
- Lemma 2.2, equation (2.2), where the canonical `Upsilon_7` term has coefficient `-2`;
- equation (2.3), where a nonnegative term is explicitly discarded before the later Buchstab manipulations.  Thus Lemma 2.2 is one-sided, not an arithmetic-function identity;
- the introduction's classical Bombieri–Davenport upper constant `8` and Wu's global Goldbach improvement `7.8209` for the `A=1` Goldbach-pair problem.

### Li 2026 / arXiv v4

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39–61; arXiv:2405.05727v4.

Directly checked in the current arXiv HTML:

- equation (3), defining exactly the same `C(N)` convention as Wu's `C_N`;
- equation (26), identifying `S_11` with the switched set `A'`;
- the statement immediately after (26) that the residual `m` is prime or `P_2` in this range;
- equations (27)–(29), including
  \[
  S_{11}\le (1.30656+o(1))\frac{C(N)N}{(\log N)^2};
  \]
- the final weighted certificate, where `S_11` still occurs with coefficient `-2`.

The switched primes in (27) sieve the switched variable `N-p_1p_2m`; they are not additional factors of the Route006 complement.

### Primary standard upper-sieve source

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve* (2025 lecture notes), Goldbach example, p.160.

Directly checked the classical bound for ordered Goldbach prime pairs

\[
R(N)\le 8C_2\frac{N}{(\log N)^2}
\prod_{p\mid N,p>2}\frac{p-1}{p-2}
+O\!\left(\frac{N\log\log N}{(\log N)^3}\right).
\]

For the two primitive linear forms `t` and `N-At`, the same Selberg root-count calculation has the local factor

\[
C_A(N):=C_2\prod_{q\mid AN,q>2}\frac{q-1}{q-2}.
\]

When `A=p_1p_2`, `(A,N)=1`, and `p_i\ge N^g`, the extra factors from `A` are `1+o(1)`, so

\[
C_A(N)=(1+o(1))C(N).
\]

This is also the local-factor calculation independently audited in G57.

## 3. Parent singular-series normalization — factor 2 fixed first

The parent Route006/010 convention is

\[
\mathfrak S(N)
=2C_2\prod_{p\mid N,p>2}\frac{p-1}{p-2}.
\]

Wu/Li use

\[
C(N)
=C_2\prod_{p\mid N,p>2}\frac{p-1}{p-2}.
\]

Hence, exactly,

\[
\boxed{\mathfrak S(N)=2C(N).}
\tag{3.1}
\]

Any comparison of `1.30656` with a Route010 constant before applying (3.1) is dimensionally incomplete.

There is a second factor 2: Wu/Li's `Upsilon_7/S_11` occurs with coefficient `-2`.  Therefore its *certificate* upper magnitude is

\[
2(1.30656)C(N)\frac N{\log^2N}
=1.30656\,\mathfrak S(N)\frac N{\log^2N},
\tag{3.2}
\]

not `1.30656 N/log^2 N` and not `0.65328 mathfrak S N/log^2 N` if one is discussing the actual negative `-2S_11` certificate term.

This still is **not** a valid Route006 bound, because the objects and weights differ; (3.2) is only the correctly normalized value of the tempting but invalid raw-number comparison.

## 4. Route010 block margin recomputed from scratch

Let

\[
F(N)=\mathfrak S(N)(1-\mathcal A(N)).
\]

The exact support optimizer gives

\[
F(N)\ge\frac{e^\gamma-o(1)}{\log N}
\]

uniformly, and the primorial subsequence shows this is sharp.  For a hypothetical Goldbach counterexample, the prime-power convolution is `o(N/log N)`, so the exact Route006 triangular identity forces

\[
\mathcal E_\triangle(N;\alpha)
\le -(e^\gamma-o(1))\frac N{\log N}.
\tag{4.1}
\]

Now

\[
\alpha=\frac{\sqrt N}{(\log N)^L},\qquad
K=\frac{N-1}{\alpha}
=\sqrt N(\log N)^L(1+o(1)).
\]

The nontrivial dyadic `k` blocks cover `2\le k<K`; `k=1` has zero discrepancy. Their number is

\[
J=\frac{\log K}{\log2}+O(1)
=\frac{\log N}{2\log2}+O(\log\log N).
\]

Averaging the signed sum (4.1), not absolute values, yields some block

\[
\boxed{
\mathcal E_{\triangle,H}
\le-\left(2e^\gamma\log2-o(1)\right)
\frac N{(\log N)^2}.}
\tag{4.2}
\]

Numerically

\[
\boxed{C_{010}:=2e^\gamma\log2
=2.469090649805980\ldots.}
\tag{4.3}
\]

No singular-series factor remains in (4.2): `mathfrak S(N)` has already participated in the optimized product `mathfrak S(N)(1-A(N))`.

Route014 strengthens the margin in many least-missing-prime regimes, but its universal worst case is still primorial-like and has the same leading `e^gamma/log N` global margin.  Therefore an estimate that fails against (4.2) on primorial-like targets is not rescued by Route014.

## 5. Raw Li-number comparison already fails uniformly — before Route006 weights

If one temporarily commits the favorable but invalid identification “Wu's negative `-2S_11` is the Route006 dangerous block,” then (3.2) would have to satisfy

\[
1.30656\,\mathfrak S(N)<C_{010}.
\]

This requires

\[
\boxed{\mathfrak S(N)<1.889764457664386\ldots.}
\tag{5.1}
\]

But along even primorials

\[
\mathfrak S(N_y)\sim e^\gamma\log y\to\infty.
\]

So even this deliberately over-favorable raw-number comparison has no uniform gap.  If one forgets Wu's `-2` and compares `S_11` alone, the threshold merely changes to

\[
\mathfrak S(N)<3.779528915328772\ldots;
\]

it is still nonuniform.

This is an exact normalization mismatch certificate, not the main analytic obstruction.  The actual Route006 mismatch is worse because Li's `S_11` is an **unweighted nonnegative representation/sieve count**, while Route006 contains `Lambda` and a logarithmic derivative and is centered.

## 6. Exact Route006 canonical Omega=3 physical coefficient

The direct Route006 physical high-divisor sum is

\[
P=-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
\tag{6.1}
\]

On the canonical squarefree three-prime cell

\[
d=p_1p_2,\qquad k=p_3,
\]

we have `mu(d)=+1`, so the displayed canonical term carries

\[
-\log(p_1p_2)\,\Lambda(N-p_1p_2p_3).
\tag{6.2}
\]

For a proper reflected prime in the macroscopic range,

\[
\Lambda(N-m)=(1+o(1))\log N,
\]

and in the root geometry

\[
\log(p_1p_2)=(1/2+o(1))\log N.
\]

Thus converting an unweighted representation count to the unpaired Route006 physical mass costs **two logarithms**.  Li's global

`S_11 << C(N)N/log^2 N`

therefore cannot be multiplied by Route006's weights and still remain on the `N/log^2 N` scale.  It would only give a vastly coarser `O(C(N)N)` statement if used globally in this way.

No theorem in the checked Wu/Li sources gives a separately localized weighted `S_11` estimate that restores those two logarithms with the Route006 moving endpoint and centering.

## 7. Route053 helps the mutual-high pair, but not the whole Omega=3 coefficient

If both `d=p_1p_2` and `k=p_3` exceed `alpha`, Route053 pairs the two actual physical Route006 factorizations and gives

\[
-\log d+\log k=\log(k/d).
\tag{7.1}
\]

In the same dyadic factor block,

\[
|\log(k/d)|\le\log2.
\tag{7.2}
\]

This removes one full derivative logarithm from the **mutual-high paired piece**.

However, for the same fixed

\[
m=p_1p_2p_3,
\]

the remaining high divisors have complementary moduli `1,p_1,p_2`. Their combined coefficient is `-log p_3`, and hence

\[
\log\frac{p_3}{p_1p_2}-\log p_3
=-\log(p_1p_2).
\tag{7.3}
\]

So the complete canonical Omega=3 fixed-`m` derivative is **not** reduced.  The large logarithm has been moved to the low-complement remainder.  Any constant audit that keeps (7.2) but drops (7.3) is auditing only a proper subpiece of the Route006 negative mass.

## 8. Two-dimensional Selberg sieve: exact local factor and ordered factor-scale integral

Use Li/Wu's canonical lower exponent

\[
g=\frac12-\frac3{11.49}
=0.2389033942558747\ldots.
\]

For a root semiprime `d=p_1p_2` with `p_1<p_2`, `log_N d=1/2+o(1)`, the ordered internal factor-scale integral is

\[
J_0
:=\int_g^{1/4}\frac{dt}{t(1/2-t)}
=2\log\frac{1/2-g}{g}
=0.17766242741323085\ldots.
\tag{8.1}
\]

PNT gives, for a fixed multiplicative root interval `(H,2H]` with `H=N^{1/2+o(1)}`,

\[
\#\{p_1<p_2:\ H<p_1p_2\le2H,\ p_1\ge N^g\}
=(J_0+o(1))\frac{H}{\log N}.
\tag{8.2}
\]

The `p_1<p_2` ordering is already built into the upper limit `1/4`; no extra factor `1/2` may be silently gained later.

For fixed `d=p_1p_2` with `(d,N)=1`, the standard two-form Selberg sieve applied to

\[
t,\qquad N-dt
\]

on an interval of length `H` gives

\[
\#\{p_3\in(H,2H]:p_3\text{ prime},\ N-dp_3\text{ prime}\}
\le (8+o(1))C_d(N)\frac{H}{(\log H)^2},
\tag{8.3}
\]

with

\[
C_d(N)=(1+o(1))C(N).
\tag{8.4}
\]

Proper reflected prime powers and the sector `(d,N)>1` are power-negligible in this root geometry by the same elementary congruence/root-count split used in G57; they do not improve the dominant constant.

### 8a. Deliberately favorable same-dyadic mutual-high test

First take the model self-reciprocal interval `H=sqrt(N)/2`.  Then `d,p_3 in (H,2H]` automatically satisfy `dp_3<=N` up to the endpoint.  More generally, to respect the actual power-of-two Route010 grid, choose the largest dyadic `H=2^j` with

\[
H\le\frac{\sqrt N}{2}.
\]

Then

\[
\frac{\sqrt N}{4}<H\le\frac{\sqrt N}{2},
\qquad
r:=\frac{H^2}{N}\in(1/16,1/4],
\]

and the full square `(H,2H]^2` still lies under the product cutoff (apart from a harmless endpoint).

Combining (8.2)–(8.4), `log H=(1/2+o(1))log N`, `Lambda<=log N`, and (7.2), the reciprocal-paired physical magnitude is bounded by

\[
\boxed{
|P_{\leftrightarrow,H}^{(3)}|
\le
\left(32J_0\log2+o(1)\right)C(N)
\frac{H^2}{(\log N)^2}
=
\left(16J_0\log2\,r+o(1)\right)\mathfrak S(N)
\frac N{(\log N)^2}.}
\tag{8.5}
\]

For the model endpoint `r=1/4`, the parent-normalized coefficient is

\[
4J_0\log2=0.4925848426116676\ldots,
\tag{8.6}
\]

so it is below Route010 only when `mathfrak S(N)<5.012518527194113...`.  On the actual nearest dyadic grid, the most favorable possible `r` is just above `1/16`, giving coefficient at least

\[
J_0\log2\,\mathfrak S(N)
=0.1231462106529169\ldots\,\mathfrak S(N),
\]

and this already ceases to certify a Route010 gap once

\[
\mathfrak S(N)>20.050074108776453\ldots.
\tag{8.7}
\]

Because `mathfrak S(N)` is unbounded on primorial targets, the classical two-form constant does not provide a uniform Route010 gap even for this unusually favorable same-block subpiece.  A sharper sieve could lower the numerical coefficient, but any fixed positive multiple of `mathfrak S(N)` still requires a compensating local-factor mechanism before it can be compared uniformly with the primorial-sharp Route010 raw constant.

Wu's `7.8209` is a global `A=1` Goldbach-pair upper constant, not a theorem uniform in `d=p_1p_2`; even an unjustified optimistic substitution for `8` changes (8.6) by only about `2.2%` and does not repair the unbounded-singular-series mismatch.

### 8b. Restore the low-complement derivative: the scale is one logarithm too large

For the low-complement remainder in (7.3), the coefficient has size

\[
\log p_3=(1/2+o(1))\log N
\]

rather than `O(1)`.  Repeating the same calculation gives, with `r=H^2/N`, only

\[
\boxed{
|P_{\mathrm{low},H}^{(3)}|
\ll
(16J_0+o(1))C(N)\frac{H^2}{\log N}
=
(8J_0r+o(1))\mathfrak S(N)\frac N{\log N}.}
\tag{8.8}
\]

At the model endpoint `r=1/4` this is `(2J_0+o(1))mathfrak S(N)N/log N`, where

\[
2J_0=0.3553248548264617\ldots.
\]

For every nearest dyadic block above, `r>1/16` is a fixed positive constant.  Hence at the Route010 normalization `N/log^2 N`, the coefficient in (8.8) grows proportionally to

\[
\mathfrak S(N)\log N.
\]

Thus the standard two-dimensional upper sieve leaves the full/low-remainder canonical Omega=3 sector **one complete logarithm above** the required scale.  There is no finite constant to compare with `2.4690906498...` from this argument.

This is the dyadic-integration obstruction: in a fixed `p_1,p_2` factor box the two-form sieve appears to recover the missing log, but summing the ordered internal semiprime factor scale contributes the `H/log N` population in (8.2), and the restored derivative spends the remaining logarithm.

## 9. Why Li's `1.30656` does not fix the dyadic-integration loss

Li's estimate is for the total unweighted `S_11` after switching.  It does not state a bound for

\[
\sum \log(p_1p_2)\Lambda(N-p_1p_2p_3)
\]

with Route006's physical moving endpoint, nor for the reciprocal finite-difference weight, nor for a centered dyadic Route006 discrepancy.

Three attempted uses fail:

1. **Use `1.30656` directly.** Wrong singular-series convention and, for the Wu certificate, a missing coefficient `-2`.
2. **Multiply the `S_11` count by Route006 weights.** This spends one or two powers of `log N` and leaves the required scale.
3. **Use Wu's exact canonical residual-`P1` point weight zero.** Wu Lemma 2.2 is one-sided; equation (2.3) has already discarded a nonnegative term. Multiplying that certificate by the sign-changing Route006 derivative or centered kernel is invalid.

Hence the exact Wu `0` remains a structural clue, not a legal Route006 constant cancellation.

## 10. Centered signed discrepancy versus physical count

Route010 forces a **centered signed dyadic discrepancy** `E_{triangle,H}`.  Li `S_11` and the Selberg bounds above are nonnegative physical representation counts.

Route053/G57 permit a legal workflow in the root band:

1. estimate the whole unpartitioned Route006 block mean globally;
2. reorganize only the physical part by reciprocal factors;
3. then isolate canonical physical cells.

What is not legal is to invent a factor-restricted canonical mean and assume the global Huang–Li cancellation survives it.  Therefore (8.5) is an absolute bound for a physical paired subpiece after the whole mean is handled; it is **not** by itself an identity or sign statement for a separately centered canonical cell.

There is also a localization mismatch: Route010 guarantees one bad `k` block.  Reciprocal pairing across `d` and `k` survives inside that block only on self-reciprocal factor boxes; otherwise it couples transposed blocks.  Taking blockwise absolute values destroys the cross-block cancellation.

## 11. Route014 check

Route014's refined margin is

\[
\mathfrak S(N)(1-\mathcal A(N))
\ge(e^\gamma-o(1))
\left(\frac{\log y}{q^2}+\frac1y\right),
\qquad y=\min(q^2,\log N).
\]

This can make the required negative mass larger in transition regimes.  It cannot make the G79 upper bounds smaller.  On primorial-like support, `q` is comparable to `log N`, so `y=log N` and the leading margin returns to `e^gamma/log N`.  That is exactly the sequence on which `mathfrak S(N)` grows while the Route010/014 raw block threshold remains `C_010 N/log^2N` to leading order.

Thus the singular-series mismatch in (5.1)/(8.7) hits the universal worst case rather than an irrelevant target family.

## 12. Hostile classification

- Route010 constant `2e^gamma log 2`: **recomputed independently; no missing factor 2 found**.
- Parent versus Wu/Li singular series: **`mathfrak S(N)=2C(N)` exactly**.
- Wu/Li canonical term coefficient: **`-2S_11` exactly; omitting this factor 2 is an error**.
- Li `1.30656` is a Route006 weighted centered constant: **false**.
- Li switched `S_11` is an unweighted nonnegative count: **verified from the primary source**.
- Wu's canonical residual-`P1` zero may be multiplied by `-mu(d)log d`: **false; one-sided certificate**.
- standard two-form Selberg local factor for `t,N-dt`: **dimension 2 with `C_d(N)=(1+o)C(N)` in the coprime canonical root sector**.
- ordering `p_1<p_2` gives a free extra factor `1/2` after scale integration: **false; ordering is already built into (8.1)**.
- same-dyadic Route053 mutual-high piece reaches `N/log^2N`: **yes, but with a positive multiple of the unbounded `mathfrak S(N)` and only for that subpiece**.
- low-complement remainder is also `N/log^2N` by the same theorem: **false; the direct two-form upper sieve gives only the `N/log N` scale after restoring the derivative**.
- full canonical Omega=3 negative sector is closed by Wu/Li/standard two-dimensional sieve: **refuted as a claim from the checked inputs**.
- exact constant closure for Goldbach: **not obtained**.

## 13. Final mismatch certificate

The shortest parent-facing obstruction is the conjunction of three exact statements:

\[
\boxed{C_{010}=2e^\gamma\log2=2.4690906498\ldots}
\]

is a **raw** `N/log^2N` block threshold;

\[
\boxed{-2S_{11}\ \text{is bounded in Li units by}\
1.30656\,\mathfrak S(N)N/log^2N}
\]

only as an unweighted one-sided Chen/Wu certificate term, not as the Route006 object; and

\[
\boxed{\text{Route053 leaves a low-complement }\Theta(\log N)
\text{ derivative whose standard 2-form bound is only }O(\mathfrak S(N)N/log N).}
\]

Therefore neither the raw `1.30656` nor the standard two-dimensional Selberg constant supplies a finite uniform constant below Route010/014 for the complete canonical Omega=3 Route006 negative sector.  A successful closure needs a new estimate for the low-complement remainder (or a legal signed transport of the Wu cancellation), not a more careful decimal comparison of the existing constants.

## 14. Completion bookkeeping

Final `RESULT.md` SHA-256:

`c2f26082be01138f594170bc4e900c02f6c888124692ba8ac00f130d07cc78ba`

`RESULT.sha256` records the same digest. The durable child completion reference is `sha256:c2f26082be01138f594170bc4e900c02f6c888124692ba8ac00f130d07cc78ba`.

LWS `child-complete` returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 1, with the completion reference above.
