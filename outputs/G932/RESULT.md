# G932 RESULT — shifted-product M2 fourth moment: thin-shift rigidity and sparse-residue obstruction

Date: 2026-09-01
Logical session: `s_d2fe3d92d1eee6c3ce81420d`

## Verdict

\[
\boxed{\textbf{NEW EXACT THIN-SHIFT REDUCTION; NO LEGAL }B>0\textbf{ UPPER BOUND PROVED.}}
\]

Frozen G828/G871/G878 reduce the hard M2 packet, at one fixed adversarial sufficiently large even target `N`, to

\[
V_d
=\sum_{|k|\ll H}E_k-\frac{|T_{12}|^2}{\phi(d)},
\qquad P^2=dH,
\tag{0.1}
\]

where

\[
E_k=
\sum_{p_1p_2-q_1q_2=kd}
 b_1(p_1)b_2(p_2)
 \overline{b_1(q_1)b_2(q_2)},
\tag{0.2}
\]

and on the hard strip

\[
P=d^{\beta+o(1)},\qquad \frac47<\beta<\frac7{12},
\qquad H=d^{2\beta-1+o(1)}.
\tag{0.3}
\]

G871/G878 already show that `E_0` is only diagonal size, while the aggregate nonzero shifts must reconstruct the much larger principal term. G932 adds a sharper exact structural reduction for the nonzero family.

Let all four prime variables lie in fixed-ratio physical cells of size `P`, and let `|k|<=K` cover the product-difference support, with

\[
K\ll \frac{P^2}{d}=H.
\tag{0.4}
\]

Because

\[
\frac{H}{P}=\frac{P}{d}=d^{\beta-1+o(1)}\longrightarrow0,
\tag{0.5}
\]

for every sufficiently large hard cell the interval `[-K,K]` has length strictly smaller than every physical prime `q_1\asymp P`. Fix `p_1,p_2,q_1`. Since `(d,q_1)=1`, the equation

\[
p_1p_2-q_1q_2=kd
\tag{0.6}
\]

forces

\[
\boxed{
 k\equiv p_1p_2\overline d\pmod {q_1}.
}
\tag{0.7}
\]

Therefore:

\[
\boxed{
\text{for each fixed }(p_1,p_2,q_1),\text{ there is at most one admissible nonzero }k.
}
\tag{0.8}
\]

If that unique representative `\kappa_d(p_1,p_2;q_1)` exists in the physical `k` interval, then the fourth variable is no longer free:

\[
\boxed{
q_2=Q_d(p_1,p_2;q_1)
:=\frac{p_1p_2-\kappa_d(p_1,p_2;q_1)d}{q_1}.
}
\tag{0.9}
\]

Thus the whole nonzero shifted-product family is **exactly a three-prime sum with a short-residue selector and a fourth-prime test**, not a genuinely long independent `k`-average.

The required centered theorem remains

\[
V_d\ll P^2(\log P)^{-B},\qquad 0<B\le2,
\tag{0.10}
\]

but for unit prime-indicator normalization the nonzero-shift principal scale is

\[
\frac{|T_{12}|^2}{\phi(d)}
\asymp \frac{P^2H}{(\log P)^4}.
\tag{0.11}
\]

Hence any proof through the uncentered nonzero family must evaluate the sparse-residue/fourth-prime sum with relative error at most

\[
\boxed{
\frac{(\log P)^{4-B}}{H}.
}
\tag{0.12}
\]

Since `H=d^{theta+o(1)}` with `1/7<theta<1/6`, (0.12) is a fixed-power relative precision requirement. In particular **even an arbitrary fixed logarithmic relative saving in the nonzero-shift asymptotic is insufficient**.

No audited current theorem located here supplies this every-fixed-`d`, sparse-multiple, four-prime asymptotic with the physical smooth weights. The strongest safe G932 output is therefore a new exact reduction and a sharper theorem target, not a claimed closure of M2.

M2 remains **OPEN**. Binary Goldbach remains **OPEN**.

---

## 1. Dependency gate and sign chronology

The following project inputs were checked before positive use; their recorded SHA-256 values match the current read-only `RESULT.md` files:

- G828: `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G871: `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`;
- G878: `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`.

G828's physical pre-variance packet is

\[
\mathcal T_d(C)
 =\sum_{h\asymp H\atop(h,s)=1}a_h
 \sum_{p_1,p_2\asymp P}b_1(p_1)b_2(p_2)
 e_d\!\left(Ch\overline{p_1p_2}\right),
\tag{1.1}
\]

with the fixed target `N` hidden only in the unit `C`. The physical `mu(r)/phi(v)` coefficient, lift coefficient, Möbius/kappa/root-number signs, mask, and one-count state remain outside the linear level-`d` transform. After exact Ramanujan baseline removal and the positive centered norm, G828 obtains

\[
|\mathcal T_d^\circ(C)|
\ll (\log N)^{O(1)}\sqrt{dH\,V_d}.
\tag{1.2}
\]

G932 begins **after** that positivity. No physical sign erased before `V_d` is reused anywhere below.

G871/G878 give the exact equivalent forms

\[
V_d
=\frac1{\phi(d)}\sum_{\chi\ne\chi_0\ (d)}
|P_1(\chi)P_2(\chi)|^2
=E_d-\frac{|T_{12}|^2}{\phi(d)},
\tag{1.3}
\]

with

\[
E_d=\sum_{|k|\ll H}E_k.
\tag{1.4}
\]

No averaging in the target `N` or in the hard level `d` is introduced in G932.

**Classification:** frozen/hash-valid project inputs plus exact inherited algebra.

---

## 2. Zero shift is exactly the prime-factorization diagonal

For `k=0`,

\[
p_1p_2=q_1q_2.
\tag{2.1}
\]

Unique factorization implies equality of the unordered prime multisets

\[
\{p_1,p_2\}=\{q_1,q_2\}.
\tag{2.2}
\]

Thus only the direct and swapped pairings occur. Consequently, for the bounded physical smooth prime weights,

\[
E_0\ll
\left(\sum_p|b_1(p)|^2\right)
\left(\sum_p|b_2(p)|^2\right)
+\left|\sum_p b_1(p)\overline{b_2(p)}\right|^2,
\tag{2.3}
\]

and in prime-indicator normalization

\[
E_0\ll \frac{P^2}{(\log P)^2}(\log P)^{O(1)}.
\tag{2.4}
\]

This is the literal diagonal scale. It must not be treated as a positive lower bound for the centered `V_d`, because the larger principal term in (1.3) is reconstructed by the nonzero shifts before subtraction.

**Classification:** exact algebra, already consistent with frozen G871/G878.

---

## 3. New lemma: one nonzero shift per opened prime triple

### Lemma 3.1 — thin-shift rigidity

Fix constants describing one legal collection of physical smooth cells, so all prime variables are `asymp P`. Let `K` be a fixed constant multiple of `P^2/d` large enough that every product difference in those cells satisfying divisibility by `d` has `|k|<=K`. Then for all sufficiently large hard M2 levels `d`, for every fixed triple of physical primes `(p_1,p_2,q_1)`, there is at most one integer `k` with

\[
0<|k|\le K
\tag{3.1}
\]

for which an integer `q_2` can satisfy

\[
p_1p_2-q_1q_2=kd.
\tag{3.2}
\]

#### Proof

Because every physical prime is a unit modulo the hard squarefree `d`, `(q_1,d)=1`. Reducing (3.2) modulo `q_1` gives

\[
kd\equiv p_1p_2\pmod{q_1},
\tag{3.3}
\]

hence the unique residue class

\[
k\equiv p_1p_2\overline d\pmod{q_1}.
\tag{3.4}
\]

On the hard M2 strip,

\[
K/P\ll H/P=P/d=d^{\beta-1+o(1)}=o(1).
\tag{3.5}
\]

Since `q_1\asymp P`, for sufficiently large `d` we have `2K+1<q_1`. An interval of length less than `q_1` contains at most one representative of a fixed class modulo `q_1`. This proves the claim. `□`

The same argument works after fixing any three variables and opening the remaining prime as divisor, subject only to the corresponding unit condition.

**Classification:** **NEW PROVED LEMMA**; no external theorem.

---

## 4. Exact triangular rewrite of all nonzero shifts

Let

\[
\mathcal K=\{k\in\mathbb Z:0<|k|\le K\}.
\tag{4.1}
\]

For each physical triple `(p_1,p_2,q_1)`, define `\kappa_d(p_1,p_2;q_1)` to be the unique integer in `\mathcal K`, if it exists, satisfying

\[
\kappa_d d\equiv p_1p_2\pmod{q_1}.
\tag{4.2}
\]

By Lemma 3.1 it is well-defined for sufficiently large hard cells. When it exists, put

\[
Q_d(p_1,p_2;q_1)
=\frac{p_1p_2-\kappa_d d}{q_1}.
\tag{4.3}
\]

Then exactly

\[
\boxed{
\begin{aligned}
\sum_{0<|k|\le K}E_k
={}&\sum_{p_1,p_2,q_1}
 b_1(p_1)b_2(p_2)\overline{b_1(q_1)}\\
&\times
1_{\{\kappa_d(p_1,p_2;q_1)\ \mathrm{exists}\}}
1_{\{Q_d(p_1,p_2;q_1)\ \mathrm{is\ a\ physical\ prime}\}}
\overline{b_2(Q_d(p_1,p_2;q_1))}.
\end{aligned}}
\tag{4.4}
\]

Here the last weight is interpreted as zero off the physical support, so the primality/support indicator may equivalently be absorbed into `b_2`.

Equation (4.4) is the main structural output of G932. The `k`-family is not lost; it has been converted exactly into membership of one short interval of residue representatives modulo the opened prime `q_1`, followed by a primality test on a uniquely determined quotient.

A useful heuristic, **not used as proof**, is now transparent. There are about `(P/log P)^3` prime triples. A random residue modulo `q_1\asymp P` lands in the allowed `k` window with density `H/P`, and the determined quotient is prime with density about `1/log P`. This predicts

\[
\frac{P^3}{(\log P)^3}\cdot\frac HP\cdot\frac1{\log P}
\asymp \frac{P^2H}{(\log P)^4},
\tag{4.5}
\]

which is exactly the principal scale already forced rigorously by G871/G878. The heuristic therefore explains the scale but is not needed to establish it.

**Classification:** (4.4) exact proved rewrite; (4.5) heuristic consistency check only.

---

## 5. The precision barrier is stronger than a logarithmic correlation theorem

For ordinary bounded prime-indicator normalization,

\[
T_{12}\asymp \frac{P^2}{(\log P)^2},
\qquad
\frac{|T_{12}|^2}{\phi(d)}
\asymp \frac{P^2H}{(\log P)^4}.
\tag{5.1}
\]

The desired G932 theorem is

\[
V_d\ll P^2(\log P)^{-B}
\tag{5.2}
\]

for some fixed legal `B>0`. By the exact centered identity, the required nonzero-shift asymptotic is

\[
\sum_{0<|k|\le K}E_k
=
\frac{|T_{12}|^2}{\phi(d)}-E_0
+O\!\left(P^2(\log P)^{-B}\right).
\tag{5.3}
\]

Comparing the error in (5.3) with the main nonzero-shift scale in (5.1) gives the relative tolerance

\[
\varepsilon_{\rm rel}
\ll \frac{(\log P)^{4-B}}{H}.
\tag{5.4}
\]

Now `H=d^{\theta+o(1)}` with `1/7<theta<1/6`. Therefore, for every fixed `A`, a theorem with only relative error `O((log P)^{-A})` is still too weak asymptotically:

\[
\frac{H}{(\log P)^A}\to\infty.
\tag{5.5}
\]

So the shifted-product route does **not** merely ask for a conventional logarithmic-error prime correlation. It asks for an asymptotic whose relative error contains essentially the full reciprocal material factor `1/H`, up to logarithms.

This conclusion is purely algebraic once the principal scale is fixed. It is independent of which dispersion, circle-method, bilinear, or sieve technology is attempted.

**Classification:** proved scale consequence.

---

## 6. Consequences for dispersion and bilinear attacks

Lemma 3.1 changes the geometry of a direct dispersion attempt.

### 6.1 No independent long `k` interval survives after one prime is opened

For fixed `(p_1,p_2,q_1)`, the sum over `k` has cardinality at most one. Thus one cannot obtain a gain by treating `k` as an independently long oscillatory variable after that opening. Any useful `k`-dispersion must instead prove equidistribution of the residue

\[
p_1p_2\overline d\pmod{q_1}
\tag{6.1}
\]

into a window of relative length `H/P=P/d`, **jointly** with the primality of the quotient (4.3).

This is not an impossibility theorem for all dispersion methods. It is an exact warning about where the available averaging resides: across prime triples/residue classes, not along a long `k` fiber.

### 6.2 Positivity before the main-term reconstruction is fatal to this route

If the nonzero family is replaced by absolute values or by an uncentered positive energy before (5.3) is evaluated, the resulting bound naturally sees the principal scale `P^2H/log^4 P` or the ambient large-sieve scale. The desired centered remainder is smaller by the power factor shown in (5.4). This reproduces the G871/G878 warning in the sharper triangular coordinate (4.4).

### 6.3 A sieve upper bound is not the needed object

The fourth variable in (4.4) is a prime value of a determined quotient. Merely upper-bounding the number of such quotients, even at the correct order of magnitude, does not evaluate the principal contribution closely enough to subtract it. The required theorem must return the main term and an error of size `P^2 log^{-B}P`, not only the correct density or a constant-factor upper bound.

**Classification:** exact consequences of Lemma 3.1 and the centered scale; no general impossibility claim beyond the stated loss mechanisms.

---

## 7. Current primary-literature comparison

No external theorem is used positively in the proof of Lemma 3.1 or the exact rewrite (4.4). Current sources were nevertheless checked to test whether a ready-made theorem already supplies (5.3).

### 7.1 Evans: almost-all additive shifts do not control the sparse multiples of `d`

Natalie Evans, *Correlations of Almost Primes*, Math. Proc. Cambridge Philos. Soc. 174 (2023), 301–344, DOI `10.1017/S0305004122000251`.

The current Cambridge primary record states an asymptotic for correlations of restricted products of exactly two primes for **almost all** additive shifts `|h|<=H_0`, in a range beginning at a power of `log X` (Theorem 1.1 and its weighted form). This is strong evidence that two-semiprime shifted correlations can be asymptotically tractable after averaging over a dense shift interval.

It does not imply G932. Here the additive shifts are the sparse set

\[
h=kd,\qquad |k|\ll H,
\tag{7.1}
\]

inside an additive range of size `dH=P^2`. There are only `O(H)` sampled shifts. An exceptional set allowed to contain a logarithmic fraction of all `O(P^2)` additive shifts is far larger than this sparse sample because `P^2/H=d`. It could contain every multiple of `d` without contradicting an almost-all theorem. Evans also works with a restricted almost-prime set rather than the exact physical four-prime smooth tensor required here.

The current Cambridge record was checked on 2026-09-01; no correction or withdrawal affecting the cited theorem was found.

### 7.2 Matomäki–Teräväinen: prime-product transference begins above the M2 prime length

Kaisa Matomäki and Joni Teräväinen, *Products of primes in arithmetic progressions*, J. Reine Angew. Math. 808 (2024), 193–240; arXiv `2301.07679`.

Frozen G878 directly audited the primary text. Its relevant multiplicative transference proposition assumes a prime length at least `q^{2/3+kappa}`. G932 has

\[
P=d^{\beta+o(1)},\qquad \beta<7/12<2/3.
\tag{7.2}
\]

Thus that proposition does not attach to the hard M2 cell. The source is comparison-only here.

### 7.3 Pascadi 2026: new Kloosterman bilinear power saving, but not the G932 kernel

Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, Geom. Funct. Anal. (published online 21 August 2026), DOI `10.1007/s00039-026-00746-0`.

The current Springer primary article proves power-saving bilinear bounds for

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\tag{7.3}
\]

for fixed modulus `c`, including Theorem 1.1 in the `M,N<=c^{1/2+o(1)}` regime and the more general factor-sensitive Theorem 7.1.

This is not a black-box proof of (5.3). After the exact G932 opening, the congruence modulus controlling the short representative is the **variable prime** `q_1\asymp P`, while the fourth-prime condition (4.3) remains. If instead one retains the fixed modulus `d`, converting the centered four-prime correlation to a positive Kloosterman bilinear norm does not by itself reconstruct the principal term with the error (5.4). A new dispersion derivation might eventually use Pascadi's theorem as an internal estimate, but that derivation is not supplied by the published statement itself and is not claimed here.

The Springer record was checked on 2026-09-01; the paper is published and no correction/withdrawal affecting the cited statements was found.

### 7.4 Averaged-modulus prime-product variance remains the wrong quantifier

Frozen G871 audited Friedlander–Kurlberg–Shparlinski's prime-product variance over averages of moduli. Such results have the right semiprime support but not the required **every fixed adversarial hard `d`** quantifier. G932 introduces no modulus averaging to bridge that gap.

**Literature conclusion:** current technology gives important neighboring theorems—dense-shift almost-all semiprime correlations, longer prime-product transference, and strong Kloosterman bilinear estimates—but no source-legal theorem directly yields the fixed-`d` sparse-multiple asymptotic (5.3).

---

## 8. Sharp successor theorem after G932

The clean successor can now be stated in two exactly equivalent forms.

### 8.1 Fixed-`d` sparse shifted-semiprime asymptotic

For every hard squarefree `d`, every legal physical smooth prime pair `b_1,b_2`, and `P^2=dH` on the M2 strip, prove for some fixed

\[
0<B\le2
\tag{8.1}
\]

that

\[
\boxed{
\sum_{0<|k|\le K}E_k
=
\frac{|T_{12}|^2}{\phi(d)}-E_0
+O\!\left(P^2(\log P)^{-B}\right).
}
\tag{8.2}
\]

This immediately gives `V_d<<P^2(log P)^{-B}`.

### 8.2 Short-residue fourth-prime theorem

Equivalently, evaluate the exact triple sum (4.4) with the same main term and error. In words:

> For every fixed hard squarefree `d`, prove joint equidistribution of the short residue representative `p_1p_2 d^{-1} (mod q_1)` into its `O(H)` physical window and primality of the uniquely determined quotient `(p_1p_2-kd)/q_1`, to absolute error `O(P^2 log^{-B}P)`.

The required relative precision is (5.4). A theorem averaged over `d`, averaged over the target, valid for almost all additive shifts, or returning only an unsigned upper bound is not enough.

This theorem target is strictly more explicit than “prove a centered fourth moment”: it identifies the exact remaining arithmetic event after the short shift has been eliminated.

---

## 9. Finite diagnostics

`outputs/G932/CHECKER.py` checks finite prime cells for:

1. the exact centered residue-variance identity
   `V_d = sum_k E_k - T^2/phi(d)`;
2. the exact shifted-product decomposition by `p_1p_2-q_1q_2=kd`;
3. the zero-shift direct/swapped diagonal;
4. the hypothesis `2K+1<q_1` in the selected finite cells;
5. the one-nonzero-`k`-per-triple conclusion.

Representative samples used prime moduli `1009`, `2003`, `5003`; the maximum number of admissible nonzero `k` values for any opened triple was exactly `1` in each sample, and the centered identity held to machine precision. These are diagnostics only; Lemma 3.1 is proved symbolically above.

---

## 10. Claim ledger

| Claim | G932 status |
|---|---|
| G828 centered variance/spectral reduction | frozen/hash-valid input |
| G871/G878 shifted-product decomposition | frozen/hash-valid input |
| zero shift is direct/swapped prime diagonal | proved exact algebra |
| `H/P=P/d=o(1)` on M2 | proved exponent identity |
| at most one nonzero `k` per fixed `(p_1,p_2,q_1)` | **NEW PROVED LEMMA** |
| exact three-prime + short-residue + fourth-prime rewrite (4.4) | **NEW PROVED LEMMA** |
| nonzero-family relative precision `L^{4-B}/H` | proved scale consequence |
| any fixed logarithmic relative error is insufficient | proved scale consequence |
| Evans almost-all shift theorem proves G932 | **NO — wrong sparse-shift quantifier/support** |
| Matomäki–Teräväinen transference proves G932 | **NO — prime length starts above M2 in audited proposition** |
| Pascadi 2026 Kloosterman bilinear theorem directly proves G932 | **NO — kernel/centering/fourth-prime mismatch** |
| `V_d<<P^2 log^{-B}P` for some legal `B>0` | **OPEN** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — OPEN** |

---

## 11. Final status

G932 makes a real structural advance but not the requested upper bound. The nonzero `O(H)` shifted-product family can be eliminated exactly to a sparse residue-selection problem because `H<<P`; the surviving difficulty is a fixed-`d` four-prime correlation requiring power-level relative precision. That is the sharp obstruction and successor theorem target.

\[
\boxed{\textbf{G932: PARTIAL STRUCTURAL SUCCESS; M2 AND GOLDBACH REMAIN OPEN.}}
\]
